#!/usr/bin/env python3
"""
NATE HERK RADAR - YouTube Channel Monitor & Email Notifier
Monitors Nate Herk's (@nateherk) YouTube channel for new videos,
extracts AI automation tools/pricing info, updates GitHub repo, and sends Gmail alerts.
"""

import os
import re
import json
import datetime
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from pathlib import Path

import requests
from dotenv import load_dotenv
from googleapiclient.discovery import build
from youtube_transcript_api import YouTubeTranscriptApi

load_dotenv()

# ── Config ──────────────────────────────────────────────────────────────────
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")
CHANNEL_ID = os.getenv("YOUTUBE_CHANNEL_ID", "UC9K7qN1j5pRMBCVb2mFFyaw")

# Gmail config
GMAIL_ADDRESS = os.getenv("GMAIL_ADDRESS")
GMAIL_APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")
NOTIFY_EMAIL = os.getenv("NOTIFY_EMAIL")

REPO_ROOT = Path(__file__).resolve().parent.parent
VIDEOS_DIR = REPO_ROOT / "videos"
STATE_FILE = REPO_ROOT / "scripts" / ".last_check.json"


def get_youtube_service():
    return build("youtube", "v3", developerKey=YOUTUBE_API_KEY)


def fetch_latest_videos(youtube, max_results=10):
    """Fetch latest videos from the channel."""
    request = youtube.search().list(
        part="snippet",
        channelId=CHANNEL_ID,
        maxResults=max_results,
        order="date",
        type="video",
    )
    response = request.execute()
    videos = []
    for item in response.get("items", []):
        vid = {
            "video_id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "published_at": item["snippet"]["publishedAt"],
            "thumbnail": item["snippet"]["thumbnails"]["high"]["url"],
            "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}",
        }
        videos.append(vid)
    return videos


def get_video_details(youtube, video_id):
    """Get full video details including complete description."""
    request = youtube.videos().list(part="snippet,contentDetails,statistics", id=video_id)
    response = request.execute()
    if response["items"]:
        item = response["items"][0]
        return {
            "title": item["snippet"]["title"],
            "description": item["snippet"]["description"],
            "published_at": item["snippet"]["publishedAt"],
            "duration": item["contentDetails"]["duration"],
            "tags": item["snippet"].get("tags", []),
            "views": item["statistics"].get("viewCount", "0"),
            "likes": item["statistics"].get("likeCount", "0"),
        }
    return None


def extract_tools_from_description(description):
    """Parse the video description to extract AI tools, links, and pricing."""
    tools = []
    lines = description.split("\n")
    in_tools = False

    for line in lines:
        line = line.strip()
        if not line:
            continue

        # Detect tools section - Nate uses "My Tools" section
        if "my tools" in line.lower() or "resources" in line.lower() or "tools mentioned" in line.lower():
            in_tools = True
            continue

        # Stop at next section
        if in_tools and (
            line.startswith("In this video")
            or line.startswith("Sponsorship")
            or line.startswith("0:")
            or "timestamps" in line.lower()
        ):
            in_tools = False
            continue

        if in_tools and (":" in line or "http" in line):
            # Try to extract tool name and link
            if "http" in line:
                parts = line.split("http", 1)
                tool_name = parts[0].strip().rstrip(":").strip()
                link = "http" + parts[1].strip()
            else:
                parts = line.split(":", 1)
                tool_name = parts[0].strip()
                link = parts[1].strip() if len(parts) > 1 else ""

            if tool_name and len(tool_name) < 80 and not tool_name.startswith("📧"):
                tools.append({"name": tool_name, "link": link, "price": "N/A"})

    # Also extract timestamps as topic indicators
    timestamps = []
    for line in lines:
        ts_match = re.match(r"(\d+:\d+)\s*[–\-]\s*(.+)", line.strip())
        if ts_match:
            timestamps.append({"time": ts_match.group(1), "topic": ts_match.group(2)})

    return tools, timestamps


