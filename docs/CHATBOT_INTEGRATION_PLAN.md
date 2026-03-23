# Chatbot Integration Plan

## Overview

Integrate TWO chatbots directly into the presentation slides:
1. **Analytics Chatbot** - Answers questions about ticket data
2. **Self-Service Chatbot** - Answers common questions to reduce ticket pressure

## Part 1: Chatbot UI Components

### Component Structure

```
src/components/
├── ChatbotWidget.jsx          # Base chatbot widget component
├── AnalyticsChatbot.jsx       # Analytics chatbot (queries ticket data)
└── SelfServiceChatbot.jsx     # Self-service chatbot (knowledge base)
```

### Features

**Analytics Chatbot:**
- Queries Agent Builder API (`ods-analytics-assistant`)
- Answers questions like:
  - "What tickets were submitted last week?"
  - "What are the most common IT issues?"
  - "Show me resolution times by category"
- Displays results in formatted cards/tables

**Self-Service Chatbot:**
- Queries Agent Builder API (`ods-ticket-submission-assistant`)
- Answers questions like:
  - "How do I reset my password?"
  - "How do I connect to VPN?"
  - "My email isn't working"
- Provides step-by-step instructions
- Shows self-service links

### UI Design

- **Floating widget** in bottom-right corner
- **Expandable chat window** with message history
- **Typing indicator** while waiting for response
- **Formatted responses** with links and code blocks
- **Error handling** for API failures

## Part 2: API Integration

### Agent Builder API Calls

**Endpoint:** `POST /api/agent_builder/converse`

**Request:**
```javascript
{
  "input": "user question",
  "agent_id": "ods-analytics-assistant" // or "ods-ticket-submission-assistant"
}
```

**Response:**
```javascript
{
  "response": "agent response text",
  "citations": [...],
  "tool_calls": [...]
}
```

### Implementation

```javascript
// src/utils/agentBuilderAPI.js
async function queryAgent(question, agentId) {
  const response = await fetch(`${KIBANA_URL}/api/agent_builder/converse`, {
    method: 'POST',
    headers: {
      'Authorization': `ApiKey ${API_KEY}`,
      'Content-Type': 'application/json',
      'kbn-xsrf': 'true'
    },
    body: JSON.stringify({
      input: question,
      agent_id: agentId
    })
  });
  return await response.json();
}
```

## Part 3: Presentation Integration

### Option A: Embedded in ODSDemoScene

Add chatbot widgets directly to the demo scene:
- Analytics chatbot widget
- Self-service chatbot widget
- Both visible/accessible during demo

### Option B: Separate Chatbot Scene

Create new scene:
- `ChatbotDemoScene.jsx`
- Showcase both chatbots side-by-side
- Interactive demo of chatbot capabilities

### Option C: Both

- Embed widgets in ODSDemoScene for live demo
- Add separate scene for focused chatbot demonstration

## Part 4: Configuration

### Environment Variables

```javascript
// .env or config
VITE_KIBANA_URL=https://your-cluster.kb.region.aws.elastic-cloud.com
VITE_ELASTIC_API_KEY=your-api-key
VITE_ANALYTICS_AGENT_ID=ods-analytics-assistant
VITE_SUBMISSION_AGENT_ID=ods-ticket-submission-assistant
```

### Security

- API keys stored in environment variables
- Not exposed in client-side code (use proxy if needed)
- Or use server-side proxy for API calls

## Implementation Steps

1. ✅ Create chatbot widget components
2. ✅ Create API utility functions
3. ✅ Integrate into ODSDemoScene
4. ✅ Add error handling and loading states
5. ✅ Style and animate chatbot UI
6. ✅ Test with real agent queries
7. ⏭️ Add configuration for API endpoints

## Questions to Answer

1. **API Key Security:** Should we use a proxy server or is API key in env vars acceptable?
2. **UI Placement:** Embedded in demo scene or separate scene?
3. **Styling:** Match Elastic brand or custom chatbot style?
4. **Features:** Do we need chat history, export, etc.?
