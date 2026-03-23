# New York State ODS Demo - Proposal & Ideas

**Date:** February 26, 2026  
**Project:** Operational Data Store (ODS) Demo for State of New York  
**Platform:** Elasticsearch with Agentic AI (Agent Builder)

---

## Executive Summary

This document outlines ideas and recommendations for building a compelling ODS demo that showcases Elasticsearch as a unified operational data store with AI-powered analytics and agentic capabilities. The demo will demonstrate real-time data ingestion, analytics, and intelligent querying across multiple government data sources.

---

## Demo Structure Overview

### **Facet 1: Presentation App**
- **Tool:** React-based interactive presentation (`presentation-app-main.zip`)
- **Purpose:** Quick slideshow demonstrating Elastic's ODS capabilities
- **Integration:** Can embed live demo links or screenshots from Facet 2

### **Facet 2: Live Elastic ODS Demo**
- **Platform:** Elasticsearch cluster with Agent Builder
- **Purpose:** Interactive demonstration of ODS capabilities with real data
- **Components:**
  1. Data ingestion pipelines
  2. Real-time analytics dashboards
  3. Agentic AI chatbot powered by Agent Builder
  4. Cross-source data correlation

---

## Data Source Recommendations

### **Data Source 1: IT Service Ticketing System** ✅ (Confirmed)

**Why This Works:**
- High visibility and relatable to government operations
- Rich analytics opportunities
- Demonstrates real-time operational insights
- Perfect for agentic AI use cases

**Data Structure:**
```json
{
  "ticket_id": "TKT-2026-001234",
  "created_date": "2026-02-20T10:30:00Z",
  "status": "open|resolved|pending|escalated",
  "priority": "low|medium|high|critical",
  "category": "hardware|software|network|access|other",
  "subcategory": "laptop|printer|email|vpn|password_reset",
  "requester": {
    "employee_id": "EMP-12345",
    "department": "Department of Motor Vehicles",
    "location": "Albany, NY"
  },
  "assignee": {
    "team": "IT Support - Tier 2",
    "agent_id": "AGENT-789"
  },
  "subject": "Cannot access email from home",
  "description": "Full ticket description text...",
  "resolution_time_minutes": 45,
  "sla_breach": false,
  "tags": ["remote_access", "email", "vpn"]
}
```

**Analytics to Showcase:**
- ✅ Tickets submitted in last week (count, trend)
- ✅ Common questions/issues (top categories, subcategories)
- ✅ Average resolution time by category
- ✅ SLA compliance metrics
- ✅ Department-wise ticket distribution
- ✅ Peak hours analysis
- ✅ Escalation patterns
- ✅ Agent performance metrics

**Agentic AI Use Cases:**
- "What tickets were submitted in the last week?"
- "What are the most common IT issues?"
- "Do we have data about VPN access problems in our ODS?"
- "Show me tickets from the DMV department that are still open"
- "What's the average resolution time for password reset requests?"

---

### **Data Source 2: Recommendations** 🎯

#### **Option A: Employee/HR Records (RECOMMENDED)** ⭐

**Why This Is The Best Choice:**
1. **Cross-Source Correlation Goldmine:**
   - Link tickets to employee records (e.g., "Show tickets from employees in Finance department")
   - Department-level analytics across both sources
   - Employee tenure vs. ticket frequency analysis

2. **Rich Analytics Opportunities:**
   - Department size and distribution
   - Employee onboarding/offboarding trends
   - Role-based access patterns
   - Location-based workforce analytics
   - Salary/compensation trends (anonymized)

3. **Government Relevance:**
   - State employees are a core operational asset
   - HR data is critical for workforce planning
   - Demonstrates compliance and data governance

4. **Agentic AI Power:**
   - "How many employees work in the DMV?"
   - "Which departments have the most employees?"
   - "Show me employees who submitted tickets in the last month"
   - "What's the employee count by location?"

**Data Structure:**
```json
{
  "employee_id": "EMP-12345",
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@ny.gov",
  "department": "Department of Motor Vehicles",
  "division": "Vehicle Registration",
  "job_title": "Senior Clerk",
  "job_level": "PEF-18",
  "location": {
    "city": "Albany",
    "office": "Empire State Plaza",
    "building": "Building A",
    "floor": 3
  },
  "hire_date": "2018-05-15",
  "employment_status": "active|on_leave|terminated",
  "manager_id": "EMP-00100",
  "manager_name": "Jane Smith",
  "salary_band": "50k-75k",
  "work_type": "hybrid|remote|on_site",
  "last_updated": "2026-02-25T14:30:00Z"
}
```

