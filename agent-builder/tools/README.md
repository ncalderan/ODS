# ODS Agent Tools

This directory contains documentation for all tools available to the ODS Analytics Assistant agent.

## Available Tools

### Platform Core Tools
- **platform.core.search** - Semantic and keyword search across indices
- **platform.core.list_indices** - List available indices (can filter by pattern like `ods-*`)

### Custom ES|QL Tools

#### 1. ods-tickets-esql-tool
**General ES|QL query tool for tickets**
- Description: Execute ES|QL queries against the ods-tickets index
- Use for: Complex custom queries, aggregations, filtering
- Parameters: startTime, endTime, limit

#### 2. ods-ticket-count
**Quick ticket counts and statistics**
- Description: Get total count of tickets with status breakdown
- Use for: "How many tickets...?" questions
- Returns: total, open_count, resolved_count
- Parameters: startTime, endTime

#### 3. ods-tickets-by-category
**Ticket breakdown by category**
- Description: Shows which types of issues are most common
- Use for: "What are the most common IT issues?"
- Returns: count by category
- Parameters: startTime, endTime, limit

#### 4. ods-tickets-by-department
**Ticket breakdown by department**
- Description: Shows which NY State departments submit the most tickets
- Use for: "Which departments...?" questions
- Returns: count by department
- Parameters: startTime, endTime, limit

#### 5. ods-resolution-time-analysis
**Resolution time statistics**
- Description: Analyze resolution times for resolved tickets
- Use for: "What's the average resolution time...?"
- Returns: avg_time, median_time, min_time, max_time by category
- Parameters: startTime, endTime

#### 6. ods-tickets-over-time
**Ticket trends over time**
- Description: Daily/hourly ticket counts for trend analysis
- Use for: "Show me ticket trends..." or "How many tickets over time?"
- Returns: count by time bucket
- Parameters: startTime, endTime, interval (1 day, 1 hour, 1 week)

#### 7. ods-priority-analysis
**Priority level analysis**
- Description: Distribution and status breakdown by priority
- Use for: "How many critical tickets...?" or priority analysis
- Returns: count by priority and status
- Parameters: startTime, endTime

#### 8. ods-sla-breach-analysis
**SLA breach analysis**
- Description: Analyze tickets that breached SLA
- Use for: "How many SLA breaches...?" or compliance questions
- Returns: count by priority and category
- Parameters: startTime, endTime

## Index Discovery

The agent can discover ODS indices using:
- **platform.core.list_indices** - Lists all indices, can filter by pattern
- The agent knows to look for indices matching `ods-*` pattern

## Usage Examples

### "What tickets were submitted in the last week?"
- Tool: `ods-ticket-count`
- Parameters: startTime="now-7d", endTime="now"

### "What are the most common IT issues?"
- Tool: `ods-tickets-by-category`
- Parameters: startTime="now-30d", endTime="now", limit=10

### "Show me tickets from the DMV department"
- Tool: `ods-tickets-by-department` or custom ES|QL query
- Filter: requester.department == "Department of Motor Vehicles"

### "What's the average resolution time for password resets?"
- Tool: `ods-resolution-time-analysis` + filter by subcategory
- Or: Custom ES|QL query filtering by subcategory="password_reset"

### "How many critical tickets are still open?"
- Tool: `ods-priority-analysis`
- Filter: priority="critical" AND status="open"

## Tool Selection Strategy

The agent should:
1. Use specific tools for common queries (faster, more reliable)
2. Use general ES|QL tool for custom/complex queries
3. Use platform.core.search for semantic search over ticket descriptions
4. Use platform.core.list_indices to discover available data sources