def get_transcript_summary(video_id):
    """Try to get the video transcript for summarization."""
    try:
        transcript = YouTubeTranscriptApi.get_transcript(video_id)
        full_text = " ".join([entry["text"] for entry in transcript])
        return full_text[:2000]
    except Exception:
        return None


def generate_video_markdown(video_data, tools, timestamps, transcript_snippet=None):
    """Generate a markdown file for a single video."""
    date_str = video_data["published_at"][:10]
    title = video_data["title"]
    url = f"https://www.youtube.com/watch?v={video_data.get('video_id', '')}"
    views = video_data.get("views", "N/A")

    md = f"""# {title}

**Date:** {date_str}
**Channel:** Nate Herk | AI Automation (@nateherk)
**URL:** {url}
**Duration:** {video_data.get('duration', 'N/A')}
**Views:** {views}

## Summary

{video_data.get('description', '')[:500]}...

## AI Tools & Products Mentioned

| # | Tool/Product | Description/Usage | Price |
|---|---|---|---|
"""
    for i, tool in enumerate(tools, 1):
        name = tool["name"].replace("|", "\\|")
        link = tool.get("link", "").replace("|", "\\|")
        price = tool.get("price", "N/A")
        md += f"| {i} | **{name}** | {link} | {price} |\n"

    if not tools:
        md += "| - | No specific tools listed | See description for details | - |\n"

    if timestamps:
        md += "\n## Timestamps\n\n"
        for ts in timestamps:
            md += f"- **{ts['time']}** - {ts['topic']}\n"

    md += f"\n---\n*Auto-generated by NATE HERK RADAR on {datetime.date.today()}*\n"
    return md


def generate_email_html(video_data, tools):
    """Create an HTML email for a new video alert."""
    title = video_data["title"]
    url = f"https://www.youtube.com/watch?v={video_data.get('video_id', '')}"
    date_str = video_data["published_at"][:10]
    thumbnail = video_data.get("thumbnail", "")

    tools_html = ""
    if tools:
        tools_html = "<table style='border-collapse:collapse;width:100%;margin:15px 0;'>"
        tools_html += "<tr style='background:#0f172a;color:#fff;'><th style='padding:8px;text-align:left;'>Tool</th><th style='padding:8px;text-align:left;'>Description</th><th style='padding:8px;text-align:left;'>Price</th></tr>"
        for i, tool in enumerate(tools[:15]):
            bg = "#f8f9fa" if i % 2 == 0 else "#ffffff"
            name = tool["name"]
            link = tool.get("link", "")
            price = tool.get("price", "N/A")
            tools_html += f"<tr style='background:{bg};'><td style='padding:8px;font-weight:bold;'>{name}</td><td style='padding:8px;'>{link}</td><td style='padding:8px;'>{price}</td></tr>"
        tools_html += "</table>"
    else:
        tools_html = "<p>No specific tools extracted from this video.</p>"

    html = f"""
    <div style="font-family:Arial,sans-serif;max-width:600px;margin:0 auto;background:#ffffff;">
        <div style="background:linear-gradient(135deg,#0f172a 0%,#1e40af 100%);padding:20px;text-align:center;border-radius:10px 10px 0 0;">
            <h1 style="color:#fff;margin:0;font-size:22px;">NEW AI AUTOMATION VIDEO</h1>
            <p style="color:#93c5fd;margin:5px 0 0;">NATE HERK RADAR</p>
        </div>
        <div style="padding:20px;">
            <h2 style="color:#0f172a;margin-top:0;">{title}</h2>
            <p style="color:#666;">Date: {date_str}</p>
            {f'<img src="{thumbnail}" style="width:100%;border-radius:8px;margin:10px 0;" />' if thumbnail else ''}
            <a href="{url}" style="display:inline-block;background:#ff0000;color:#fff;padding:10px 20px;text-decoration:none;border-radius:5px;margin:10px 0;">Watch on YouTube</a>
            <h3 style="color:#0f172a;margin-top:20px;">AI Tools Mentioned</h3>
            {tools_html}
            <hr style="border:1px solid #eee;margin:20px 0;">
            <p style="color:#999;font-size:12px;text-align:center;">
                Full analysis: <a href="https://github.com/mlnjsh/NATE-HERK-RADAR">github.com/mlnjsh/NATE-HERK-RADAR</a><br>
                Auto-generated by NATE HERK RADAR
            </p>
        </div>
    </div>
    """
    return html


