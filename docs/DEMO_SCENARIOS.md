# ODS Demo Scenarios & Questions

This document outlines the planned demo scenarios and questions for the ODS demo.

## ✅ Completed Scenarios

### Scenario 1: Daily Breakdown (Last Week)
**Query:** "What tickets were submitted in the last week with daily breakdown?"
**Status:** ✅ Working (26 seconds, 1 tool call)
**Tool Used:** `ods-tickets-over-time`
**Demonstrates:**
- Time-based filtering
- Daily aggregation
- Trend visualization

---

## 📋 Planned Demo Scenarios

### Scenario 2: Most Common Issues
**Query:** "What are the most common IT issues?"
**Expected Tool:** `ods-tickets-by-category`
**Expected Response:**
- Top categories with counts
- Breakdown: hardware, software, network, access, other
- Percentages and trends

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE created_date >= NOW() - 30d AND created_date <= NOW()
| STATS count = COUNT() BY category
| SORT count DESC
| LIMIT 10
```

---

### Scenario 3: Department Analysis
**Query:** "Which departments submit the most tickets?"
**Expected Tool:** `ods-tickets-by-department`
**Expected Response:**
- Top departments by ticket volume
- Counts and percentages
- Comparison across departments

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE created_date >= NOW() - 30d AND created_date <= NOW()
| STATS count = COUNT() BY department = requester.department
| SORT count DESC
| LIMIT 15
```

---

### Scenario 4: Specific Department Tickets
**Query:** "Show me tickets from the DMV department"
**Expected Tool:** `ods-tickets-esql-tool` (custom query)
**Expected Response:**
- Count of DMV tickets
- Breakdown by category and status
- Average resolution time

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE requester.department == "Department of Motor Vehicles"
| STATS count = COUNT() BY category, status
| SORT count DESC
```

---

### Scenario 5: Priority Analysis
**Query:** "How many critical tickets are still open?"
**Expected Tool:** `ods-priority-analysis` or custom ES|QL
**Expected Response:**
- Count of critical open tickets
- Breakdown by category
- Comparison to other priorities

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE priority == "critical" AND status == "open"
| STATS count = COUNT() BY category
| SORT count DESC
```

---

### Scenario 6: Resolution Time Analysis
**Query:** "What's the average resolution time for password resets?"
**Expected Tool:** `ods-tickets-esql-tool` (custom query)
**Expected Response:**
- Average resolution time
- Median, min, max
- Comparison to other categories

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE status == "resolved" AND subcategory == "password_reset"
| STATS 
    avg_time = AVG(resolution_time_minutes),
    median_time = MEDIAN(resolution_time_minutes),
    count = COUNT()
```

---

### Scenario 7: SLA Breach Analysis
**Query:** "How many SLA breaches occurred this month?"
**Expected Tool:** `ods-sla-breach-analysis`
**Expected Response:**
- Count of SLA breaches
- Breakdown by priority and category
- Trend analysis

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE sla_breach == true AND created_date >= NOW() - 30d
| STATS count = COUNT() BY priority, category
| SORT count DESC
```

---

### Scenario 8: Time-Based Trends
**Query:** "Show me ticket trends over the last month"
**Expected Tool:** `ods-tickets-over-time` (with custom query for 30 days)
**Expected Response:**
- Daily ticket counts
- Trend visualization
- Peak days identification

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE created_date >= NOW() - 30d AND created_date <= NOW()
| STATS count = COUNT() BY bucket = DATE_TRUNC(1 day, created_date)
| SORT bucket
```

---

### Scenario 9: Category-Specific Analysis
**Query:** "What are the most common software issues?"
**Expected Tool:** `ods-tickets-esql-tool` (custom query)
**Expected Response:**
- Top software subcategories
- Counts and trends
- Common problems

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE category == "software" AND created_date >= NOW() - 30d
| STATS count = COUNT() BY subcategory
| SORT count DESC
| LIMIT 10
```

---

### Scenario 10: Location Analysis
**Query:** "Which locations have the most tickets?"
**Expected Tool:** `ods-tickets-esql-tool` (custom query)
**Expected Response:**
- Ticket counts by location
- Top locations
- Geographic distribution

**ES|QL Query:**
```esql
FROM ods-tickets 
| WHERE created_date >= NOW() - 30d
| STATS count = COUNT() BY location = requester.location
| SORT count DESC
| LIMIT 10
```

---

## 🔮 Future Scenarios (After Employee/HR Dataset)

### Scenario 11: Cross-Source Correlation
**Query:** "Show me tickets from employees in the DMV department"
**Expected Response:**
- Correlate tickets with employee records
- Department-level insights
- Employee-to-ticket ratios

### Scenario 12: Employee Analytics
**Query:** "How many employees work in the DMV?"
**Expected Response:**
- Employee count by department
- Location distribution
- Role breakdown

### Scenario 13: Department Performance
**Query:** "Which departments have the highest ticket-to-employee ratio?"
**Expected Response:**
- Cross-source analysis
- Department efficiency metrics
- Comparative insights

---

## 📊 Query Categories

### Time-Based Queries
- ✅ "Last week" / "Last 7 days"
- ⏭️ "Last month" / "Last 30 days"
- ⏭️ "Today" / "Yesterday"
- ⏭️ "This week" / "This month"

### Category Queries
- ⏭️ "Most common issues"
- ⏭️ "Software problems"
- ⏭️ "Hardware issues"
- ⏭️ "Network problems"

### Department Queries
- ⏭️ "Tickets by department"
- ⏭️ "DMV tickets"
- ⏭️ "Which department..."
- ⏭️ "Department comparison"

### Status/Priority Queries
- ⏭️ "Open tickets"
- ⏭️ "Critical tickets"
- ⏭️ "Resolved tickets"
- ⏭️ "SLA breaches"

### Analysis Queries
- ⏭️ "Average resolution time"
- ⏭️ "Resolution time by category"
- ⏭️ "Ticket trends"
- ⏭️ "Peak hours"

---

## 🎯 Testing Checklist

- [x] Daily breakdown (last week)
- [ ] Most common issues
- [ ] Department analysis
- [ ] Specific department (DMV)
- [ ] Priority analysis
- [ ] Resolution time analysis
- [ ] SLA breach analysis
- [ ] Time trends (30 days)
- [ ] Category-specific queries
- [ ] Location analysis
- [ ] Cross-source queries (after HR dataset)

---

## 💡 Tips for Testing

1. **Start Simple**: Test basic queries first
2. **Verify Results**: Compare agent answers to Discover queries
3. **Check Performance**: Note response times
4. **Test Edge Cases**: Unusual queries, misspellings
5. **Validate Accuracy**: Ensure counts match actual data

---

## 📝 Notes

- All queries should use ONE tool call
- Pre-built tools are optimized for common queries
- Use `ods-tickets-esql-tool` for custom queries
- Always use relative dates: `NOW() - 7d`, `NOW() - 30d`
