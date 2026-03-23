# How to Find Your Workflow ID in Kibana

Since the workflow API isn't returning the workflow ID automatically, you need to find it manually in Kibana. Here's how:

## Method 1: From the Workflow List (Easiest)

1. **Go to Kibana**
   - Navigate to: **Stack Management → Workflows**

2. **Find Your Workflow**
   - Look for your workflow in the list (should be named "Send Email - Password Reset Instructions" or similar)

3. **Get the Workflow ID**
   - **Option A**: Click on the workflow name to open it
   - **Option B**: Look at the workflow row - the ID might be displayed in a column
   - **Option C**: Hover over the workflow and check browser dev tools (F12) → Network tab → look for API calls

## Method 2: From the Workflow URL

1. **Open Your Workflow**
   - Go to: **Stack Management → Workflows**
   - Click on your workflow to open it

2. **Check the Browser URL**
   - Look at the URL in your browser's address bar
   - It should look something like:
     ```
     https://your-kibana-url/app/management/workflows/workflow/[WORKFLOW-ID]
     ```
   - The workflow ID is the part after `/workflow/`

3. **Copy the Workflow ID**
   - Copy the exact ID from the URL (it might be a UUID like `a1b2c3d4-e5f6-7890-abcd-ef1234567890`)

## Method 3: From Browser Dev Tools

1. **Open Browser Dev Tools**
   - Press `F12` or right-click → Inspect
   - Go to the **Network** tab

2. **Open Your Workflow**
   - Navigate to: **Stack Management → Workflows**
   - Click on your workflow

3. **Find the API Call**
   - In the Network tab, look for API calls to `/api/workflows/` or `/api/saved_objects/workflow/`
   - Click on one of these requests
   - Check the **Response** tab - the workflow ID should be in the response JSON

## Method 4: Using Kibana Console (Advanced)

1. **Open Kibana Console**
   - Go to: **Dev Tools → Console**

2. **Run This Query**
   ```json
   GET /api/saved_objects/_find?type=workflow&per_page=100
   ```

3. **Find Your Workflow**
   - Look through the results for your workflow
   - The `id` field is your workflow ID

## Once You Have the Workflow ID

1. **Copy the exact workflow ID** (it might be different from "send-email-workflow")

2. **In the Presentation App:**
   - Expand the "Advanced: Workflow ID" section
   - Paste the workflow ID into the input field
   - Try sending an email again

## Common Workflow ID Formats

Workflow IDs can be:
- Simple names: `send-email-workflow`
- UUIDs: `a1b2c3d4-e5f6-7890-abcd-ef1234567890`
- Kebab-case: `send-email-password-reset-instructions`
- With prefixes: `workflow:send-email-workflow`

**Important**: Use the exact ID as it appears in Kibana - even small differences (like capitalization or hyphens) matter!

## Still Can't Find It?

If you're still having trouble:
1. Make sure the workflow is actually imported and saved in Kibana
2. Check that you have permissions to view workflows
3. Try executing the workflow manually in Kibana UI first to confirm it works
4. Check the browser console (F12) for any error messages
