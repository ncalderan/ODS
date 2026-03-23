# Agent Builder Setup Guide

This guide walks you through setting up the ODS Analytics Assistant in Kibana's Agent Builder.

## Prerequisites

- Kibana access to your Elastic Cloud cluster
- `ods-tickets` index with data (see [TICKETING_SETUP.md](../docs/TICKETING_SETUP.md))
- Data view created for `ods-tickets` (time field: `created_date`)

## Step-by-Step Setup

### Step 1: Create Knowledge Base

1. **Navigate to Agent Builder**
   - Go to: **Machine Learning → Agent Builder**
   - Click **Create Agent** or **Knowledge Bases**

2. **Create Knowledge Base**
   - Click **Create Knowledge Base**
   - Name: `ODS Tickets Knowledge Base`
   - Description: `Knowledge base for IT service tickets`

3. **Add Index**
   - Click **Add Index**
   - Select: `ods-tickets` index
   - Or use data view: `ODS Tickets` (if created)
   - Click **Add**

4. **Configure Retrieval**
   - Retrieval Type: **Hybrid** (keyword + semantic)
   - Top N: `10`
   - Similarity Threshold: `0.7`
   - Click **Save**

### Step 2: Create Agent

1. **Create New Agent**
   - In Agent Builder, click **Create Agent**
   - Name: `ODS Analytics Assistant`
   - Description: `AI assistant for querying and analyzing IT service tickets`

2. **Configure Model**
   - Connector: Select your Bedrock connector (or create one)
   - Model: `anthropic.claude-3-5-sonnet-20241022-v2:0` (or available Claude model)
   - Temperature: `0.2` (for consistent responses)
   - Max Tokens: `2000`

3. **Add System Prompt**
   - Copy the system prompt from `agent-builder/system-prompt.md`
   - Paste into the System Prompt field
   - Or use the simplified version from `agent-config.json`

4. **Attach Knowledge Base**
   - Click **Add Knowledge Base**
   - Select: `ODS Tickets Knowledge Base`
   - Click **Add**

### Step 3: Configure Tools/Actions

The agent needs ES|QL query capabilities. Configure these tools:

#### ES|QL Tool

1. **Add ES|QL Tool**
   - Click **Add Tool** → **ES|QL**
   - Name: `query_tickets_esql`
   - Description: `Execute ES|QL queries against the ods-tickets index for complex queries, aggregations, and time-based analysis`
   - Index: `ods-tickets`
   - Click **Save**

#### Predefined Actions (Optional)

You can add predefined ES|QL query actions for common queries:

1. **Get Ticket Count**
   - Name: `get_ticket_count`
   - Type: ES|QL
   - Query Template:
     ```esql
     FROM ods-tickets 
     | WHERE {{filter}} 
     | STATS count = COUNT()
     ```

2. **Get Tickets by Category**
   - Name: `get_tickets_by_category`
   - Type: ES|QL
   - Query Template:
     ```esql
     FROM ods-tickets 
     | WHERE {{filter}} 
     | STATS count = COUNT() BY category 
     | SORT count DESC
     ```

3. **Get Tickets Over Time**
   - Name: `get_tickets_over_time`
   - Type: ES|QL
   - Query Template:
     ```esql
     FROM ods-tickets 
     | WHERE {{filter}} 
     | STATS count = COUNT() BY bucket = DATE_TRUNC(1 day, created_date) 
     | SORT bucket
     ```

4. **Get Resolution Time Stats**
   - Name: `get_resolution_time_stats`
   - Type: ES|QL
   - Query Template:
     ```esql
     FROM ods-tickets 
     | WHERE status == "resolved" AND {{filter}} 
     | STATS 
         avg_time = AVG(resolution_time_minutes),
         median_time = MEDIAN(resolution_time_minutes),
         min_time = MIN(resolution_time_minutes),
         max_time = MAX(resolution_time_minutes)
     ```

See `agent-builder/tools/esql-queries.md` for more query templates.

### Step 4: Test the Agent

1. **Save Agent**
   - Click **Save** to create the agent

2. **Test Queries**
   Try these sample queries:
   
   - "What tickets were submitted in the last week?"
   - "What are the most common IT issues?"
   - "Show me tickets from the DMV department"
   - "What's the average resolution time for password reset requests?"
   - "How many critical tickets are still open?"
   - "Which departments submit the most tickets?"

