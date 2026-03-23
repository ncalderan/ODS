# API Response Fix

## Problem

Chatbot was displaying `[object Object]` instead of the actual response text.

## Root Cause

The Agent Builder API returns a nested structure:
```json
{
  "response": {
    "message": "Actual response text here"
  },
  "steps": [...],
  "conversation_id": "..."
}
```

But the code was trying to access `result.response` directly as a string.

## Fix Applied

Updated `ChatbotWidget.jsx` to correctly extract the response:

```javascript
// Correct extraction
if (result.response && result.response.message) {
  responseText = result.response.message
}
```

## Response Structure

Agent Builder API returns:
```json
{
  "conversation_id": "uuid",
  "steps": [
    {
      "type": "reasoning",
      "reasoning": "..."
    },
    {
      "type": "tool_call",
      "tool_call_id": "...",
      "tool_id": "...",
      "results": [...]
    }
  ],
  "response": {
    "message": "The actual response text"
  },
  "time_to_first_token": 16275,
  "time_to_last_token": 16864,
  "model_usage": {...}
}
```

## What Changed

1. ✅ Extract `result.response.message` (correct path)
2. ✅ Added fallbacks for other possible structures
3. ✅ Added console warning for unexpected structures
4. ✅ Ensure response is always a string before rendering

## Testing

The chatbot should now display the actual response text instead of `[object Object]`.

Try asking: "How do I reset my password?" and you should see the actual answer!
