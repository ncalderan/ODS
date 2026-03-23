# How to Import the Workflow into Kibana

Since the API import isn't available, here's how to manually import the workflow:

## Step-by-Step Instructions

### 1. Open Kibana Workflows

1. Log into your Kibana instance
2. Navigate to: **Stack Management** → **Workflows**
   - Or go directly to: `https://your-kibana-url/app/management/workflows`

### 2. Create/Import Workflow

**Option A: Import from YAML (if available)**
1. Click **"Import workflow"** or **"Create workflow"** button
2. Select **"Import from YAML"** or **"Upload file"**
3. Upload or paste the contents of `send-email-workflow.yaml`

**Option B: Create Manually**
1. Click **"Create workflow"**
2. Give it a name: `Send Email - Password Reset Instructions`
3. Copy the YAML content from `send-email-workflow.yaml`
4. Paste it into the workflow editor
5. Click **"Save"**

### 3. Note the Workflow ID

After saving, Kibana will show you the workflow ID. It might be:
- `send-email-workflow`
- `send-email-password-reset-instructions`
- Or a generated ID like `abc123-def456`

**Important:** Copy this ID - you'll need it!

### 4. Configure Email Service

Before the workflow can send emails, you need to configure an email service:

**Option A: SendGrid (Recommended for demos)**
1. Sign up at https://sendgrid.com (free tier available)
2. Create an API key
3. In the workflow, update the `consts` section:
   ```yaml
   consts:
     smtp_api_url: "https://api.sendgrid.com/v3/mail/send"
     smtp_api_key: "SG.your-actual-api-key-here"
     from_email: "noreply@yourdomain.com"
   ```

**Option B: Other Email Services**
- Mailgun: `https://api.mailgun.net/v3/your-domain/messages`
- AWS SES: Use AWS SES API endpoint
- SMTP: You may need to use a different workflow step type

### 5. Update the Presentation App

Once you have the workflow ID:

1. Open `presentation-app/ods-demo/src/scenes/WorkflowsScene.jsx`
2. Find the line with `workflowId` state (around line 118)
3. Update the default value:
   ```javascript
   const [workflowId, setWorkflowId] = useState('YOUR-ACTUAL-WORKFLOW-ID')
   ```
4. Or use the Advanced section in the UI to set it dynamically

### 6. Test the Workflow

1. In Kibana, go to your workflow
2. Click **"Run workflow"** or **"Execute"**
3. Enter test inputs:
   - Email: `test@example.com`
   - Subject: `Test Email`
4. Click **"Run"**
5. Check if the email was sent

## Troubleshooting

### Workflow not showing up?
- Make sure Elastic Workflows feature is enabled
- Check Stack Management → Feature Flags
- Refresh the page

### Can't import YAML?
- Try creating the workflow manually step by step
- Check the YAML syntax is valid
- Make sure you're using the correct Kibana version (8.15+)

### Email not sending?
- Verify email service credentials are correct
- Check workflow execution logs in Kibana
- Test the email service API directly (e.g., curl to SendGrid)

### API endpoint errors?
- Make sure the workflow ID matches exactly
- Check browser console for detailed error messages
- Verify you're running the dev server (`npm run dev`)

## Quick Reference

**Workflow File:** `workflows/send-email-workflow.yaml`

**Workflow ID Location:** After import, shown in Kibana UI

**Update Code:** `WorkflowsScene.jsx` line ~118

**Test Command:** Run workflow in Kibana UI first, then test from presentation app