**Sample Analytics:**
- Total active employees: 150,000+
- Department distribution (top 10)
- Employee count by location (Albany, NYC, Buffalo, etc.)
- New hires in last 30 days
- Employees by work type (hybrid/remote/on-site)
- Average tenure by department

---

#### **Option B: DMV Vehicle Registration & License Data**

**Why This Could Work:**
- High-volume transactional data
- Demonstrates scale and performance
- Public-facing service relevance
- Real-time processing capabilities

**Data Structure:**
```json
{
  "transaction_id": "DMV-TXN-20260226-001234",
  "transaction_type": "vehicle_registration|license_renewal|title_transfer",
  "transaction_date": "2026-02-26T09:15:00Z",
  "customer": {
    "license_number": "D12345678901234",
    "name": "Jane Citizen",
    "address": "123 Main St, Albany, NY 12201"
  },
  "vehicle": {
    "vin": "1HGBH41JXMN109186",
    "make": "Honda",
    "model": "Civic",
    "year": 2020,
    "plate_number": "ABC-1234"
  },
  "office_location": "Albany DMV Office",
  "processing_time_seconds": 8,
  "status": "completed|pending|rejected"
}
```

**Analytics:**
- Transactions per day/week/month
- Peak hours by office location
- Average processing time
- Transaction types distribution
- Office performance metrics

**Limitations:**
- Less correlation opportunities with ticketing system
- Privacy concerns (PII-heavy)
- May require more data masking/anonymization

---

#### **Option C: Budget/Financial Transactions**

**Why This Could Work:**
- Demonstrates financial data governance
- Cross-department spending analytics
- Budget vs. actual tracking

**Limitations:**
- Less relatable than HR/employee data
- May be sensitive/restricted
- Fewer natural language query opportunities

---

## Recommended Approach: **Employee/HR Records (Option A)**

### **Why Employee/HR Records Wins:**

1. **Perfect Correlation Story:**
   ```
   Ticketing System + HR Records = Powerful Insights
   
   Example Queries:
   - "Show me IT tickets from employees in the Finance department"
   - "Which departments have the highest ticket-to-employee ratio?"
   - "Are remote employees submitting more tickets than on-site?"
   - "What's the average ticket resolution time by employee tenure?"
   ```

2. **Demonstrates ODS Value:**
   - Single source of truth for operational data
   - Cross-source analytics without complex joins
   - Real-time updates across systems

3. **Agentic AI Showcase:**
   - Natural language queries across both sources
   - Intelligent correlation and insights
   - Context-aware responses

4. **Government Relevance:**
   - State workforce is a core operational concern
   - HR data is essential for planning
   - Shows compliance and governance

---

## Demo Flow & Scenarios

### **Scenario 1: "What tickets were submitted in the last week?"**
**Demonstrates:**
- Real-time data ingestion
- Time-based filtering
- Aggregation capabilities

**Expected Response:**
- Total count: 1,247 tickets
- Breakdown by category
- Trend visualization
- Top departments

---

### **Scenario 2: "What are the most common questions/issues?"**
**Demonstrates:**
- Text analysis and categorization
- Aggregation and ranking
- Natural language understanding

**Expected Response:**
- Top 10 categories with counts
- Common subcategories
- Sample ticket descriptions
- Trend over time

---

### **Scenario 3: "Do we have this data in our ODS for agentic chatbot?"**
**Demonstrates:**
- Data availability check
- Index coverage analysis
- Agent Builder integration

**Expected Response:**
- ✅ Yes, we have X tickets from last week
- ✅ Yes, we have Y employee records
- Data freshness: Updated 5 minutes ago
- Coverage: 100% of IT tickets, 98% of employee records

---

### **Scenario 4: Cross-Source Analytics**
**Query:** "Show me tickets from employees in the DMV department"

**Demonstrates:**
- Cross-source correlation
- Join capabilities
- Rich analytics

**Expected Response:**
- 45 tickets from DMV employees in last week
- Breakdown by category
- Average resolution time: 2.3 hours
- Comparison to other departments

---

### **Scenario 5: HR Analytics**
**Query:** "How many employees work in the DMV?"

**Demonstrates:**
- HR data availability
- Department analytics
- Real-time counts

**Expected Response:**
- DMV has 3,247 active employees
- Breakdown by division
- Location distribution
- Comparison to other departments

---

## Technical Implementation Recommendations

### **Elasticsearch Index Structure:**

