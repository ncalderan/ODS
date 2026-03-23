# How to Find the Workflow Execution API Call

You're seeing analytics/telemetry data. We need to find the actual API request.

## Step-by-Step Instructions

### 1. Open Kibana Workflow Page
- Go to: **Stack Management → Workflows**
- Click on: **"Send Email - Password Reset Instructions"**
- URL: `/app/workflows/workflow-2575fa73-2e72-4368-bf33-7bb7766310a1`

### 2. Open DevTools Network Tab
- Press **F12** to open DevTools
- Click the **Network** tab
- **Important**: Make sure you're on the **Network** tab, NOT Console or other tabs

### 3. Filter for XHR/Fetch Requests
- In the Network tab, look for filter buttons
- Click **XHR** or **Fetch** filter (this shows only API calls)
- Or use the filter box and type: `workflow` or `api`

### 4. Clear Existing Requests
- Click the **Clear** button (trash icon) in Network tab
- This ensures you only see new requests

### 5. Fill Workflow Form
- In the workflow page, fill in:
  - **Email**: `test@example.com`
  - **Subject**: `Test`
  - **Body**: (optional)

### 6. Execute Workflow
- Click the **"Run workflow"** button (play icon ▶️)
- **Watch the Network tab** - a new POST request should appear immediately

### 7. Find the POST Request
Look for a request that:
- **Method**: POST (shown in the Method column)
- **URL contains**: `/api/workflows/` or `/internal/workflows/`
- **Status**: Usually 200 (success) or shows an error
- **Type**: XHR or Fetch (not Document, Script, etc.)

### 8. Click on the Request
Click on the POST request row to see details:

**A. Headers Tab:**
- Look for **Request URL** (the full endpoint)
- Look for **Request Headers** section
  - Find `Cookie:` header (copy the value)
  - Find `Authorization:` header (if present)
  - Find `kbn-xsrf:` header
  - Find `Content-Type:` header

**B. Payload Tab (or Request tab):**
- Copy the exact JSON body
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
- If successful, note the response structure

## What You're Looking For

The request should look something like:

**Request URL:**
```
POST /api/workflows/workflow-2575fa73-2e72-4368-bf33-7bb7766310a1/run
```

**Request Headers:**
```
Cookie: sid=...; other-cookies...
kbn-xsrf: true
Content-Type: application/json
```

**Request Payload:**
```json
{
  "email": "test@example.com",
  "subject": "Test",
  "body": ""
}
```

## Common Issues

1. **Seeing analytics events instead**: 
   - These are telemetry/analytics calls (like the one you showed)
   - Filter for XHR/Fetch only
   - Look for POST requests, not GET

2. **No request appears**:
   - Make sure you clicked "Run workflow" button
   - Check if workflow executed successfully in UI
   - Try again and watch Network tab closely

3. **Can't find the request**:
   - Check all filter options (All, XHR, Fetch, WS)
   - Use search box: type "workflow" or "api"
   - Make sure "Preserve log" is checked

## Share This Information

Once you find it, share:
1. **Full Request URL** (from Headers tab)
2. **Cookie header value** (from Request Headers)
3. **Request Payload** (from Payload/Request tab)
4. **Response** (if you can see it)

This will help us update the code to match exactly what Kibana uses!
