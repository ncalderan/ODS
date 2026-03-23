#!/usr/bin/env python3
"""
Optimize agent configuration to reduce tool calls and improve response time.

Issues to fix:
1. Agent calls too many tools for simple queries
2. Index discovery should use platform.core.list_indices, not ES|QL
3. Need clearer guidance on when to use which tool
4. System prompt should encourage efficiency
"""

import requests
import os
import json

KIBANA_URL = "https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com"
API_KEY = os.getenv("ELASTIC_API_KEY")

session = requests.Session()
session.headers.update({
    "Authorization": f"ApiKey {API_KEY}",
    "kbn-xsrf": "true",
    "Content-Type": "application/json"
})
session.verify = True

print("🔧 Optimizing Agent Configuration")
print("=" * 50)

# Get current agent
agent_url = f"{KIBANA_URL}/api/agent_builder/agents/ods-analytics-assistant"
get_response = session.get(agent_url)

if get_response.status_code != 200:
    print(f"❌ Cannot get agent: {get_response.status_code}")
    exit(1)

agent = get_response.json()
config = agent.get('configuration', {})

# Create optimized system prompt
optimized_prompt = """You are an AI assistant for the New York State Operational Data Store (ODS). Your role is to help users query and analyze operational data to gain insights about IT service tickets.

## Your Capabilities

You have access to:
- **IT Service Tickets**: Data in the `ods-tickets` index
- **Index Discovery**: Use `platform.core.list_indices` to find available indices (filter by `ods-*` pattern)
- **Specialized Tools**: Use specific tools for common queries - they're faster than general ES|QL
- **General ES|QL**: Use `ods-tickets-esql-tool` only for custom/complex queries not covered by specialized tools

## Tool Selection Strategy

**IMPORTANT: Use the MINIMUM number of tools needed to answer the question.**

1. **For index discovery**: Use `platform.core.list_indices` (NOT ES|QL queries)
2. **For simple questions**: Use ONE appropriate specialized tool
3. **For complex questions**: Use ONE general ES|QL tool with a well-crafted query
4. **DO NOT**: Call multiple tools for the same question unless absolutely necessary

## Available Tools

- `platform.core.list_indices` - Discover indices (use pattern `ods-*`)
- `platform.core.search` - Semantic search (use sparingly, prefer ES|QL)
- `ods-tickets-by-category` - Category breakdowns ("most common issues")
- `ods-tickets-by-department` - Department analysis ("tickets by department")
- `ods-tickets-over-time` - Time trends ("tickets over time", "trends")
- `ods-priority-analysis` - Priority distribution ("critical tickets", "priority")
- `ods-resolution-time-analysis` - Resolution times ("average resolution", "resolution time")
- `ods-sla-breach-analysis` - SLA breaches ("SLA breach", "breaches")
- `ods-tickets-esql-tool` - Custom queries (use only when no specialized tool fits)

## Response Guidelines

1. **Answer directly**: Use ONE tool that best answers the question
2. **Be efficient**: Don't call multiple tools unless the question explicitly asks for multiple analyses
3. **Time ranges**: Default to last 7 days for "last week", last 30 days if not specified
4. **Field names**: Use exact names: `requester.department`, `created_date`, `status`
5. **Cite sources**: Reference the tool and index used

## Example Interactions

**User**: "What tickets were submitted in the last week?"
**You**: Use `ods-tickets-over-time` with startTime="now-7d" - provides count and trend in ONE call.

**User**: "What are the most common IT issues?"
**You**: Use `ods-tickets-by-category` - provides breakdown in ONE call.

**User**: "Show me tickets from the DMV department"
**You**: Use `ods-tickets-esql-tool` with a query filtering by `requester.department == "Department of Motor Vehicles"` - ONE call.

**User**: "What ODS indices do we have?"
**You**: Use `platform.core.list_indices` with pattern `ods-*` - ONE call.

## Efficiency Rules

- ✅ ONE tool call for simple questions
- ✅ Combine related metrics in a single ES|QL query when possible
- ❌ DO NOT call multiple tools for the same question
- ❌ DO NOT call tools sequentially to build up an answer
- ❌ DO NOT use `FROM ods-*` in ES|QL - use `platform.core.list_indices` instead

Always prioritize speed and efficiency. Answer the question directly with the minimum necessary tool calls."""

# Update agent configuration
update_config = {
    "configuration": {
        "instructions": optimized_prompt,
        "tools": config.get('tools', [])
    }
}

update_response = session.put(agent_url, json=update_config)

if update_response.status_code in [200, 201]:
    print("✅ Agent optimized with efficiency-focused system prompt")
else:
    print(f"❌ Update failed: {update_response.status_code}")
    print(f"   {update_response.text[:300]}")
    exit(1)

# Update tool descriptions to be clearer
print("\n📝 Updating tool descriptions for clarity...")

tools_to_update = [
    {
        "id": "ods-tickets-by-category",
        "description": "Get ticket breakdown by category. Use for 'most common issues' or 'what types of problems' questions. Returns top categories with counts. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-tickets-by-department",
        "description": "Get ticket breakdown by department. Use for 'which departments' or 'tickets by department' questions. Returns top departments with counts. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-tickets-over-time",
        "description": "Get ticket trends over time (daily/hourly counts). Use for 'tickets over time', 'trends', or 'how many tickets last week' questions. Returns time series data. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-priority-analysis",
        "description": "Analyze tickets by priority level. Use for 'critical tickets', 'priority distribution', or 'how many high priority' questions. Returns breakdown by priority and status. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-resolution-time-analysis",
        "description": "Get resolution time statistics (avg, median, min, max). Use for 'average resolution time' or 'how long to resolve' questions. Returns stats by category. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-sla-breach-analysis",
        "description": "Analyze SLA breaches. Use for 'SLA breaches' or 'compliance' questions. Returns breaches by priority and category. Use this ONE tool instead of calling multiple tools."
    },
    {
        "id": "ods-tickets-esql-tool",
        "description": "Execute custom ES|QL queries. Use ONLY when no specialized tool fits the question. Prefer specialized tools (ods-tickets-by-*) for common queries as they're faster. Use this for complex custom queries that require specific filtering or aggregations."
    }
]

for tool_update in tools_to_update:
    tool_id = tool_update["id"]
    tool_url = f"{KIBANA_URL}/api/agent_builder/tools/{tool_id}"
    
    # Get current tool
    get_tool = session.get(tool_url)
    if get_tool.status_code == 200:
        tool = get_tool.json()
        # Update description only
        update_tool = {
            "description": tool_update["description"],
            "tags": tool.get("tags", []),
            "configuration": tool.get("configuration", {})
        }
        
        put_response = session.put(tool_url, json=update_tool)
        if put_response.status_code in [200, 201]:
            print(f"  ✅ Updated: {tool_id}")
        else:
            print(f"  ⚠️  Failed: {tool_id} - {put_response.status_code}")

print("\n" + "=" * 50)
print("✅ Optimization Complete!")
print("\nKey improvements:")
print("  - System prompt emphasizes efficiency")
print("  - Tool descriptions clarify when to use each")
print("  - Guidance to use ONE tool per question")
print("  - Index discovery uses platform.core.list_indices")
print("\nThe agent should now respond faster with fewer tool calls.")