```
Indices:
├── ods-tickets-*
│   ├── Mapping: ticket_id, dates, categories, requester, assignee, text fields
│   ├── Ingest pipeline: Parse dates, extract categories, enrich with department
│   └── ILM: Hot for 30 days, warm for 90 days, cold archive
│
├── ods-employees
│   ├── Mapping: employee_id, department, location, employment details
│   ├── Ingest pipeline: Validate data, enrich with department metadata
│   └── Update policy: Real-time updates via API
│
└── ods-analytics-*
    └── Pre-aggregated metrics for fast dashboards
```

### **Data Ingestion:**

1. **Ticketing System:**
   - **Option 1:** Elastic Agent with custom integration
   - **Option 2:** Logstash pipeline from ticketing API
   - **Option 3:** Python script with Elasticsearch client (for demo)

2. **HR/Employee Records:**
   - **Option 1:** Elastic Agent monitoring HR system exports
   - **Option 2:** Scheduled sync via Python script
   - **Option 3:** Real-time API integration (if available)

### **Agent Builder Configuration:**

1. **Knowledge Base:**
   - Index: `ods-tickets-*`, `ods-employees`
   - Search configuration: Hybrid search (keyword + semantic)
   - Retrieval: Top 5-10 relevant documents

2. **System Prompt:**
   ```
   You are an AI assistant for the New York State Operational Data Store.
   You help users query and analyze operational data including:
   - IT service tickets
   - Employee/HR records
   
   Always provide accurate counts, cite sources, and offer insights.
   ```

3. **Tools/Actions:**
   - ES|QL query execution
   - Dashboard generation
   - Data export capabilities

---

## Presentation Integration

### **Slides to Add/Modify:**

1. **"ODS Demo Overview"**
   - Two data sources: Ticketing + HR
   - Real-time ingestion
   - AI-powered analytics

2. **"Live Demo"**
   - Switch to live Elastic dashboard
   - Run sample queries
   - Show Agent Builder chatbot

3. **"Cross-Source Analytics"**
   - Example: Tickets by Department (correlating both sources)
   - Visualizations
   - Insights

---

## Sample Data Generation

### **For Demo Purposes:**

1. **Ticketing Data:**
   - Generate 5,000-10,000 tickets over last 30 days
   - Realistic categories and descriptions
   - Various departments and statuses

2. **Employee Data:**
   - Generate 1,000-5,000 employee records
   - Multiple departments (DMV, Finance, IT, Health, etc.)
   - Various locations and roles

**Tools:**
- Python Faker library for realistic data
- Custom scripts to ensure correlation (same employee IDs in both sources)

---

## Success Metrics for Demo

1. **Query Response Time:** < 2 seconds for most queries
2. **Data Freshness:** < 5 minutes lag
3. **Agent Builder Accuracy:** > 90% relevant responses
4. **Cross-Source Queries:** Successful correlation
5. **Visual Appeal:** Clean dashboards, clear visualizations

---

## Next Steps

1. ✅ **Confirm Data Source 2:** Employee/HR Records (recommended)
2. **Generate Sample Data:** Create realistic datasets for both sources
3. **Set Up Elasticsearch Indices:** Configure mappings and pipelines
4. **Ingest Data:** Load sample data into Elasticsearch
5. **Configure Agent Builder:** Set up knowledge base and system prompts
6. **Build Dashboards:** Create visualizations in Kibana
7. **Test Scenarios:** Run through all demo scenarios
8. **Prepare Presentation:** Update slides with demo flow

---

## Questions to Consider

1. **Data Volume:** How much historical data? (Recommend: 30-90 days)
2. **Real-Time vs. Batch:** Real-time ingestion or scheduled syncs?
3. **Data Privacy:** Any PII concerns? (Recommend: Use anonymized data)
4. **Demo Duration:** How long is the demo? (Affects which scenarios to show)
5. **Audience:** Technical or executive? (Affects level of detail)

---

## Conclusion

**Recommended Approach:**
- **Data Source 1:** IT Service Ticketing System ✅
- **Data Source 2:** Employee/HR Records ⭐ (RECOMMENDED)

This combination provides:
- ✅ Strong correlation opportunities
- ✅ Rich analytics potential
- ✅ Perfect Agent Builder use cases
- ✅ Government-relevant scenarios
- ✅ Compelling demo narrative

The demo will showcase Elasticsearch as a powerful ODS that enables:
- Real-time operational insights
- Cross-source analytics
- AI-powered natural language querying
- Unified view of government operations

---

**Document Version:** 1.0  
**Last Updated:** February 26, 2026  
**Author:** AI Assistant (Composer)
