# Elastic Workflows for ODS Demo

This directory contains Elastic Workflow definitions for the ODS demo.

## Day-to-Day Workflows (Cursor-centered)

Meeting review, action items, and daily briefings run in **Cursor** via the `day-to-day-workflows` skill:

- **`meeting-notes/`** — Meeting summaries (paste transcripts, ask Cursor to process)
- **`action-items/action-items.md`** — Consolidated follow-ups
- **`scoping/scoping-items.md`** — Technical scoping items
- **`briefings/`** — Daily briefing output (copy to Slack)

See [DAY_TO_DAY_WORKFLOWS_PROPOSAL.md](DAY_TO_DAY_WORKFLOWS_PROPOSAL.md) for the full proposal.

## Workflows

### send-email-workflow.yaml

Sends password reset instructions via email.

**Features:**
- Accepts email address, subject, and optional body
- Sends HTML and plain text email
- Includes New York State branding
- Retry logic for reliability
- Error logging

**Setup:**

1. **Import into Kibana:**
   - Go to: Stack Management → Workflows
   - Click "Import workflow"
   - Select `send-email-workflow.yaml`
   - Update the `consts.smtp_api_url` and `consts.smtp_api_key` with your email service credentials

2. **Configure Email Service:**
   
   **Option A: SendGrid**
   - Sign up at https://sendgrid.com
   - Create an API key
   - Update `smtp_api_url` to: `https://api.sendgrid.com/v3/mail/send`
   - Update `smtp_api_key` with your SendGrid API key

   **Option B: SMTP via HTTP API**
   - Use any email service with HTTP API (Mailgun, AWS SES, etc.)
   - Update the workflow `http` step with your service's API endpoint and authentication

3. **Test the Workflow:**
   - In Kibana Workflows UI, click "Run workflow"
   - Enter test email address
   - Verify email is received

**Usage from Presentation:**

The presentation app (`WorkflowsScene`) triggers this workflow via the Kibana API.

**Important:** After importing the workflow, check the actual workflow ID in Kibana:
1. Go to: Stack Management → Workflows
2. Find your workflow in the list
3. Click on it to see details
4. Note the workflow ID (might be different from the name)

The code tries multiple API endpoint formats:
- `/api/workflows/workflows/{workflow-id}/execute`
- `/api/workflows/workflows/{workflow-id}/run`
- `/api/workflows/execute` (with workflow_id in body)

**If the workflow ID is different**, update `WorkflowsScene.jsx`:
```javascript
// Change 'send-email-workflow' to your actual workflow ID
url: `${API_BASE}/workflows/workflows/YOUR-ACTUAL-WORKFLOW-ID/execute`
```

## Workflow Structure

```yaml
name: "Workflow Name"
description: "What it does"
tags: ["category"]

triggers:
  - type: manual  # or scheduled, alert

inputs:
  - name: param_name
    type: string
    required: true

steps:
  - name: "step_name"
    type: "http"  # or other action types
    with:
      # Step configuration

consts:
  api_key: "value"
```

## API Endpoints

The workflow can be triggered via:

1. **Kibana UI** - Manual execution
2. **Kibana API** - Programmatic execution
   ```
   POST /api/workflows/workflows/{workflow_id}/execute
   ```
3. **Scheduled Trigger** - Automatic execution (if configured)

## Notes

- Workflows are stored in Kibana and can be exported/imported
- Use `consts` for configuration values (API keys, URLs)
- Use `inputs` for runtime parameters
- Workflows support retry logic, error handling, and conditional steps
- See Elastic Workflows documentation for more action types

## Known Issues

- **Connector ID Bug**: There's a known bug in versions before 9.3.1 where the connector-id may not be recognized correctly even when it exists. This is fixed in Kibana 9.3.1+.
- If you encounter "Connector not found" errors, upgrade to Kibana 9.3.1 or later.
