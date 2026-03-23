# Day-to-Day Workflow Automation Proposal

A system for meeting review, follow-ups, technical scoping consolidation, and daily Slack briefings.

---

## Cursor-First (Primary Hub)

**All workflows are centered in Cursor.** The AI assistant handles transcript processing, action item extraction, and briefing preparation directly in the IDE.

| Component | Location |
|-----------|----------|
| **Skill** | `.cursor/skills/day-to-day-workflows/` — Teaches the agent how to process transcripts, extract action items, and prepare briefings |
| **Rule** | `.cursor/rules/meeting-workflows.mdc` — Applies when working with meeting-related files |
| **Meeting notes** | `workflows/meeting-notes/` |
| **Action items** | `workflows/action-items/action-items.md` |
| **Scoping** | `workflows/scoping/scoping-items.md` |
| **Briefings** | `workflows/briefings/` |

### How to use (in Cursor)

- **Paste a transcript** → "Summarize and extract action items" → Cursor saves to meeting-notes and action-items
- **Start of day** → "Give me my daily briefing" → Cursor reads action items + recent meetings, formats briefing
- **Add scoping** → "Add to scoping: [item]" → Cursor appends to scoping-items.md

External tools (Gong, Zapier, Slack) can feed transcripts *into* this system or receive outputs (e.g., copy briefing to Slack). Cursor remains the hub for processing and consolidation.

---

## Overview (External Integrations)

| Need | Solution | Primary Tool |
|------|----------|--------------|
| Meeting transcripts & review | Gong + AI summarization | Gong API + Zapier/Elastic |
| Follow-ups & reminders | Action item extraction → task system | Gong + Slack/Linear/Jira |
| Technical scoping consolidation | Centralized index in Elasticsearch | Elastic + Agent Builder |
| Daily morning briefing | Slack digest on relevant channels | Scheduled workflow + Slack |

---

## 1. Meeting Transcripts & Review — Gong Integration

**Gong** is well-suited for this. It provides:

- **Automatic transcription** of sales/customer calls and meetings
- **Standard API** for transcripts, call metadata, and conversation intelligence
- **Webhooks** for real-time triggers when calls are processed
- **Zapier integration** for no-code workflows

### Option A: Gong + Zapier (Fastest to implement)

```
Gong (new call processed) → Zapier → ChatGPT/Claude (summarize) → Slack (post summary)
                                                    ↓
                                            Action items → Linear/Jira/Todoist
```

**Pros:** No code, ~15 min setup, works immediately  
**Cons:** Zapier costs, less control over data storage

