# Workflow Execution Troubleshooting

## If It Worked Yesterday But Not Today

### Most Common Issue: Session Cookie Expired

Kibana session cookies expire. If it worked yesterday but not today:

1. **Get a fresh session cookie:**
   - Open Kibana in a browser tab
   - Log in if needed
   - Open DevTools (F12) → Application tab → Cookies
   - Find `nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`
   - Copy the `sid` cookie value (long string starting with `Fe26.2**...`)

2. **Paste it in the presentation app:**
   - Expand "Advanced: Workflow ID"
   - Paste the `sid` cookie value into "Kibana Session Cookie" field
   - Try executing the workflow again

### Other Things to Check

1. **Restart Dev Server:**
   ```bash
   # Stop the current server (Ctrl+C)
   # Then restart:
   npm run dev
   ```

2. **Clear Browser Cache:**
   - Hard refresh: Cmd+Shift+R (Mac) or Ctrl+Shift+R (Windows)
   - Or clear cache in browser settings

3. **Check Console Logs:**
   - Open browser DevTools (F12) → Console tab
   - Look for error messages
   - Check which endpoint is being tried first
   - Should see: `[1/XX] Trying: /api/workflows/test`

4. **Verify Endpoint:**
   - The endpoint `/api/workflows/test` should be tried first
   - Check the Network tab to see if it's being called
   - Look for the POST request to `/api/workflows/test`

5. **Check Proxy Logs:**
   - Look at the terminal where `npm run dev` is running
   - Should see: `[Proxy] POST /api/workflows/test`
   - Should see: `[Proxy] Using manually provided session cookie` (if cookie is set)

## Current Configuration

- **Endpoint**: `/api/workflows/test` (confirmed working)
- **Payload Format**:
  ```json
  {
    "workflow_id": "2575fa73-2e72-4368-bf33-7bb7766310a1",
    "inputs": {
      "email": "...",
      "subject": "...",
      "body": "..."
    }
  }
  ```
- **Authentication**: Requires Kibana session cookie (`sid`)

## Quick Fix

1. Get fresh session cookie from Kibana
2. Paste it in the "Advanced" section
3. Try again

If it still doesn't work, check the browser console and terminal logs for specific error messages.
