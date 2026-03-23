# Chatbot Deflection Analysis

This document outlines how to analyze chatbot deflection opportunities using the ODS ticket data.

## Overview

The "other" category represents ~20% of tickets (9,520 tickets/month). Many of these are routine informational requests that could be handled by a chatbot, demonstrating ROI for Agent Builder implementation.

## Key Metrics to Show

### 1. Subcategory Breakdown
**Query:** "Breakdown of other category tickets by subcategory"

**Tool:** `ods-other-category-breakdown`

**Expected Insights:**
- Training requests: ~2,470 tickets (25.9%)
- General inquiries: ~2,290 tickets (24.1%)
- Documentation requests: ~2,170 tickets (22.8%)
- Other/miscellaneous: ~2,590 tickets (27.2%)

### 2. Deflection Potential Analysis
**Query:** "What's the chatbot deflection potential for other category tickets?"

**Tool:** `ods-chatbot-deflection-analysis`

**Expected Insights:**
- High deflection potential: 60-80% (training, documentation, general inquiries)
- Medium deflection potential: 30-50% (some training requests)
- Total deflectable: ~4,700-6,600 tickets/month

### 3. Resolution Time Comparison
**Query:** "What's the average resolution time for other category tickets?"

**Tool:** `ods-other-resolution-time`

**Expected Insights:**
- Average human resolution: X minutes/hours
- Chatbot resolution: Instant (< 1 second)
- Time savings: X hours/month

## Demo Scenarios

### Scenario 1: Show the Problem
**Query:** "Breakdown of other category tickets by subcategory"

**Demonstrates:**
- Volume of routine requests
- Types of questions users ask
- Opportunity for automation

**Expected Response:**
- Subcategory breakdown with counts and percentages
- Identification of chatbot-suitable requests

### Scenario 2: Calculate Deflection Potential
**Query:** "How many tickets in the other category could be handled by a chatbot?"

**Demonstrates:**
- ROI calculation
- Deflection potential
- Business value

**Expected Response:**
- High deflection: ~4,700-6,600 tickets/month
- Medium deflection: ~1,000-1,500 tickets/month
- Total potential: ~50-70% of "other" category

### Scenario 3: Show Time Savings
**Query:** "What's the average resolution time for other category tickets?"

**Demonstrates:**
- Current resolution times
- Chatbot speed advantage
- Time savings calculation

**Expected Response:**
- Average resolution time by subcategory
- Comparison: Human (hours) vs Chatbot (seconds)
- Total time savings potential

### Scenario 4: Before/After Comparison
**Query:** "Show me tickets that could be deflected vs those that need human intervention"

**Demonstrates:**
- Categorization of deflection opportunities
- Clear separation of chatbot vs human tickets
- Implementation roadmap

## Sample Queries

### Basic Breakdown
```
"Breakdown of other category tickets"
"Show me subcategories in the other category"
"What types of requests are in the other category?"
```

### Deflection Analysis
```
"How many tickets could a chatbot handle?"
"What's the chatbot deflection potential?"
"Which other category tickets are chatbot-suitable?"
```

### ROI Metrics
```
"What's the average resolution time for other category tickets?"
"How much time could we save with chatbot deflection?"
"What percentage of other category tickets could be automated?"
```

### Specific Analysis
```
"Show me training requests in the other category"
"How many documentation requests are there?"
"What are the general inquiry tickets about?"
```

## Expected ES|QL Queries

### Subcategory Breakdown
```esql
FROM ods-tickets 
| WHERE category == "other" AND created_date >= NOW() - 30d
| STATS count = COUNT(), percentage = COUNT() * 100.0 / (SELECT COUNT(*) FROM ods-tickets WHERE category == "other" AND created_date >= NOW() - 30d) BY subcategory
| SORT count DESC
```

### Deflection Potential
```esql
FROM ods-tickets 
| WHERE category == "other" AND created_date >= NOW() - 30d
| STATS 
    total = COUNT(),
    high_deflection = COUNT(*[WHERE subcategory IN ("training", "general_inquiry", "documentation")]),
    deflection_percentage = COUNT(*[WHERE subcategory IN ("training", "general_inquiry", "documentation")]) * 100.0 / COUNT()
BY subcategory
| SORT total DESC
```

### Resolution Time Analysis
```esql
FROM ods-tickets 
| WHERE category == "other" AND status == "resolved" AND created_date >= NOW() - 30d
| STATS 
    avg_minutes = AVG(resolution_time_minutes),
    median_minutes = MEDIAN(resolution_time_minutes),
    count = COUNT()
BY subcategory
| SORT avg_minutes DESC
```

## Chatbot Deflection Categories

### High Deflection Potential (60-80%)
**Subcategories:**
- `general_inquiry` - General IT questions
- `documentation` - Documentation requests
- `training` - Training information requests

**Examples:**
- "How do I reset my password?"
- "What are IT service desk hours?"
- "Where can I find the user guide?"
- "How do I register for training?"

### Medium Deflection Potential (30-50%)
**Subcategories:**
- `training` (complex requests) - May need human scheduling
- `other` (specific technical) - May need escalation

### Low Deflection Potential (< 30%)
**Subcategories:**
- Complex technical issues
- Escalated problems
- Custom requests

## ROI Calculation

### Monthly Metrics (Based on ~9,520 "other" tickets/month)

**High Deflection Potential:**
- Tickets: ~4,700-6,600/month
- Deflection Rate: 60-80%
- Deflected Tickets: ~2,800-5,300/month

**Time Savings:**
- Average resolution: 2-4 hours (human)
- Chatbot resolution: < 1 second
- Time saved: ~5,600-10,600 hours/month

**Cost Savings:**
- Assuming $50/hour IT support cost
- Monthly savings: $280,000-$530,000
- Annual savings: $3.4M-$6.4M

## Demo Flow

1. **Show the Data**
   - Query: "Breakdown of other category tickets"
   - Show: ~9,520 tickets/month, balanced distribution

2. **Identify Opportunity**
   - Query: "What's the chatbot deflection potential?"
   - Show: ~50-70% could be automated

3. **Calculate ROI**
   - Query: "Average resolution time for other category"
   - Show: Hours vs seconds, cost savings

4. **Demonstrate Solution**
   - Show: Agent Builder answering these questions instantly
   - Compare: 26 seconds (current) vs instant (optimized)

5. **Show Value**
   - Deflected tickets: ~2,800-5,300/month
   - Time savings: ~5,600-10,600 hours/month
   - Cost savings: $3.4M-$6.4M annually

## Tools Available

- `ods-other-category-breakdown` - Subcategory analysis
- `ods-chatbot-deflection-analysis` - Deflection potential
- `ods-other-resolution-time` - Resolution time metrics
- `ods-tickets-esql-tool` - Custom deflection queries

## Next Steps

1. ✅ Test subcategory breakdown query
2. ✅ Test deflection analysis query
3. ✅ Test resolution time query
4. ⏭️ Create deflection dashboard
5. ⏭️ Document ROI calculations
6. ⏭️ Create demo script
