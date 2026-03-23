# Quick Import Guide - Elastic Workflow

## Step 1: Import the Workflow

1. **Open Kibana**
   - Go to: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`
   - Log in with your credentials

2. **Navigate to Workflows**
   - Click: **Stack Management** (gear icon in left sidebar)
   - Click: **Workflows** (under "Management" section)
   - Or go directly to: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/management/workflows`

3. **Create/Import Workflow**
   - Click the **"Create workflow"** button (top right)
   - In the workflow editor, click the **"YAML"** tab (if available)
   - Or select **"Import"** option

4. **Paste the YAML**
   - Open the file: `workflows/send-email-workflow.yaml`
   - Copy the **entire contents**
   - Paste into the workflow editor

5. **Save the Workflow**
   - Click **"Save"** or **"Create workflow"**
   - Kibana will validate and save the workflow

## Step 2: Note the Workflow ID

After saving, Kibana will show you the workflow. The workflow ID is usually:
- Shown in the URL: `/app/management/workflows/workflow/{WORKFLOW-ID}`
- Or displayed in the workflow details page
- It might be: `send-email-password-reset-instructions` or similar

**Copy this ID!**

## Step 3: Update the Presentation App

You have two options:

### Option A: Use the Advanced Section (Easiest)
1. Run the presentation app: `npm run dev`
2. Navigate to the Workflows slide
3. Expand the **"Advanced: Workflow ID"** section
4. Enter your workflow ID
5. Try sending an email

### Option B: Update the Code
1. Open: `presentation-app/ods-demo/src/scenes/WorkflowsScene.jsx`
2. Find line ~118: `const [workflowId, setWorkflowId] = useState('send-email-workflow')`
3. Change to your actual workflow ID: `useState('your-actual-workflow-id')`
4. Save and refresh

## Step 4: Test

1. In Kibana, test the workflow first:
   - Click on your workflow
   - Click **"Run workflow"** or **"Execute"**
   - Enter test inputs:
     - Email: `your-email@example.com`
     - Subject: `Test Email`
   - Click **"Run"**
   - Check if email is received

2. Then test from the presentation app:
   - Navigate to Workflows slide
   - Enter email address
   - Click "Send Email via Workflow"

## Troubleshooting

### Workflow not showing in list?
- Refresh the page
- Check you're in the right Kibana space (if using spaces)
- Verify Elastic Workflows is enabled

### Can't find "Workflows" in Stack Management?
- Elastic Workflows might need to be enabled
- Check Feature Flags in Stack Management
- Make sure you're on Kibana 8.15+ (Workflows is a newer feature)

### Import errors?
- Check YAML syntax is valid
- Make sure all required fields are present
- The workflow should validate before saving

### API still returns 404?
- Double-check the workflow ID matches exactly
- Try the workflow ID from the URL
- Make sure the workflow is saved and active
