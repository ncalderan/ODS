# Ticket Submission Chatbot Setup Guide

This guide walks you through setting up the ticket submission assistance chatbot that helps users BEFORE they submit tickets.

## Overview

**Purpose:** Reduce ticket volume by helping users solve problems themselves or find answers quickly.

**What it does:**
- Answers common IT questions instantly
- Provides step-by-step self-service instructions
- Guides users to documentation and portals
- Helps determine if a ticket is actually needed

## Prerequisites

- ✅ Elastic Cloud instance configured
- ✅ Ticket data ingested (`ods-tickets` index)
- ✅ Knowledge base ingested (`ods-knowledge-base` index)

## Quick Setup

### 1. Verify Knowledge Base Data

```bash
# Check knowledge base index exists
curl -X GET "https://your-cluster.es.region.aws.elastic-cloud.com:443/ods-knowledge-base/_search" \
  -H "Authorization: ApiKey YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"size": 5}'
```

### 2. Create Knowledge Base in Kibana

1. Go to **Machine Learning > Knowledge Base**
2. Click **Create Knowledge Base**
3. Name: `ODS Ticket Submission KB`
4. Select index: `ods-knowledge-base`
5. Click **Create**

### 3. Configure Agent

1. Go to **Machine Learning > Agent Builder**
2. Find agent: **ODS Ticket Submission Assistant**
3. Click **Edit**
4. Under **Knowledge Base**, select: `ODS Ticket Submission KB`
5. Verify **Tools** are attached:
   - `ticket-submission-kb-search`
   - `ticket-submission-similar-tickets`
   - `ticket-submission-resolution-time`
   - `ticket-submission-keyword-search`
   - `ticket-submission-common-solutions`
6. Save

**Note:** Tools are automatically created via `scripts/add-ticket-submission-tools.py`

### 4. Test the Agent

In Agent Builder, try these questions:

- "How do I reset my password?"
- "How do I connect to VPN?"
- "My email isn't working"
- "Printer not working"
- "How do I get training?"

## Data Available

### Knowledge Base Content

The knowledge base includes 7 categories:

1. **Password Reset** - Self-service portal instructions
2. **VPN Access** - Connection guides and troubleshooting
3. **Email Issues** - Outlook and web access help
4. **Printer Problems** - Quick fixes and setup
5. **Training** - Registration and resources
6. **Documentation** - Links to guides and KB
7. **General Inquiries** - Service desk info

### Ticket Data Insights

The chatbot can also reference ticket data to provide:
- Average resolution times
- Common issues and solutions
- Self-service success rates

## Integration Options

### Option 1: Popup in Ticket Form (Recommended)

Shows chatbot popup when user starts typing ticket description.

**Benefits:**
- Non-intrusive
- Context-aware (sees what user is typing)
- High deflection potential

**See:** `docs/UI_INTEGRATION.md` for implementation

### Option 2: Standalone Widget

Floating chatbot widget on IT portal pages.

**Benefits:**
- Always available
- Easy to find
- Can be embedded anywhere

### Option 3: Pre-Submission Page

Intermediate page before ticket form.

**Benefits:**
- Forces users to try chatbot first
- Highest deflection potential
- Clear metrics

## Files Created

```
ODS/
├── data-generation/
│   ├── generate_knowledge_base.py    # Generate KB content
│   └── knowledge_base.json           # KB data (7 entries)
├── ingestion/python/
│   └── ingest_knowledge_base.py      # Ingest KB to Elasticsearch
├── agent-builder/
│   └── ticket-submission-agent.md    # Agent documentation
├── scripts/
│   └── create-ticket-submission-agent.py  # Create agent via API
└── docs/
    ├── TICKET_SUBMISSION_CHATBOT_SETUP.md  # This file
    └── UI_INTEGRATION.md              # UI integration guide
```

## Manual Setup Steps

If you prefer manual setup:

### 1. Generate Knowledge Base

```bash
cd data-generation
python3 generate_knowledge_base.py
```

### 2. Ingest Knowledge Base

```bash
export ELASTIC_ENDPOINT="https://your-cluster.es.region.aws.elastic-cloud.com"
export ELASTIC_API_KEY="your-api-key"

python3 ingestion/python/ingest_knowledge_base.py
```

### 3. Create Agent in Kibana UI

1. Go to **Machine Learning > Agent Builder**
2. Click **Create Agent**
3. Name: `ODS Ticket Submission Assistant`
4. Description: `Helps users solve IT problems before submitting tickets`
5. System Prompt: (see `agent-builder/ticket-submission-agent.md`)
6. Add Knowledge Base: `ODS Ticket Submission KB`
7. Save

## Testing

### Test Questions

Try these in the Agent Builder chat:

```
"How do I reset my password?"
"VPN not working"
"Email login issues"
"Printer offline"
"How do I get training?"
"Where can I find documentation?"
"IT service desk hours"
```

### Expected Behavior

- ✅ Provides step-by-step instructions
- ✅ Includes self-service links
- ✅ Mentions average resolution times
- ✅ Offers to help submit ticket if needed
- ✅ Friendly and helpful tone

## Metrics to Track

### Deflection Metrics
- Questions answered
- Tickets prevented
- Self-service success rate

### Performance Metrics
- Response time (< 5 seconds)
- Answer accuracy
- User satisfaction

### ROI
- Ticket volume reduction
- Time saved (user + IT staff)
- Cost savings

## Next Steps

1. ✅ Knowledge base created
2. ✅ Agent created
3. ⏭️ Create knowledge base in Kibana UI
4. ⏭️ Attach knowledge base to agent
5. ⏭️ Test with sample questions
6. ⏭️ Build UI integration (see `docs/UI_INTEGRATION.md`)
7. ⏭️ Deploy and monitor

## Troubleshooting

### Agent can't find knowledge base
- Verify knowledge base exists in Kibana
- Check agent has knowledge base attached
- Ensure index `ods-knowledge-base` exists

### Agent gives generic answers
- Check knowledge base content is ingested
- Verify knowledge base is attached to agent
- Test knowledge base search directly

### Slow responses
- Check Elasticsearch cluster health
- Verify knowledge base index is optimized
- Consider reducing knowledge base size

## Support

For issues or questions:
- Check `agent-builder/ticket-submission-agent.md` for agent details
- See `docs/UI_INTEGRATION.md` for UI integration help
- Review `docs/CHATBOT_DEFLECTION_ANALYSIS.md` for deflection metrics