def generate_email_text(video_data, tools):
    """Create a plain text fallback for the email."""
    title = video_data["title"]
    url = f"https://www.youtube.com/watch?v={video_data.get('video_id', '')}"
    date_str = video_data["published_at"][:10]

    msg = f"""NEW AI AUTOMATION VIDEO - NATE HERK RADAR

{title}
Date: {date_str}
{url}

"""
    if tools:
        msg += "AI Tools Mentioned:\n"
        for tool in tools[:15]:
            msg += f"  - {tool['name']}"
            if tool.get("price") and tool["price"] != "N/A":
                msg += f" ({tool['price']})"
            msg += "\n"

    msg += f"\nFull analysis: https://github.com/mlnjsh/NATE-HERK-RADAR"
    return msg


def send_email(video_data, tools):
    """Send email notification via Gmail SMTP."""
    if not GMAIL_ADDRESS or not GMAIL_APP_PASSWORD:
        print("[WARN] Gmail credentials not set. Skipping email notification.")
        return False

    recipient = NOTIFY_EMAIL or GMAIL_ADDRESS

    try:
        msg = MIMEMultipart("alternative")
        msg["Subject"] = f"Nate Herk Radar: {video_data['title']}"
        msg["From"] = f"NATE HERK RADAR <{GMAIL_ADDRESS}>"
        msg["To"] = recipient

        text_part = MIMEText(generate_email_text(video_data, tools), "plain")
        html_part = MIMEText(generate_email_html(video_data, tools), "html")
        msg.attach(text_part)
        msg.attach(html_part)

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(GMAIL_ADDRESS, GMAIL_APP_PASSWORD)
            server.sendmail(GMAIL_ADDRESS, recipient, msg.as_string())

        print(f"[OK] Email sent to {recipient}")
        return True
    except Exception as e:
        print(f"[ERR] Email failed: {e}")
        return False


def load_state():
    if STATE_FILE.exists():
        with open(STATE_FILE) as f:
            return json.load(f)
    return {"last_video_id": None, "last_check": None, "processed_ids": []}


def save_state(state):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(STATE_FILE, "w") as f:
        json.dump(state, f, indent=2, default=str)


def sanitize_filename(title):
    safe = re.sub(r'[^\w\s-]', '', title.lower())
    safe = re.sub(r'[-\s]+', '-', safe).strip('-')
    return safe[:80]


def process_video(youtube, video_id, send_alert=True):
    print(f"[INFO] Processing video: {video_id}")

    details = get_video_details(youtube, video_id)
    if not details:
        print(f"[WARN] Could not fetch details for {video_id}")
        return None

    details["video_id"] = video_id
    tools, timestamps = extract_tools_from_description(details["description"])
    transcript = get_transcript_summary(video_id)

    md_content = generate_video_markdown(details, tools, timestamps, transcript)
    filename = sanitize_filename(details["title"]) + ".md"
    filepath = VIDEOS_DIR / filename
    VIDEOS_DIR.mkdir(parents=True, exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"[OK] Saved: {filepath}")

    if send_alert:
        send_email(details, tools)

    return {"title": details["title"], "file": filename, "tools_count": len(tools)}


