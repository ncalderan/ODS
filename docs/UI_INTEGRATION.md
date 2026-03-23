# UI Integration Guide - Ticket Submission Chatbot

This guide outlines how to integrate the ticket submission chatbot into your UI.

## Overview

The chatbot can be integrated in three ways:
1. **Popup in ticket submission form** (recommended)
2. **Standalone widget** (IT portal)
3. **Pre-submission page** (intermediate step)

## Architecture

```
User Interface (React/HTML)
    ↓
Agent Builder API
    ↓
Knowledge Base (ods-knowledge-base index)
    ↓
Elasticsearch
```

## Option 1: Popup in Ticket Submission Form

### Implementation

```javascript
// In your ticket submission form component
import { useState } from 'react';

function TicketSubmissionForm() {
  const [showChatbot, setShowChatbot] = useState(false);
  const [userQuestion, setUserQuestion] = useState('');
  
  const handleChatbotQuery = async (question) => {
    const response = await fetch('https://your-kibana/api/agent_builder/converse', {
      method: 'POST',
      headers: {
        'Authorization': `ApiKey ${API_KEY}`,
        'Content-Type': 'application/json',
        'kbn-xsrf': 'true'
      },
      body: JSON.stringify({
        input: question,
        agent_id: 'ods-ticket-submission-assistant'
      })
    });
    
    return await response.json();
  };
  
  return (
    <div>
      <form>
        <textarea 
          placeholder="Describe your issue..."
          onChange={(e) => {
            setUserQuestion(e.target.value);
            // Show chatbot popup after user types
            if (e.target.value.length > 20) {
              setShowChatbot(true);
            }
          }}
        />
        
        {showChatbot && (
          <ChatbotPopup 
            initialQuestion={userQuestion}
            onAnswer={(answer) => {
              // User can use answer or continue with ticket
            }}
            onDismiss={() => setShowChatbot(false)}
          />
        )}
      </form>
    </div>
  );
}
```

### Chatbot Popup Component

```javascript
function ChatbotPopup({ initialQuestion, onAnswer, onDismiss }) {
  const [answer, setAnswer] = useState('');
  const [loading, setLoading] = useState(false);
  
  useEffect(() => {
    if (initialQuestion) {
      handleQuery(initialQuestion);
    }
  }, [initialQuestion]);
  
  const handleQuery = async (question) => {
    setLoading(true);
    const result = await queryAgentBuilder(question);
    setAnswer(result.response);
    setLoading(false);
    onAnswer(result.response);
  };
  
  return (
    <div className="chatbot-popup">
      <div className="chatbot-header">
        <h3>💡 Need help? Ask me first!</h3>
        <button onClick={onDismiss}>×</button>
      </div>
      
      <div className="chatbot-body">
        {loading ? (
          <div>Thinking...</div>
        ) : (
          <div>
            <div className="answer">{answer}</div>
            <div className="actions">
              <button onClick={() => onDismiss()}>
                This helped! I don't need a ticket
              </button>
              <button onClick={() => onDismiss()}>
                Still need help - Continue with ticket
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
```

## Option 2: Standalone Widget

### Implementation

```javascript
// Floating chatbot widget (like Intercom)
function ChatbotWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [messages, setMessages] = useState([]);
  
  return (
    <div className="chatbot-widget">
      {isOpen ? (
        <ChatWindow 
          messages={messages}
          onSend={handleSend}
          onClose={() => setIsOpen(false)}
        />
      ) : (
        <button 
          className="chatbot-toggle"
          onClick={() => setIsOpen(true)}
        >
          💬 Need Help?
        </button>
      )}
    </div>
  );
}
```

## Option 3: Pre-Submission Page

### Implementation

