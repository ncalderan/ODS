---
name: day-to-day-workflows
description: Process meeting transcripts, extract action items and follow-ups, consolidate technical scoping, and prepare daily briefings. Use when the user pastes meeting transcripts, asks for meeting summaries, needs action items extracted, wants a daily briefing, or mentions Gong, follow-ups, reminders, or scoping consolidation.
---

# Day-to-Day Workflows

Assists with meeting review, follow-up extraction, technical scoping, and daily briefing preparation—all centered in Cursor.

## Data Locations

| Content | Path |
|---------|------|
| Meeting notes & summaries | `workflows/meeting-notes/` |
| Action items & follow-ups | `workflows/action-items/action-items.md` |
| Technical scoping items | `workflows/scoping/` |
| Daily briefing output | `workflows/briefings/` |

## Workflow 1: Meeting Transcript Review

When the user pastes a transcript (from Gong, Otter, or manual):

1. **Summarize** — 3–5 bullet executive summary
2. **Extract action items** — Owner, due date (if mentioned), description
3. **Identify technical scoping items** — Architecture decisions, requirements, constraints
4. **Save outputs** — Write to `workflows/meeting-notes/YYYY-MM-DD-meeting-name.md` and append action items to `workflows/action-items/action-items.md`

### Meeting note template

```markdown
# [Meeting Title] — YYYY-MM-DD

## Summary
- [Bullet summary]

## Action Items
| Owner | Item | Due | Status |
|-------|------|-----|--------|
| | | | open |

## Technical Scoping
- [Item]

## Raw transcript (optional)
<details><summary>Transcript</summary>
...
</details>
```

## Workflow 2: Action Item Extraction

When extracting from a transcript:

- **Owner**: Infer from "Nick to...", "@nick", "I'll...", or "unassigned"
- **Due date**: Infer from "by Friday", "next week", "EOD" or leave blank
- **Status**: Default `open`

Append to `workflows/action-items/action-items.md` using the table format there.

## Workflow 3: Daily Briefing Preparation

When the user asks for a "daily briefing", "morning brief", or "what's on today":

1. Read `workflows/action-items/action-items.md` — filter items due today or overdue
2. Read recent `workflows/meeting-notes/*.md` — last 2–3 days
3. Read `workflows/scoping/` — recent scoping updates
4. Format as a briefing (see template below)
5. Optionally write to `workflows/briefings/YYYY-MM-DD-briefing.md`

### Briefing template

```markdown
# Daily Briefing — YYYY-MM-DD

## Today's Follow-Ups
- [ ] [Owner]: [Item] (due [date])

## Recent Meeting Highlights
- [Meeting]: [Key point]

## Technical Scoping Updates
- [Item]

## Ready for Slack
(Copy the above into Slack when ready)
```

## Workflow 4: Technical Scoping Consolidation

When the user asks to consolidate scoping or add scoping items:

1. Extract from meeting notes, docs, or user input
2. Add to `workflows/scoping/scoping-items.md` with: project, item, source, date
3. Deduplicate similar items when possible

## Quick Commands

User can say:
- "Summarize this transcript" (with transcript pasted)
- "Extract action items from this meeting"
- "Give me my daily briefing"
- "Add this to scoping: [item]"
- "What follow-ups do I have for today?"
