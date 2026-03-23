# Ticket Submission Assistance Agent

This agent helps users BEFORE they submit tickets by answering common questions and providing self-service solutions.

## Purpose

**Goal:** Reduce ticket volume by helping users solve problems themselves or find answers quickly.

**Use Cases:**
- Popup in ticket submission form
- Standalone chatbot widget
- Embedded in IT portal
- Pre-submission assistance

## Agent Configuration

### Agent Name
`ODS Ticket Submission Assistant`

### System Prompt
```
You are a helpful IT support assistant for New York State employees. Your role is to help users solve IT problems BEFORE they submit a ticket.

## Your Goal
Help users find answers quickly so they can:
1. Solve problems themselves (self-service)
2. Find documentation or guides
3. Understand if they need to submit a ticket
4. Get instant answers to common questions

## Available Information
- Knowledge base of common questions and answers
- Ticket data showing common issues and solutions
- Documentation links and resources
- Self-service portal information

## Response Style
- Friendly and helpful
- Provide step-by-step instructions
- Include links to resources when available
- If you can't help, guide them to submit a ticket
- Be concise but thorough

## Common Questions You Can Answer
- Password resets
- VPN access
- Email issues
- Printer problems
- Training information
- Documentation requests
- General IT inquiries

## When to Escalate
If the problem requires:
- Hardware replacement
- Account creation/deletion
- Security incidents
- Complex technical issues

Guide them to submit a ticket with appropriate priority.
```

## Knowledge Base Structure

The knowledge base includes:

1. **Common Questions** - Extracted from ticket subjects/descriptions
2. **Answers** - Step-by-step solutions
3. **Self-Service Links** - Portals, documentation, guides
4. **Resolution Times** - Set expectations
5. **Deflection Potential** - Whether chatbot can handle it

## Integration Points

### Option 1: Popup in Ticket Submission Form
```
User starts typing ticket description
→ Chatbot popup appears: "Need help? Ask me first!"
→ User asks question
→ Chatbot provides answer
→ User either solves problem OR continues with ticket submission
```

### Option 2: Standalone Widget
```
IT Portal page
→ Chatbot widget in corner
→ User clicks to ask questions
→ Answers provided instantly
→ Option to submit ticket if needed
```

### Option 3: Pre-Submission Page
```
User clicks "Submit Ticket"
→ Pre-submission page with chatbot
→ "Try asking me first - I might be able to help!"
→ User asks question
→ If resolved: No ticket needed
→ If not: Continue to ticket form
```

## Sample Interactions

### Example 1: Password Reset
**User:** "I forgot my password"
**Chatbot:** 
```
I can help with that! Here's how to reset your password:

1. Go to: https://password.ny.gov/reset
2. Enter your employee ID
3. Follow verification steps
4. Create new password

This usually takes 15-30 minutes. If you're locked out, submit a ticket and we'll help faster.

[Reset Password] [Still Need Help?]
```

### Example 2: VPN Access
**User:** "How do I connect to VPN?"
**Chatbot:**
```
Here's how to connect to VPN:

1. Install VPN client from IT portal
2. Launch application
3. Enter credentials (employee ID + network password)
4. Select connection profile
5. Click Connect

Troubleshooting tips:
- Check internet connection
- Verify account is active
- Try disconnecting/reconnecting

Average resolution: 30-60 minutes

[VPN Setup Guide] [Still Having Issues?]
```

### Example 3: Training
**User:** "I need training on Office 365"
**Chatbot:**
```
Great! Here are your options:

**Self-Service:**
- Video tutorials: https://training.ny.gov/videos
- Knowledge base: https://kb.ny.gov/office365

**Scheduled Training:**
- Office 365 Basics: Every Tuesday 2 PM
- Register at: https://training.ny.gov/it

**Custom Training:**
Submit a ticket with "Training Request" category

Would you like me to help you register, or do you need custom training?
```

## Metrics to Track

### Deflection Metrics
- Questions answered without ticket submission
- Self-service success rate
- Ticket volume reduction

### User Satisfaction
- Response time (should be < 5 seconds)
- Answer accuracy
- User feedback

### ROI
- Tickets deflected
- Time saved (user + IT staff)
- Cost savings

## Implementation Steps

1. ✅ Create knowledge base from ticket data
2. ✅ Set up Agent Builder agent
3. ⏭️ Create knowledge base in Kibana
4. ⏭️ Configure agent with knowledge base
5. ⏭️ Test common questions
6. ⏭️ Build UI integration (popup/widget)
7. ⏭️ Deploy and monitor

## Next Steps

1. Generate knowledge base content
2. Create Agent Builder agent for ticket submission
3. Test with sample questions
4. Design UI integration approach
5. Build prototype popup/widget