**Zapier templates to try:**
- [Summarize Gong calls using ChatGPT → Slack](https://zapier.com/apps/gong/integrations/slack/255602275/summarize-gong-calls-using-chatgpt)
- Gong → ChatGPT → Vitally (for notes) + Slack

### Option B: Gong + Elastic Workflows (Fits your stack)

```
Gong webhook (call ready) → Elastic Workflow (HTTP trigger)
    → HTTP step: Fetch transcript via Gong API
    → ES|QL / index step: Store in Elasticsearch
    → Optional: HTTP to Slack API (post summary)
```

**Pros:** Data lives in Elasticsearch, searchable, Agent Builder can query it  
**Cons:** Requires Gong API setup, OAuth, and a small adapter

**Gong API basics:**
- Admin credentials: Settings → API in Gong
- Endpoints: `/v2/calls/{id}/transcript`, `/v2/calls` (list)
- Webhooks: Configure in Gong to POST to your workflow trigger URL

### Option C: Gong + Paragon / Pipedream (Middle ground)

- **Paragon**: [Guide for ingesting Gong transcripts for RAG](https://useparagon.com/learn/guide-ingesting-gong-transcripts)
- **Pipedream**: Pre-built workflows for Gong → GitHub, Slack, etc.

---

## 2. Follow-Ups & Reminders

### From meeting transcripts

1. **Extract action items** — Use AI (ChatGPT, Claude, or Elastic Inference) to parse:
   - "We need to follow up on X by Friday"
   - "Nick to send the scoping doc"
   - "Schedule architecture review"

2. **Create tasks** — Push to:
   - **Slack reminders** (built-in `/remind` or bot)
   - **Linear / Jira** (if you use them)
   - **Elasticsearch index** — Store as `action_items` with `due_date`, `owner`, `source_meeting`

3. **Daily reminder workflow** — Scheduled workflow (e.g. 8:00 AM) that:
   - Queries `action_items` where `due_date <= today` and `status != done`
   - Posts to Slack: "Today's follow-ups: …"

### Suggested data model (Elasticsearch)

```json
{
  "meeting_id": "gong-123",
  "meeting_date": "2025-03-17",
  "title": "ODS Architecture Review",
  "summary": "...",
  "action_items": [
    {
      "text": "Send scoping doc to customer",
      "owner": "nick",
      "due_date": "2025-03-20",
      "status": "open",
      "source": "gong"
    }
  ],
  "technical_scoping_items": ["..."]
}
```

---

## 3. Technical Scoping Consolidation

### Central index in Elasticsearch

- **Index:** `ods-technical-scoping` (or similar)
- **Sources:**
  - Meeting transcripts (from Gong)
  - Documentation (from `docs/`, Confluence, Notion)
  - Tickets (Jira, Linear)

### Workflow

1. **Ingest** — Workflows or scripts that:
   - Index new/updated Gong transcripts
   - Sync docs from Git/Confluence
   - Sync relevant Jira/Linear tickets

2. **Query** — Agent Builder or Kibana Discover:
   - "What are the open scoping items for project X?"
   - "Summarize decisions from last week's architecture calls"

3. **Deduplication** — Use embeddings + semantic search to cluster similar items and avoid duplicates

---

## 4. Daily Morning Briefing via Slack

### What you want

- Start of day (e.g. 8:00 AM)
- Slack message with:
  - Relevant channel updates (summaries, not full threads)
  - Today's follow-ups / action items
  - Key documentation or scoping updates
  - Calendar / meetings (optional)

### Implementation options

| Approach | Effort | Notes |
|----------|--------|-------|
| **DailyExtract** | Low | $8/user/mo, AI digest at 8 AM |
| **Needle** | Low | Workflow templates for daily Slack summary |
| **Zapier Digest** | Low | Collect mentions/updates, send daily digest |
| **Elastic Workflow (scheduled)** | Medium | Custom: query ES, format, POST to Slack |
| **Custom script + cron** | Medium | Python/Node script, Slack API |

### Elastic Workflow approach (fits your stack)

```yaml
name: "Daily Morning Briefing"
triggers:
  - type: scheduled
    schedule:
      interval: "0 8 * * 1-5"  # 8 AM weekdays (cron-like)

steps:
  - name: "get_action_items"
    type: "elasticsearch"
    # ES|QL: action items due today, open
  - name: "get_recent_meetings"
    type: "elasticsearch"
    # Last 24h meeting summaries
  - name: "format_briefing"
    type: "transform"
    # Build markdown message
  - name: "post_to_slack"
    type: "slack"
    connector-id: "Slack"
    with:
      channel: "#your-briefing-channel"
      message: "{{ steps.format_briefing.output }}"
```

**Requirements:**
- Slack connector configured in Kibana (Stack Management → Connectors)
- Elasticsearch indices for action items and meeting summaries

---

## Recommended Implementation Path

### Phase 1: Quick wins (1–2 weeks)

1. **Gong + Zapier** — Set up Gong → ChatGPT → Slack for meeting summaries
2. **Slack digest** — Use Zapier Digest or DailyExtract for morning channel summary
3. **Manual action items** — Add a simple form or Slack command to log action items into a spreadsheet or Notion

### Phase 2: Elastic integration (2–4 weeks)

1. **Gong → Elasticsearch** — Build a workflow or script to ingest Gong transcripts into an index
2. **Action items index** — Define `ods-action-items` and populate from Gong summaries + manual input
3. **Slack connector** — Configure in Kibana for workflows

### Phase 3: Automated briefing (2–3 weeks)

1. **Daily briefing workflow** — Scheduled Elastic Workflow that:
   - Queries action items, recent meetings, and scoping updates
   - Formats a briefing
   - Posts to Slack
2. **Agent Builder** — Add knowledge base for transcripts + scoping docs so you can ask: "What did we decide about X?"

---

## Connectors You’ll Need

| Connector | Purpose | Where to configure |
|-----------|---------|--------------------|
| **Slack** | Post briefings, summaries, reminders | Kibana Stack Management → Connectors |
| **Gong** | Fetch transcripts (if custom workflow) | OAuth in Gong Developer Hub |
| **Email** | Optional: email digest as backup | You already have Elastic-Cloud-SMTP |

---

## Next Steps

1. **Confirm tools** — Do you have Gong? Slack workspace? Linear/Jira?
2. **Pick Phase 1** — Start with Gong+Zapier or go straight to Elastic?
3. **Define briefing content** — Which channels, what time, what to include?
4. **Create Slack connector** — If using Elastic Workflows, add Slack connector in Kibana first

---

## References

- [Gong API Developer Guide](https://developers.gong.io/)
- [Gong + Zapier integrations](https://zapier.com/apps/gong/integrations)
- [Elastic Workflows – Slack examples](https://github.com/elastic/workflows/tree/main/workflows/integrations/slack)
- [DailyExtract – Slack digest](https://www.dailyextract.co.uk/)
- [Needle – Daily Slack summary](https://needle.app/workflow-templates/daily-slack-summary)
