# NATE HERK RADAR

> Automated tracking of AI automation tools, tutorials, and business strategies from [Nate Herk's YouTube channel](https://www.youtube.com/@nateherk) (@nateherk)

This repo auto-monitors Nate Herk's channel for new videos, extracts AI automation tools and techniques mentioned, and sends Gmail notifications when new content drops.

## How It Works

1. **GitHub Actions** runs every 6 hours checking for new videos
2. **Python script** fetches video data via YouTube Data API v3
3. **Extracts** tools, techniques, and pricing from video descriptions
4. **Commits** new video summaries to this repo automatically
5. **Sends Gmail** notification with video summary

## Video Index (Jan 2026 - Present)

<!-- VIDEO_INDEX_START -->
| # | Date | Video | Key Tools | Views |
|---|---|---|---|---|
| 1 | 2026-02-28 | [The NEW Nano Banana 2 + Antigravity Destroys Every AI Image Tool](videos/01-the-new-nano-banana-2-antigravity-destroys-every-ai-image-tool.md) | Nano Banana 2, Antigravity, Gemini 3.1 Pro | 18K |
| 2 | 2026-02-27 | [Claude Code Skills Are Broken (Beginner to Pro)](videos/02-claude-code-skills-are-broken-beginner-to-pro.md) | Claude Code, Claude Skills | 45K |
| 3 | 2026-02-25 | [Claude Code Just Added What Everyone Wanted (Remote Control)](videos/03-claude-code-just-added-what-everyone-wanted.md) | Claude Code Remote | 76K |
| 4 | 2026-02-24 | [I Can Actually Watch My AI Agents Work Now](videos/04-i-can-actually-watch-my-ai-agents-work-now.md) | Claude Code, n8n | 47K |
| 5 | 2026-02-23 | [From Zero to Your First Agentic AI Workflow (Claude Code)](videos/05-from-zero-to-your-first-agentic-ai-workflow.md) | Claude Code, n8n | 45K |
| 6 | 2026-02-21 | [The EASIEST Way to Host Your Claude Code Agents](videos/06-the-easiest-way-to-host-your-claude-code-agents.md) | Claude Code, Hostinger | 30K |
| 7 | 2026-02-19 | [Building Beautiful Websites with Claude Code Is Too Easy](videos/07-building-beautiful-websites-with-claude-code.md) | Claude Code | 35K |
| 8 | 2026-02-18 | [How to Sign AI Workflow Clients (With 0 Followers)](videos/08-how-to-sign-ai-workflow-clients.md) | n8n, Claude Code | 20K |
| 9 | 2026-02-17 | [How a College Student Made $500k with Cold Email](videos/09-how-a-college-student-made-500k-with-cold-email.md) | Cold Email AI | 19K |
| 10 | 2026-02-15 | [Turn Any Website Into LLM Ready Data INSTANTLY](videos/10-turn-any-website-into-llm-ready-data-instantly.md) | Web Scraping, n8n | 36K |
| 11 | 2026-02-10 | [How I'd Teach a 10 Year Old to Build Agentic Workflows](videos/11-how-id-teach-a-10-year-old-to-build-agentic-workflows.md) | Claude Code, n8n | 97K |
| 12 | 2026-02-08 | [How to Sign Your First AI Automation Client in 7 days](videos/12-how-to-sign-your-first-ai-automation-client-in-7-days.md) | n8n, Claude Code | 27K |
| 13 | 2026-02-06 | [Is n8n Dead?](videos/13-is-n8n-dead.md) | n8n, Claude Code | 52K |
| 14 | 2026-02-04 | [I Turned Clawdbot Into the Ultimate Personal Assistant](videos/14-i-turned-clawdbot-into-the-ultimate-personal-assistant.md) | Clawdbot | 72K |
| 15 | 2026-02-02 | [100 Hours Testing Clawdbot vs Claude Code](videos/15-100-hours-testing-clawdbot-vs-claude-code.md) | Clawdbot, Claude Code | 230K |
| 16 | 2026-02-01 | [Set Up Clawdbot on a VPS in Minutes](videos/16-set-up-clawdbot-on-a-vps-in-minutes.md) | Clawdbot, VPS | 117K |
| 17 | 2026-01-30 | [Agentic Workflows Just Changed AI Automation Forever!](videos/17-agentic-workflows-just-changed-ai-automation-forever.md) | Claude Code | 40K |
| 18 | 2026-01-28 | [I Will Never Fix Another n8n Workflow](videos/18-i-will-never-fix-another-n8n-workflow.md) | Claude Code, n8n | 35K |
| 19 | 2026-01-25 | [Master 95% of Claude Code in 36 Mins](videos/19-master-95-percent-of-claude-code-in-36-mins.md) | Claude Code | 185K |
| 20 | 2026-01-23 | [Build ANYTHING with Claude Code & n8n](videos/20-build-anything-with-claude-code-and-n8n.md) | Claude Code, n8n | 58K |
| 21 | 2026-01-21 | [Claude Code is Better at n8n than I am](videos/21-claude-code-is-better-at-n8n-than-i-am.md) | Claude Code, n8n | 124K |
| 22 | 2026-01-20 | [Easiest Way to Migrate n8n Workflows](videos/22-easiest-way-to-migrate-n8n-workflows.md) | n8n | 5.5K |
| 23 | 2026-01-18 | [I Built a Voice Agent That Calls Every New Lead](videos/23-i-built-a-voice-agent-that-calls-every-new-lead.md) | Vapi, n8n | 28K |
| 24 | 2026-01-16 | [I Built a New AI System in 3 Hours ($1650)](videos/24-i-built-a-new-ai-system-in-3-hours.md) | n8n, Claude Code | 23K |
| 25 | 2026-01-14 | [Building RAG Agents Becomes Easy in n8n](videos/25-once-you-know-this-building-rag-agents-becomes-easy.md) | n8n, RAG | 20K |
| 26 | 2026-01-10 | [How to Actually Deliver AI Projects](videos/26-how-to-actually-deliver-ai-projects.md) | n8n, Hostinger | 61K |
| 27 | 2026-01-08 | [AI Agents Are Overused. Here's What to Build Instead](videos/27-ai-agents-are-overused-heres-what-to-build-instead.md) | n8n | 24K |
<!-- VIDEO_INDEX_END -->

## Master Tools Table

Key tools and platforms frequently mentioned by Nate Herk:

| Tool | Category | Price | Videos Mentioned |
|---|---|---|---|
| **Claude Code (Anthropic)** | AI Coding Agent | $20/mo Pro | 18+ |
| **n8n** | Workflow Automation | Free / Self-host | 20+ |
| **Clawdbot** | AI Autonomous Agent | N/A | 4 |
| **Hostinger** | VPS Hosting | Paid | 5+ |
| **Vapi** | AI Voice Agents | Usage-based | 1 |
| **Nano Banana 2 (Google)** | AI Image Generation | Free | 1 |
| **Antigravity** | AI Dev Environment | N/A | 1 |
| **Gemini 3.1 Pro** | LLM | N/A | 1 |
| **WisprFlow** | Voice-to-Text | N/A | 2+ |
| **Base44** | AI Development | N/A | 1 |
| **OpenAI AgentKit** | AI Agent Framework | API pricing | 1 |

## Channel Focus

Nate Herk's content focuses on:
- **AI Automation Business** - How to sign clients, deliver projects, make money with AI
- **Claude Code** - Deep tutorials from beginner to advanced
- **n8n Workflows** - Building automation with n8n + AI
- **Clawdbot** - Setup, comparison, and usage guides
- **AI Agents** - Building, hosting, and selling AI agent solutions

## Setup (For Automation)

### 1. Clone and install
```bash
git clone https://github.com/mlnjsh/NATE-HERK-RADAR.git
cd NATE-HERK-RADAR
pip install -r requirements.txt
```

### 2. Required API Keys

| Service | Purpose | Get it at |
|---|---|---|
| YouTube Data API v3 | Fetch video data | [Google Cloud Console](https://console.cloud.google.com/) |
| Gmail App Password | Email notifications | [Google App Passwords](https://myaccount.google.com/apppasswords) |

### 3. GitHub Secrets (for Actions)
- `YOUTUBE_API_KEY`
- `YOUTUBE_CHANNEL_ID` (default: `UC9K7qN1j5pRMBCVb2mFFyaw`)
- `GMAIL_ADDRESS`
- `GMAIL_APP_PASSWORD`
- `NOTIFY_EMAIL`

## Email Alert Format

When a new video is detected, you'll receive a styled HTML email with:
- Video title and thumbnail
- Direct YouTube link
- AI tools table with descriptions and pricing
- Link to full analysis on GitHub

## License

MIT - Use freely.

---

*Built with Python, YouTube Data API, Gmail SMTP, and GitHub Actions*
*Auto-updated every 6 hours*
