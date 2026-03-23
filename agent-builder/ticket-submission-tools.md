# Ticket Submission Agent Tools

This document describes the ES|QL tools available to the Ticket Submission Assistant agent.

## Purpose

These tools help the agent:
1. **Find answers** in the knowledge base
2. **Reference similar tickets** to show how issues were resolved
3. **Set expectations** with resolution time data
4. **Determine self-service potential** for different issue types
5. **Search ticket data** for relevant information

## Available Tools

### 1. Knowledge Base Search (`ticket-submission-kb-search`)

**Purpose:** Search the knowledge base for answers by category or subcategory.

**Use When:**
- User asks a common question (password reset, VPN, email, etc.)
- Need to find self-service solutions
- Looking for step-by-step instructions

**Parameters:**
- `category` (optional): access, network, software, hardware, other
- `subcategory` (optional): password_reset, vpn, email, printer, training, documentation, general_inquiry
- `limit` (optional): Maximum results (default: 10)

**Example Usage:**
```
User: "How do I reset my password?"
Agent: Use ticket-submission-kb-search with category="access", subcategory="password_reset"
```

### 2. Similar Tickets (`ticket-submission-similar-tickets`)

**Purpose:** Find similar tickets that were resolved to show users how similar issues were solved.

**Use When:**
- User describes a problem
- Need to show examples of resolved similar issues
- Want to provide context about typical resolution times

**Parameters:**
- `category` (optional): Category filter
- `subcategory` (optional): Subcategory filter
- `limit` (optional): Maximum results (default: 5)

**Example Usage:**
```
User: "My email isn't working"
Agent: Use ticket-submission-similar-tickets with category="software", subcategory="email"
Result: Shows 5 similar resolved email tickets with resolution times
```

### 3. Resolution Time (`ticket-submission-resolution-time`)

**Purpose:** Get average resolution time for a category to set user expectations.

**Use When:**
- User asks "How long does this take?"
- Need to set expectations about resolution time
- Want to compare resolution times across categories

**Parameters:**
- `category` (optional): Category filter
- `subcategory` (optional): Subcategory filter

**Returns:**
- Average resolution time (minutes and hours)
- Median resolution time
- Min/max resolution times
- Count of resolved tickets

**Example Usage:**
```
User: "How long does it take to reset a password?"
Agent: Use ticket-submission-resolution-time with subcategory="password_reset"
Result: "Password resets typically take 15-30 minutes on average"
```

### 4. Self-Service Success Rate (`ticket-submission-self-service-rate`)

**Status:** ⚠️ Tool creation in progress (ES|QL validation issues)

**Purpose:** Analyze self-service potential for a category based on resolution complexity.

**Use When:**
- Determining if an issue can be handled by chatbot
- Showing deflection potential
- Explaining why some issues need tickets vs. self-service

**Note:** This tool can be approximated using `ticket-submission-resolution-time` to identify quick resolutions.

### 5. Keyword Search (`ticket-submission-keyword-search`)

**Purpose:** Search tickets by keywords in subject or description.

**Use When:**
- User mentions specific keywords
- Need to find related tickets
- Looking for tickets matching user's description

**Parameters:**
- `keyword` (required): Keyword to search for
- `limit` (optional): Maximum results (default: 10)

**Example Usage:**
```
User: "I'm having trouble with VPN"
Agent: Use ticket-submission-keyword-search with keyword="vpn"
Result: Shows resolved VPN tickets
```

### 6. Common Solutions (`ticket-submission-common-solutions`)

**Purpose:** Get common ticket subjects and descriptions for a category.

**Use When:**
- Need to identify common problems
- Want to show what issues are frequently reported
- Looking for patterns in ticket descriptions

**Parameters:**
- `category` (optional): Category filter
- `subcategory` (optional): Subcategory filter
- `limit` (optional): Maximum results (default: 5)

**Example Usage:**
```
User: "What are common email issues?"
Agent: Use ticket-submission-common-solutions with category="software", subcategory="email"
Result: Shows most common email ticket subjects and descriptions
```

## Tool Selection Strategy

### For Common Questions
1. **First:** Use `ticket-submission-kb-search` to find knowledge base answer
2. **Then:** Use `ticket-submission-resolution-time` to set expectations
3. **Optional:** Use `ticket-submission-similar-tickets` for examples

### For Specific Problems
1. **First:** Use `ticket-submission-keyword-search` with user's keywords
2. **Then:** Use `ticket-submission-similar-tickets` for similar resolved tickets
3. **Finally:** Use `ticket-submission-resolution-time` for expectations

### For Self-Service Assessment
1. Use `ticket-submission-self-service-rate` to determine deflection potential
2. Use `ticket-submission-kb-search` to find self-service solutions
3. Use `ticket-submission-resolution-time` to show quick resolution times

## Best Practices

1. **Start with Knowledge Base:** Always check KB first for common questions
2. **Use Similar Tickets:** Reference resolved tickets to show real examples
3. **Set Expectations:** Always provide resolution time when available
4. **Be Specific:** Use category/subcategory filters to narrow results
5. **Limit Results:** Use small limits (5-10) for better performance

## Integration with System Prompt

The agent's system prompt should guide it to:
- Use knowledge base search for common questions
- Reference similar tickets when helpful
- Always mention resolution times
- Explain self-service potential when relevant
- Use keyword search when user provides specific details

## Example Agent Flow

**User:** "I forgot my password"

**Agent Actions:**
1. Call `ticket-submission-kb-search` with subcategory="password_reset"
2. Call `ticket-submission-resolution-time` with subcategory="password_reset"
3. Call `ticket-submission-self-service-rate` with subcategory="password_reset"

**Agent Response:**
```
I can help with that! Here's how to reset your password:

1. Go to: https://password.ny.gov/reset
2. Enter your employee ID
3. Follow verification steps
4. Create new password

Password resets typically take 15-30 minutes on average. 
90% of password reset issues can be handled via self-service portal.

[Reset Password] [Still Need Help?]
```

## Troubleshooting

### Tool Not Found
- Verify tool was created: Check Agent Builder > Tools
- Ensure agent has tool attached: Check agent configuration

### No Results
- Check if category/subcategory values match index data
- Verify index exists: `ods-knowledge-base` and `ods-tickets`
- Try broader search (remove filters)

### Slow Performance
- Use smaller limits
- Be specific with category/subcategory filters
- Consider caching common queries
