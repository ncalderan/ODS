# How to Find the Workflow Execution API Request

## ⚠️ What You're Currently Seeing

The data you're sharing is **analytics/telemetry** (click tracking), NOT the API request. 

**Analytics data looks like:**
- `event_type: "click"`
- `applicationId: "workflows"`
- `properties: {target: [...]}`
- This is NOT what we need!

## ✅ What We Need

We need the **actual API POST request** that executes the workflow.

## Step-by-Step Instructions

### 1. Open Kibana Workflow Page
- Go to: **Stack Management → Workflows**
- Click: **"Send Email - Password Reset Instructions"**
- Make sure you're on the workflow editor page

### 2. Open DevTools Network Tab
- Press **F12** (or Cmd+Option+I on Mac)
- Click the **Network** tab at the top
- You should see a list/table of network requests

### 3. Filter the Network Tab
Look for filter buttons at the top of the Network tab:
- Click **"Fetch/XHR"** filter button
- OR use the filter/search box and type: `workflow` or `api`
- This filters out analytics, images, CSS, etc.

### 4. Clear Existing Requests
- Click the **Clear** button (🚫 or trash icon) in the Network tab
- This clears all existing requests so you only see new ones

### 5. Prepare to Execute
- In the workflow page, fill in the form:
  - **Email**: `test@example.com`
  - **Subject**: `Test`
  - **Body**: (optional, can leave empty)

### 6. Execute and Watch Network Tab
- **Before clicking Run**: Make sure Network tab is visible and cleared
- Click the **"Run workflow"** button (▶️ play icon) in Kibana UI
- **Immediately watch the Network tab** - new requests should appear

### 7. Find the POST Request
Look for a row in the Network tab that shows:
- **Method**: `POST` (shown in a column)
- **Name/URL**: Contains `/api/workflows/` or `/internal/workflows/`
- **Type**: `xhr` or `fetch` (not `document`, `script`, `img`, etc.)
- **Status**: Usually `200` (success) or shows an error code

**It should look something like:**
```
POST  /api/workflows/workflow-2575fa73-2e72-4368-bf33-7bb7766310a1/run  200  xhr
```

### 8. Click on the POST Request
Click on that POST request row to see details in panels below:

**A. Headers Tab:**
- Scroll to **"Request Headers"** section
- Find and copy:
  - **Request URL**: Full URL like `/api/workflows/workflow-.../run`
  - **Cookie**: The full cookie value (long string)
  - **kbn-xsrf**: Usually `true` or a token
  - **Content-Type**: Usually `application/json`

**B. Payload Tab (or "Request" tab):**
- Copy the JSON body
- Should look like:
```json
{
  "email": "test@example.com",
  "subject": "Test",
  "body": ""
}
```

**C. Response Tab:**
- Check what the response looks like
- If successful (200), note the response structure

## What If You Don't See a POST Request?

If no POST request appears when you click "Run workflow":

1. **Check WebSocket connections:**
   - Look for `WS` (WebSocket) requests in Network tab
   - Workflows might use WebSockets for execution

2. **Check if workflow executed:**
   - Did the workflow actually run in the UI?
   - Check the "Executions" tab in Kibana workflow page
   - If it executed, there should be an execution log

3. **Try a different approach:**
   - Check the "Executions" tab after running
   - Look for API calls related to fetching execution details
   - The execution might happen via a different mechanism

## Alternative: Check Execution Logs

If you can't find the POST request:

1. After running the workflow, go to the **"Executions"** tab in Kibana
2. Click on the execution that just ran
3. Open Network tab and look for requests that fetch execution details
4. These might reveal the API structure

## Share This Information

Once you find the POST request, share:

1. **Full Request URL** (from Headers → Request URL)
2. **Cookie header value** (from Headers → Request Headers → Cookie)
3. **Request Payload** (from Payload/Request tab)
4. **Response** (if visible, from Response tab)

## Still Having Trouble?

If you're still seeing analytics data:
- Make sure you're on the **Network** tab, not Console
- Use the **XHR/Fetch filter** to hide analytics
- Look for requests with **POST** method, not GET
- The request should appear **immediately** when you click "Run workflow"