def update_readme(processed_videos):
    readme_path = REPO_ROOT / "README.md"
    if readme_path.exists():
        with open(readme_path, "r", encoding="utf-8") as f:
            content = f.read()
    else:
        content = ""

    index_start = "<!-- VIDEO_INDEX_START -->"
    index_end = "<!-- VIDEO_INDEX_END -->"

    index_md = f"{index_start}\n"
    index_md += "| # | Date | Video | Tools Count |\n"
    index_md += "|---|---|---|---|\n"
    for i, v in enumerate(processed_videos, 1):
        index_md += f"| {i} | {v.get('date', 'N/A')} | [{v['title']}](videos/{v['file']}) | {v['tools_count']} |\n"
    index_md += f"{index_end}\n"

    if index_start in content:
        pattern = re.escape(index_start) + r".*?" + re.escape(index_end)
        content = re.sub(pattern, index_md.strip(), content, flags=re.DOTALL)
    else:
        content += "\n" + index_md

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(content)
    print("[OK] README.md updated")


def check_for_new_videos():
    print(f"\n{'='*60}")
    print(f"NATE HERK RADAR - Check at {datetime.datetime.now()}")
    print(f"{'='*60}")

    youtube = get_youtube_service()
    state = load_state()
    processed_ids = set(state.get("processed_ids", []))

    videos = fetch_latest_videos(youtube, max_results=5)
    new_videos = [v for v in videos if v["video_id"] not in processed_ids]

    if not new_videos:
        print("[INFO] No new videos found.")
        state["last_check"] = str(datetime.datetime.now())
        save_state(state)
        return

    print(f"[INFO] Found {len(new_videos)} new video(s)!")

    results = []
    for video in new_videos:
        result = process_video(youtube, video["video_id"], send_alert=True)
        if result:
            result["date"] = video["published_at"][:10]
            results.append(result)
            processed_ids.add(video["video_id"])

    state["processed_ids"] = list(processed_ids)
    state["last_check"] = str(datetime.datetime.now())
    if videos:
        state["last_video_id"] = videos[0]["video_id"]
    save_state(state)

    print(f"\n[DONE] Processed {len(results)} video(s)")


def backfill_videos(since_date="2026-01-01"):
    print(f"\n{'='*60}")
    print(f"NATE HERK RADAR - Backfill since {since_date}")
    print(f"{'='*60}")

    youtube = get_youtube_service()
    state = load_state()
    processed_ids = set(state.get("processed_ids", []))

    request = youtube.search().list(
        part="snippet",
        channelId=CHANNEL_ID,
        maxResults=50,
        order="date",
        type="video",
        publishedAfter=f"{since_date}T00:00:00Z",
    )
    response = request.execute()

    all_videos = []
    for item in response.get("items", []):
        vid = {
            "video_id": item["id"]["videoId"],
            "title": item["snippet"]["title"],
            "published_at": item["snippet"]["publishedAt"],
        }
        all_videos.append(vid)

    while "nextPageToken" in response:
        request = youtube.search().list(
            part="snippet",
            channelId=CHANNEL_ID,
            maxResults=50,
            order="date",
            type="video",
            publishedAfter=f"{since_date}T00:00:00Z",
            pageToken=response["nextPageToken"],
        )
        response = request.execute()
        for item in response.get("items", []):
            vid = {
                "video_id": item["id"]["videoId"],
                "title": item["snippet"]["title"],
                "published_at": item["snippet"]["publishedAt"],
            }
            all_videos.append(vid)

    print(f"[INFO] Found {len(all_videos)} videos since {since_date}")

    results = []
    for video in all_videos:
        if video["video_id"] in processed_ids:
            print(f"[SKIP] Already processed: {video['title']}")
            continue
        result = process_video(youtube, video["video_id"], send_alert=False)
        if result:
            result["date"] = video["published_at"][:10]
            results.append(result)
            processed_ids.add(video["video_id"])

    state["processed_ids"] = list(processed_ids)
    state["last_check"] = str(datetime.datetime.now())
    save_state(state)

    update_readme(results)
    print(f"\n[DONE] Backfilled {len(results)} video(s)")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "backfill":
        since = sys.argv[2] if len(sys.argv) > 2 else "2026-01-01"
        backfill_videos(since)
    else:
        check_for_new_videos()
