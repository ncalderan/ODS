# ES|QL Query Templates for ODS Agent

This document contains reusable ES|QL query templates that the agent can use to answer common questions about IT service tickets.

## Basic Queries

### Total Ticket Count
```esql
FROM ods-tickets
| STATS count = COUNT()
```

### Tickets in Last Week
```esql
FROM ods-tickets
| WHERE created_date >= NOW() - 7d
| STATS count = COUNT()
```

### Tickets in Date Range
```esql
FROM ods-tickets
| WHERE created_date >= "{{start_date}}" AND created_date <= "{{end_date}}"
| STATS count = COUNT()
```

## Category Analysis

### Tickets by Category
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY category
| SORT count DESC
```

### Top Subcategories
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY category, subcategory
| SORT count DESC
| LIMIT 20
```

### Category Trends Over Time
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY bucket = DATE_TRUNC(1 day, created_date), category
| SORT bucket, category
```

## Status Analysis

### Tickets by Status
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY status
| SORT count DESC
```

### Open Tickets Breakdown
```esql
FROM ods-tickets
| WHERE status == "open" AND {{time_filter}}
| STATS count = COUNT() BY priority, category
| SORT priority DESC, count DESC
```

### Resolution Rate
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS 
    total = COUNT(),
    resolved = COUNT(*[WHERE status == "resolved"]),
    resolution_rate = COUNT(*[WHERE status == "resolved"]) * 100.0 / COUNT()
```

## Priority Analysis

### Tickets by Priority
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY priority
| SORT 
    CASE priority
        WHEN "critical" THEN 4
        WHEN "high" THEN 3
        WHEN "medium" THEN 2
        WHEN "low" THEN 1
    END DESC
```

### Critical Tickets Details
```esql
FROM ods-tickets
| WHERE priority == "critical" AND {{time_filter}}
| STATS count = COUNT() BY status, category
| SORT count DESC
```

## Department Analysis

### Tickets by Department
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY department = requester.department
| SORT count DESC
| LIMIT 15
```

### Department Tickets with Breakdown
```esql
FROM ods-tickets
| WHERE requester.department == "{{department}}" AND {{time_filter}}
| STATS count = COUNT() BY category, status
| SORT count DESC
```

### Department vs Average
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS 
    dept_count = COUNT(*[WHERE requester.department == "{{department}}"]),
    total_count = COUNT(),
    dept_percentage = COUNT(*[WHERE requester.department == "{{department}}"]) * 100.0 / COUNT()
```

## Resolution Time Analysis

### Average Resolution Time by Category
```esql
FROM ods-tickets
| WHERE status == "resolved" AND {{time_filter}}
| STATS 
    avg_time = AVG(resolution_time_minutes),
    median_time = MEDIAN(resolution_time_minutes),
    count = COUNT()
BY category
| SORT avg_time DESC
```

### Resolution Time by Priority
```esql
FROM ods-tickets
| WHERE status == "resolved" AND {{time_filter}}
| STATS 
    avg_time = AVG(resolution_time_minutes),
    count = COUNT()
BY priority
| SORT 
    CASE priority
        WHEN "critical" THEN 4
        WHEN "high" THEN 3
        WHEN "medium" THEN 2
        WHEN "low" THEN 1
    END DESC
```

### Resolution Time for Specific Issue
```esql
FROM ods-tickets
| WHERE status == "resolved" AND subcategory == "{{subcategory}}" AND {{time_filter}}
| STATS 
    avg_time = AVG(resolution_time_minutes),
    median_time = MEDIAN(resolution_time_minutes),
    min_time = MIN(resolution_time_minutes),
    max_time = MAX(resolution_time_minutes),
    count = COUNT()
```

## SLA Analysis

### SLA Breaches
```esql
FROM ods-tickets
| WHERE sla_breach == true AND {{time_filter}}
| STATS count = COUNT() BY priority, category
| SORT count DESC
```

### SLA Breach Rate
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS 
    total = COUNT(),
    breaches = COUNT(*[WHERE sla_breach == true]),
    breach_rate = COUNT(*[WHERE sla_breach == true]) * 100.0 / COUNT()
```

## Time-Based Analysis

### Tickets Over Time (Daily)
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY bucket = DATE_TRUNC(1 day, created_date)
| SORT bucket
```

### Tickets Over Time (Hourly)
```esql
FROM ods-tickets
| WHERE created_date >= NOW() - 7d
| STATS count = COUNT() BY bucket = DATE_TRUNC(1 hour, created_date)
| SORT bucket
```

### Peak Hours Analysis
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY hour = DATE_EXTRACT(hour, created_date)
| SORT hour
```

## Location Analysis

### Tickets by Location
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY location = requester.location
| SORT count DESC
```

### Location vs Department
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY location = requester.location, department = requester.department
| SORT count DESC
```

## Support Team Analysis

### Tickets by Support Team
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY team = assignee.team
| SORT count DESC
```

### Team Performance (Resolution Time)
```esql
FROM ods-tickets
| WHERE status == "resolved" AND {{time_filter}}
| STATS 
    avg_time = AVG(resolution_time_minutes),
    count = COUNT()
BY team = assignee.team
| SORT avg_time
```

## Complex Queries

### Department Tickets with Resolution Stats
```esql
FROM ods-tickets
| WHERE requester.department == "{{department}}" AND {{time_filter}}
| STATS 
    total = COUNT(),
    open = COUNT(*[WHERE status == "open"]),
    resolved = COUNT(*[WHERE status == "resolved"]),
    avg_resolution = AVG(resolution_time_minutes),
    sla_breaches = COUNT(*[WHERE sla_breach == true])
BY category
| SORT total DESC
```

### Top Issues by Department
```esql
FROM ods-tickets
| WHERE {{time_filter}}
| STATS count = COUNT() BY department = requester.department, category, subcategory
| SORT count DESC
| LIMIT 30
```

### Critical Tickets Requiring Attention
```esql
FROM ods-tickets
| WHERE priority == "critical" AND status IN ("open", "in_progress") AND {{time_filter}}
| STATS count = COUNT() BY category, department = requester.department
| SORT count DESC
```

## Common Filters

### Time Filters
- `created_date >= NOW() - 7d` - Last 7 days
- `created_date >= NOW() - 30d` - Last 30 days
- `created_date >= "2026-02-01" AND created_date <= "2026-02-28"` - Specific month

### Status Filters
- `status == "open"` - Only open tickets
- `status IN ("open", "in_progress")` - Active tickets
- `status == "resolved"` - Only resolved tickets

### Priority Filters
- `priority == "critical"` - Critical priority only
- `priority IN ("high", "critical")` - High and critical

### Category Filters
- `category == "software"` - Software issues only
- `subcategory == "password_reset"` - Specific subcategory
