# Quick Guide: Add Workflow Tool to Agent (UI Method)

Since the API has permission issues finding workflows, use the Kibana UI:

## Steps (Takes 2 minutes)

1. **Open Agent Builder**
   - Go to: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243/app/ml/ai_assistants`
   - Click on **ods-ticket-submission-assistant**

2. **Go to Tools Tab**
   - Click the **Tools** tab
   - Click **Add tool** or **View all tools**

3. **Create Workflow Tool**
   - Click **New tool**
   - **Type**: Select **Workflow**
   - **ID**: `send_password_reset_email`
   - **Description**: `Sends password reset instructions via email to a user. Use this when a user asks how to reset their password or requests password reset instructions. The workflow will send an email with New York State password reset instructions.`
   - **Workflow**: Select `Send Email - Password Reset Instructions` from dropdown (or workflow ID: `2575fa73-2e72-4368-bf33-7bb7766310a1`)
   - Click **Save**

4. **Assign to Agent**
   - Go back to **ods-ticket-submission-assistant** agent
   - Click **Edit** → **Tools** tab
   - Check the box for `send_password_reset_email`
   - Click **Save**

5. **Test**
   - Go to agent chat
   - Ask: "How do I reset my password?"
   - Agent should offer to send email
   - Provide email when asked
   - Workflow executes automatically!

## Done! ✅

The workflow is now available as a tool. Users can trigger it through natural conversation.
