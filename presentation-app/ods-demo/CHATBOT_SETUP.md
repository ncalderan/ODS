# Chatbot Setup Guide

## Quick Start

### 1. Configure Environment Variables

Create `.env` file:

```bash
cd presentation-app/ods-demo
cp .env.example .env
```

Edit `.env`:

```env
VITE_KIBANA_URL=https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com
VITE_ELASTIC_API_KEY=Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ==
VITE_ANALYTICS_AGENT_ID=ods-analytics-assistant
VITE_SUBMISSION_AGENT_ID=ods-ticket-submission-assistant
```

### 2. Start Presentation

```bash
npm run dev
```

### 3. Test Chatbots

1. Navigate to "AI Chatbots" scene
2. Click on a chatbot card
3. Chat widget appears
4. Ask a question!

## Chatbots Available

### Analytics Assistant
- **Questions about:** Ticket data, analytics, trends
- **Try:** "What tickets were submitted last week?"

### Self-Service Assistant
- **Questions about:** Common IT issues, how-to guides
- **Try:** "How do I reset my password?"

## Performance Testing

Run performance test:

```bash
cd ../..
export ELASTIC_ENDPOINT="https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com"
export ELASTIC_API_KEY="your-api-key"
python3 scripts/test-kb-agent-performance.py
```

## Troubleshooting

See `docs/CHATBOT_UI_COMPLETE.md` for detailed troubleshooting.
