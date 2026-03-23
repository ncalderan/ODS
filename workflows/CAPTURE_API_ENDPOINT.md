# How to Capture the Workflow Execution API Endpoint

Since the workflow execution API endpoints exist but aren't accessible with API key authentication, we need to see what Kibana actually calls when executing a workflow manually.

## Step-by-Step Instructions

1. **Open Kibana**
   - Navigate to: Stack Management → Workflows
   - Click on your workflow: "send-email-workflow"

2. **Open Browser DevTools**
   - Press `F12` (or right-click → Inspect)
   - Go to the **Network** tab
   - Make sure "Preserve log" is checked (so requests don't clear)

3. **Prepare to Execute**
   - In the workflow page, fill in the form fields:
     - Email: `test@example.com`
     - Subject: `Test Subject`
     - Body: `Test body` (optional)
   - **Don't click "Run" yet!**

4. **Start Recording**
   - In the Network tab, click the **Clear** button (trash icon) to clear existing requests
   - Make sure the Network tab is visible and ready

5. **Execute the Workflow**
   - Click the **"Run workflow"** or **"Execute"** button in Kibana UI
   - Watch the Network tab for new requests

6. **Find the API Call**
   - Look for a **POST** request (usually shows as POST in the Method column)
   - The URL should contain `/api/workflows/` or similar
   - Click on that request

7. **Copy the Information**
   - **Request URL**: Copy the full endpoint URL
   - **Request Headers**: Check all headers (especially Authorization, Content-Type, kbn-xsrf)
   - **Request Payload**: Copy the exact JSON body structure

8. **Share the Details**
   - Share all three pieces of information so we can update the code

## What to Look For

The API call will likely look something like:
- **URL**: `/api/workflows/...` or `/internal/workflows/...`
- **Method**: `POST`
- **Headers**: May include session cookies or different auth
- **Body**: JSON with your input values

## Alternative: Check Kibana Source Code

If you have access to Kibana source code or can inspect the JavaScript:
1. Open DevTools → Sources tab
2. Search for "workflow" and "execute" or "run"
3. Find the API call function
4. Note the endpoint pattern

## If No API Endpoint Exists

If workflows can only be executed through the UI (no public API), we have alternatives:
1. **Webhook Trigger**: Configure workflow to trigger via webhook
2. **Scheduled Trigger**: Use scheduled execution (not ideal for on-demand)
3. **Browser Automation**: Use Playwright/Puppeteer to automate Kibana UI (not recommended for production)
4. **Elastic Agent**: Use Elastic Agent to trigger workflows

Let me know what you find!