3. **Verify Responses**
   - Check that the agent uses ES|QL queries when appropriate
   - Verify counts and statistics are accurate
   - Ensure the agent cites sources (index names, query results)

## Configuration Files

The following files are provided for reference:

- **`agent-config.json`**: Complete agent configuration (JSON format)
- **`system-prompt.md`**: Detailed system prompt with guidelines
- **`tools/esql-queries.md`**: ES|QL query templates and examples

## Using the Agent

### Natural Language Queries

The agent understands natural language queries about tickets:

**Count Questions:**
- "How many tickets were created last week?"
- "What's the total number of open tickets?"

**Category Questions:**
- "What are the most common IT issues?"
- "Which category has the most tickets?"

**Department Questions:**
- "Show me tickets from the Department of Motor Vehicles"
- "Which department submits the most tickets?"

**Time-Based Questions:**
- "What tickets were submitted in the last 7 days?"
- "Show me ticket trends over the last month"

**Analysis Questions:**
- "What's the average resolution time for software issues?"
- "How many SLA breaches occurred this month?"
- "Which support team handles the most tickets?"

### Expected Behavior

The agent should:
1. ✅ Understand the question
2. ✅ Choose appropriate tool (ES|QL or knowledge base search)
3. ✅ Execute query and get results
4. ✅ Provide accurate answer with numbers
5. ✅ Cite sources (index, query used)
6. ✅ Offer insights or related information

## Troubleshooting

### Agent Not Finding Data

**Issue**: Agent returns "no data found" or incorrect counts

**Solutions**:
1. Verify knowledge base has `ods-tickets` index attached
2. Check data view time range includes your data
3. Verify index has documents: `GET ods-tickets/_count`
4. Check knowledge base retrieval settings (Top N, threshold)

### ES|QL Queries Failing

**Issue**: Agent tries ES|QL but gets errors

**Solutions**:
1. Verify ES|QL tool is configured with correct index name
2. Check field names match (use `requester.department` not `department`)
3. Test queries manually in Kibana Dev Tools first
4. Check time field format (`created_date`)

### Agent Not Using Tools

**Issue**: Agent answers without using ES|QL queries

**Solutions**:
1. Verify tools are properly configured and enabled
2. Check system prompt emphasizes using tools
3. Try more specific questions that require aggregation
4. Review agent logs to see tool selection reasoning

### Incorrect Answers

**Issue**: Agent provides wrong numbers or statistics

**Solutions**:
1. Verify data in index matches expectations
2. Check ES|QL queries are correct (test manually)
3. Review system prompt for accuracy requirements
4. Check knowledge base retrieval is working

## Advanced Configuration

### Custom Tools

You can add custom tools for specific use cases:

1. **Dashboard Generation Tool**: Create Kibana dashboards from query results
2. **Alert Tool**: Set up alerts based on ticket metrics
3. **Export Tool**: Export query results to CSV/JSON

### Fine-Tuning

- **Temperature**: Lower (0.1-0.3) for consistent, factual responses
- **Max Tokens**: Increase for longer, detailed responses
- **Retrieval Settings**: Adjust Top N and similarity threshold based on results

## Next Steps

Once the agent is working:

1. ✅ Test with various query types
2. ✅ Document common queries and responses
3. ✅ Share with team for feedback
4. ⏭️ Add Employee/HR dataset when ready
5. ⏭️ Create cross-source analytics queries

## API Configuration (Alternative)

If you prefer API-based setup, you can use the Kibana API to create the agent programmatically. The `agent-config.json` file provides the structure needed.

```bash
# Example API call (adjust endpoint and auth)
curl -X POST "https://your-kibana:5601/api/agents" \
  -H "kbn-xsrf: true" \
  -H "Content-Type: application/json" \
  -d @agent-builder/agent-config.json
```

## References

- [Agent Builder Documentation](https://www.elastic.co/guide/en/machine-learning/current/ml-agent-builder.html)
- [ES|QL Query Language](https://www.elastic.co/guide/en/elasticsearch/reference/current/esql.html)
- [Knowledge Base Setup](https://www.elastic.co/guide/en/machine-learning/current/ml-knowledge-base.html)
