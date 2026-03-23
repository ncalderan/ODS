# Workflow Integration with Agent Builder

Instead of calling workflows directly from the frontend (which has browser cookie/auth limitations), you can enable workflows as **tools** in your Elastic Agent Builder agents.

## Benefits

✅ **No cookie handling needed** - Agent runs server-side  
✅ **Natural conversation** - Users just chat, agent decides when to trigger workflows  
✅ **Better UX** - Seamless integration with chatbot  
✅ **Automatic parameter extraction** - Agent extracts email, subject, etc. from conversation  

## How It Works

1. **User asks**: "How do I reset my password?"
2. **Agent responds**: Provides instructions from knowledge base
3. **Agent offers**: "Would you like me to send you password reset instructions via email?"
4. **If user agrees**: Agent executes the workflow tool automatically
5. **Workflow runs**: Sends email with password reset instructions
6. **Agent confirms**: "I've sent password reset instructions to your email"

## Setup

### Step 1: Add Workflow as Tool to Agent

Run the script to add the workflow tool to your knowledge base agent:

```bash
cd /Users/nicholascalderan/Labs/ODS
export KIBANA_URL="https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243"
export ELASTIC_API_KEY="your-api-key"
# Or use basic auth:
export KIBANA_USERNAME="logen"
export KIBANA_PASSWORD="changeme"

python3 scripts/add-workflow-tool-to-agent.py
```

### Step 2: Verify in Kibana UI

1. Go to **Machine Learning → Agent Builder**
2. Click on **ods-ticket-submission-assistant**
3. Go to **Tools** tab
4. Verify **send_password_reset_email** tool is listed
5. Check that it's enabled (checkbox checked)

### Step 3: Test

In the agent chat, try:
- "How do I reset my password?"
- "Send me password reset instructions"
- "I need to reset my password, send me an email"

The agent should:
1. Answer with instructions
2. Offer to send email
3. Execute the workflow when you agree

## Manual Setup (Alternative)

If the script doesn't work, you can add the workflow tool manually:

1. **Navigate to Agent Builder**
   - Go to: **Machine Learning → Agent Builder**
   - Click **More → View all tools → New tool**

2. **Create Workflow Tool**
   - **Type**: Select **Workflow**
   - **Name**: `send_password_reset_email`
   - **Description**: `Sends password reset instructions via email to a user. Use this when a user asks how to reset their password or requests password reset instructions.`
   - **Workflow**: Select `Send Email - Password Reset Instructions` (or workflow ID: `2575fa73-2e72-4368-bf33-7bb7766310a1`)
   - **Tags**: `email`, `password-reset`, `notification`
   - Click **Save**

3. **Assign to Agent**
   - Go to **ods-ticket-submission-assistant** agent
   - Click **Edit → Tools**
   - Check the box for `send_password_reset_email`
   - Click **Save**

## Workflow Tool Configuration

The workflow tool automatically detects parameters from the workflow YAML:

- **email** (required): Recipient email address
- **subject** (required): Email subject line (defaults to "ODS Demo - Password Reset Information")
- **body** (optional): Custom email body

The agent will extract these from the conversation:
- Email: "Send to john@example.com" or "my email is..."
- Subject: Usually uses default
- Body: Usually uses workflow default

## Testing

### Via Agent Chat UI

1. Open Kibana → Agent Builder → ods-ticket-submission-assistant
2. Start a conversation
3. Ask: "How do I reset my password?"
4. Agent should offer to send email
5. Provide your email when asked
6. Agent executes workflow
7. Check your email!

### Via Presentation App

The chatbot widget in your presentation app (`ChatbotWidget`) already uses this agent. Users can:

1. Click the chatbot button
2. Ask about password reset
3. Agent offers to send email
4. Workflow executes automatically

## Troubleshooting

### Tool Not Showing Up

- Verify workflow exists and is enabled in Kibana
- Check workflow ID matches: `2575fa73-2e72-4368-bf33-7bb7766310a1`
- Ensure agent has access to workflow tool

### Agent Not Triggering Workflow

- Check tool description - agent uses this to decide when to call it
- Make sure tool is enabled in agent configuration
- Try more explicit requests: "Send me password reset email to john@example.com"

### Workflow Execution Fails

- Check workflow connector (Elastic-Cloud-SMTP) is configured
- Verify workflow inputs match what agent is sending
- Check workflow execution logs in Kibana

## Next Steps

Once this is working, you can:

1. **Add more workflows** as tools (e.g., ticket creation, notifications)
2. **Update agent instructions** to mention workflow capabilities
3. **Test different scenarios** to ensure agent triggers workflows appropriately
4. **Remove direct workflow execution** from WorkflowsScene (since agent handles it now)
