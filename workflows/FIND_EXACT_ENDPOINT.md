# How to Find the Exact Workflow Execution Endpoint

Since cookies from Kibana domain can't be sent to localhost, we need to find the exact endpoint that Kibana uses when executing workflows.

## Step-by-Step Instructions

### 1. Open Kibana and Your Workflow
- Navigate to: **Stack Management → Workflows**
- Click on your workflow: **"Send Email - Password Reset Instructions"**
- The URL should be: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/workflows/workflow-2575fa73-2e72-4368-bf33-7bb7766310a1`

### 2. Open Browser DevTools
- Press **F12** (or right-click → Inspect)
- Go to the **Network** tab
- Make sure **"Preserve log"** is checked (so requests don't clear)

### 3. Clear Existing Requests
- Click the **Clear** button (trash icon) in the Network tab
- This ensures you only see new requests

### 4. Fill in Workflow Inputs
- In the workflow page, fill in:
  - **Email**: `test@example.com`
  - **Subject**: `Test Subject`
  - **Body**: (leave empty or add test text)

### 5. Execute the Workflow
- Click the **"Run workflow"** or **"Run"** button (play icon) in Kibana UI
- **Watch the Network tab** - new requests will appear

### 6. Find the Execution Request
- Look for a **POST** request in the Network tab
- It should have a URL containing `/api/workflows/` or `/internal/workflows/`
- The request should happen right when you click "Run"

### 7. Copy the Request Details
Click on the POST request and copy:

**A. Request URL (most important):**
```
Example: /api/workflows/workflow-2575fa73-2e72-4368-bf33-7bb7766310a1/run
```

**B. Request Headers:**
- Look for `Authorization` header (if any)
- Look for `Cookie` header (copy the cookie values)
- Look for `kbn-xsrf` header
- Look for `Content-Type` header

**C. Request Payload:**
- Click on the "Payload" or "Request" tab
- Copy the exact JSON structure
- Example:
```json
{
  "email": "test@example.com",
  "subject": "Test Subject",
  "body": ""
}
```

### 8. Share the Information
Share all three pieces:
1. **Exact endpoint URL**
2. **Request headers** (especially Authorization and Cookie)
3. **Request payload format**

## What to Look For

The request will likely look like one of these patterns:
- `/api/workflows/workflow-{id}/run`
- `/api/workflows/workflows/{id}/execute`
- `/internal/workflows/workflow-{id}/run`
- Something else entirely

## Why This Matters

Once we know the exact endpoint and format that Kibana uses, we can:
1. Update our code to match it exactly
2. Potentially use a different authentication method
3. Or find an alternative approach if API execution isn't supported

## Alternative: Check Response

Also check the **Response** tab of the request:
- If it's successful (200), note what the response looks like
- If it fails, note the error message
- This helps us understand what format is expected
