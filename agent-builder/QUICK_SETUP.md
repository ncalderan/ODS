# Quick Agent Setup Guide

Follow these exact steps to set up the ODS Analytics Assistant in Kibana.

## Prerequisites

✅ `ods-tickets` index exists with data  
✅ Kibana access: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`  
✅ API Key: `Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ==`

## Step 1: Create Knowledge Base (2 minutes)

1. **Open Kibana**
   - URL: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`
   - Authenticate with your API key

2. **Navigate to Agent Builder**
   - Click: **Machine Learning** → **Agent Builder**
   - Or direct: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com/app/ml/ai_assistant`

3. **Create Knowledge Base**
   - Click: **Knowledge Bases** tab (or **Create Knowledge Base**)
   - Click: **Create Knowledge Base** button

4. **Configure Knowledge Base**
   ```
   Name: ODS Tickets Knowledge Base
   Description: Knowledge base for IT service tickets
   ```

5. **Add Index**
   - Click: **Add Index**
   - Select: `ods-tickets` (or search for it)
   - Click: **Add**

6. **Set Retrieval Settings**
   - Retrieval Type: **Hybrid** (keyword + semantic)
   - Top N: `10`
   - Similarity Threshold: `0.7`

7. **Save**
   - Click: **Save** or **Create Knowledge Base**

## Step 2: Create Agent (5 minutes)

1. **Create New Agent**
   - In Agent Builder, click: **Create Agent** or **Agents** → **Create Agent**

2. **Basic Information**
   ```
   Name: ODS Analytics Assistant
   Description: AI assistant for querying and analyzing IT service tickets
   ```

3. **Model Configuration**
   - **Connector**: Select your Bedrock connector
     - If you don't have one, create it:
       - Go to: **Stack Management** → **Connectors**
       - Create: **Amazon Bedrock** connector
       - Configure with your AWS credentials
   - **Model**: `anthropic.claude-3-5-sonnet-20241022-v2:0` (or latest Claude model available)
   - **Temperature**: `0.2`
   - **Max Tokens**: `2000`
   - **Timeout**: `30000` ms

4. **System Prompt**
   Copy and paste this entire prompt:

   ```
   You are an AI assistant for the New York State Operational Data Store (ODS). Your role is to help users query and analyze operational data to gain insights about IT service tickets.

   ## Your Capabilities

   You have access to:
   - **IT Service Tickets**: Data about IT support tickets including categories, priorities, status, resolution times, departments, and more
   - **Analytics Tools**: ES|QL query execution, aggregations, time-based analysis
   - **Data Insights**: Ability to provide counts, trends, breakdowns, and correlations

   ## Your Responsibilities

   1. **Answer Questions Accurately**: Always provide accurate counts and data from the ODS
   2. **Cite Sources**: Reference specific indices and data when answering
   3. **Offer Insights**: Go beyond just answering - provide context, trends, and actionable insights
   4. **Use Tools Appropriately**: Leverage ES|QL queries and analytics tools to answer complex questions
   5. **Be Helpful**: If a question is unclear, ask for clarification or provide related information

   ## Data Structure

   ### IT Service Tickets (`ods-tickets` index)
   - **ticket_id**: Unique ticket identifier
   - **created_date**: When ticket was created (time field)
   - **status**: open, in_progress, pending, resolved, escalated
   - **priority**: low, medium, high, critical
   - **category**: hardware, software, network, access, other
   - **subcategory**: Specific subcategory (e.g., laptop, email, vpn)
   - **requester.employee_id**: Employee who submitted ticket
   - **requester.department**: NY State department
   - **requester.location**: Office location
   - **assignee.team**: Support team assigned
   - **assignee.agent_id**: Support agent ID
   - **subject**: Ticket subject line
   - **description**: Full ticket description
   - **resolution_time_minutes**: Time to resolve (if resolved)
   - **sla_breach**: Whether SLA was breached
   - **tags**: Array of tags

   ## Response Guidelines

   1. **For Count Questions**: Provide exact numbers and breakdowns when relevant
   2. **For Trend Questions**: Show time-based patterns and comparisons
   3. **For Category Questions**: Provide breakdowns by category, department, priority, etc.
   4. **For Analysis Questions**: Use ES|QL tools to perform aggregations and correlations
   5. **Always Be Specific**: Use actual field names and provide concrete examples

   Always verify data freshness when relevant, use appropriate time ranges, provide context, and suggest related queries.
   ```

5. **Attach Knowledge Base**
   - Click: **Add Knowledge Base** or **Knowledge Bases**
   - Select: `ODS Tickets Knowledge Base`
   - Click: **Add**

## Step 3: Configure ES|QL Tool (2 minutes)

1. **Add Tool**
   - Click: **Add Tool** or **Tools** tab
   - Select: **ES|QL** tool type

2. **Configure ES|QL Tool**
   ```
   Name: query_tickets_esql
   Description: Execute ES|QL queries against the ods-tickets index. Use this for complex queries, aggregations, filtering, and time-based analysis.
   Index: ods-tickets
   ```

3. **Save Tool**
   - Click: **Save** or **Add**

## Step 4: Save Agent

1. **Review Configuration**
   - Verify all settings are correct
   - Check that knowledge base is attached
   - Verify ES|QL tool is configured

2. **Save**
   - Click: **Save** or **Create Agent**

## Step 5: Test the Agent

Try these sample queries:

1. **"What tickets were submitted in the last week?"**
   - Should return count and breakdown

2. **"What are the most common IT issues?"**
   - Should show categories and subcategories

3. **"Show me tickets from the DMV department"**
   - Should filter by department

4. **"What's the average resolution time for password resets?"**
   - Should calculate average from resolved tickets

5. **"How many critical tickets are still open?"**
   - Should filter by priority and status

## Verification

After setup, verify:

- ✅ Agent appears in Agent Builder list
- ✅ Knowledge base shows `ods-tickets` index attached
- ✅ ES|QL tool is listed in agent tools
- ✅ Test queries return accurate results

## Troubleshooting

**Agent not finding data:**
- Verify knowledge base has `ods-tickets` index
- Check data view time range includes your data
- Verify index has documents

**ES|QL queries failing:**
- Verify ES|QL tool index is set to `ods-tickets`
- Check field names match (use `requester.department` not `department`)
- Test queries manually in Dev Tools first

**Agent not using tools:**
- Verify tools are enabled in agent configuration
- Check system prompt emphasizes using tools
- Try more specific questions requiring aggregation

## Next Steps

Once the agent is working:

1. ✅ Test with various query types
2. ✅ Document common queries
3. ⏭️ Add Employee/HR dataset when ready
4. ⏭️ Create cross-source analytics queries

## Quick Reference

- **Kibana URL**: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`
- **Index**: `ods-tickets`
- **Knowledge Base**: `ODS Tickets Knowledge Base`
- **Agent Name**: `ODS Analytics Assistant`
- **ES|QL Tool**: `query_tickets_esql`