```javascript
function PreSubmissionPage() {
  return (
    <div className="pre-submission">
      <h2>Before You Submit a Ticket...</h2>
      <p>Try asking our chatbot - it might be able to help instantly!</p>
      
      <ChatbotInterface 
        onResolved={() => {
          // User solved problem, no ticket needed
          showSuccess("Great! No ticket needed.");
        }}
        onNeedTicket={() => {
          // User still needs ticket, redirect to form
          navigate('/submit-ticket');
        }}
      />
    </div>
  );
}
```

## API Integration

### Query Agent Builder

```javascript
async function queryAgentBuilder(question, agentId = 'ods-ticket-submission-assistant') {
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
  
  if (!response.ok) {
    throw new Error(`Agent query failed: ${response.statusText}`);
  }
  
  return await response.json();
}
```

### Streaming Response (Optional)

For better UX, use streaming:

```javascript
async function queryAgentBuilderStream(question, onChunk) {
  const response = await fetch(`${KIBANA_URL}/api/agent_builder/converse/async`, {
    method: 'POST',
    headers: {
      'Authorization': `ApiKey ${API_KEY}`,
      'Content-Type': 'application/json',
      'kbn-xsrf': 'true'
    },
    body: JSON.stringify({
      input: question,
      agent_id: 'ods-ticket-submission-assistant'
    })
  });
  
  // Handle streaming response
  const reader = response.body.getReader();
  // Process chunks...
}
```

## Styling

### CSS Example

```css
.chatbot-popup {
  position: fixed;
  bottom: 20px;
  right: 20px;
  width: 400px;
  max-height: 600px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.15);
  z-index: 1000;
}

.chatbot-header {
  padding: 16px;
  background: #0B64DD;
  color: white;
  border-radius: 8px 8px 0 0;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chatbot-body {
  padding: 16px;
  max-height: 400px;
  overflow-y: auto;
}

.chatbot-widget {
  position: fixed;
  bottom: 20px;
  right: 20px;
  z-index: 1000;
}

.chatbot-toggle {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: #0B64DD;
  color: white;
  border: none;
  font-size: 24px;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(0,0,0,0.2);
}
```

## Metrics to Track

### Deflection Metrics
- Questions asked
- Answers provided
- Tickets prevented (user clicked "This helped!")
- Tickets still submitted (user clicked "Still need help")

### Performance Metrics
- Response time
- User satisfaction
- Answer accuracy

### Implementation
```javascript
function trackDeflection(event, data) {
  // Send to analytics
  analytics.track('chatbot_deflection', {
    event: event, // 'question_asked', 'ticket_prevented', 'ticket_submitted'
    question: data.question,
    answer_provided: data.answer_provided,
    timestamp: new Date().toISOString()
  });
}
```

## Security Considerations

1. **API Key Management**
   - Store API keys securely (environment variables)
   - Use read-only API keys if possible
   - Rotate keys regularly

2. **Rate Limiting**
   - Implement rate limiting on client side
   - Consider user authentication

3. **Data Privacy**
   - Don't log sensitive information
   - Ensure PII is handled properly

## Example Integration Flow

```
1. User starts typing ticket description
   ↓
2. After 20+ characters, chatbot popup appears
   ↓
3. User can:
   - Ask chatbot directly
   - Continue typing (chatbot analyzes)
   ↓
4. Chatbot provides answer
   ↓
5. User chooses:
   - "This helped!" → No ticket submitted (deflected!)
   - "Still need help" → Continue to ticket form
```

## Next Steps

1. ✅ Knowledge base created
2. ✅ Agent created
3. ⏭️ Create knowledge base in Kibana UI
4. ⏭️ Attach knowledge base to agent
5. ⏭️ Build UI component (React/HTML)
6. ⏭️ Integrate with ticket submission form
7. ⏭️ Test and iterate

## Files Created

- `data-generation/knowledge_base.json` - Q&A knowledge base
- `ingestion/python/ingest_knowledge_base.py` - Ingestion script
- `agent-builder/ticket-submission-agent.md` - Agent documentation
- `docs/UI_INTEGRATION.md` - This file
