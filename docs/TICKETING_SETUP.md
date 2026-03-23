# Ticketing System Dataset - Setup Guide

This guide walks you through setting up the IT Service Ticketing System dataset for the ODS demo.

## Prerequisites

- Python 3.8+
- Access to an Elasticsearch cluster (8.0+)
- Elasticsearch credentials

## Quick Start

```bash
# 1. Install Python dependencies
cd data-generation
pip install -r requirements.txt

# 2. Generate ticket data
python generate_tickets.py

# 3. Set Elasticsearch connection
# For Elastic Cloud (API Key):
export ELASTIC_ENDPOINT="https://your-cluster.es.region.aws.elastic-cloud.com"
export ELASTIC_API_KEY="your-api-key"

# OR for self-managed (Username/Password):
export ELASTICSEARCH_HOST="https://your-cluster:9200"
export ELASTICSEARCH_USERNAME="elastic"
export ELASTICSEARCH_PASSWORD="your-password"
export ELASTICSEARCH_VERIFY_CERTS="false"  # Set to "true" for production

# 4. Ingest data
cd ../ingestion/python
python ingest_tickets.py
```

## Step-by-Step Instructions

### Step 1: Generate Ticket Data

The data generation script creates realistic IT service tickets with:
- 5,000 tickets over the last 30 days
- Various categories (hardware, software, network, access, other)
- Realistic priorities, statuses, and departments
- Correlated employee IDs (for future HR data integration)

```bash
cd data-generation
python generate_tickets.py
```

**Output:**
- `tickets.json` - JSON file with all generated tickets
- Summary statistics printed to console

**Configuration:**
Edit `generate_tickets.py` to adjust:
- `NUM_TICKETS` - Number of tickets to generate
- `DAYS_BACK` - How far back to generate tickets

### Step 2: Ingest into Elasticsearch

The ingestion script:
- Creates the `ods-tickets` index with proper mapping
- Ingests tickets in batches of 500
- Provides progress feedback
- Verifies successful ingestion

```bash
cd ingestion/python

# Set connection details
export ELASTICSEARCH_HOST="https://your-cluster:9200"
export ELASTICSEARCH_USERNAME="elastic"
export ELASTICSEARCH_PASSWORD="your-password"

# Run ingestion
python ingest_tickets.py
```

**Index Created:**
- Name: `ods-tickets`
- Time field: `created_date`
- Shards: 1, Replicas: 0 (adjust for production)

### Step 3: Create Kibana Data View

1. Open Kibana → Stack Management → Data Views
2. Create data view:
   - Name: `ODS Tickets`
   - Index pattern: `ods-tickets`
   - Time field: `created_date`
3. Save

**Or use the config file:**
The data view config is in `kibana-configs/data-views/ods-tickets.json` (requires manual import via API or UI).

### Step 4: Import Dashboard (Optional)

If you have Kibana-as-code set up:

```bash
# Set Kibana connection
export KIBANA_URL="https://your-kibana:5601"
export KIBANA_USERNAME="elastic"
export KIBANA_PASSWORD="your-password"

# Import dashboard
cat kibana-configs/dashboards/tickets-analytics.json | \
  node scripts/kibana-as-code.js dashboard create -
```

**Or create manually:**
1. Open Kibana → Dashboard → Create Dashboard
2. Add visualizations based on the config in `kibana-configs/dashboards/tickets-analytics.json`

## Data Structure

### Ticket Document

```json
{
  "ticket_id": "TKT-2026-001234",
  "created_date": "2026-02-20T10:30:00Z",
  "status": "resolved",
  "priority": "high",
  "category": "software",
  "subcategory": "email",
  "requester": {
    "employee_id": "EMP-12345",
    "department": "Department of Motor Vehicles",
    "location": "Albany"
  },
  "assignee": {
    "team": "IT Support - Tier 2",
    "agent_id": "AGENT-789"
  },
  "subject": "Cannot access email",
  "description": "Full ticket description...",
  "resolution_time_minutes": 45,
  "sla_breach": false,
  "tags": ["software", "email"]
}
```

### Fields

| Field | Type | Description |
|-------|------|-------------|
| `ticket_id` | keyword | Unique ticket identifier |
| `created_date` | date | When ticket was created |
| `status` | keyword | open, in_progress, pending, resolved, escalated |
| `priority` | keyword | low, medium, high, critical |
| `category` | keyword | hardware, software, network, access, other |
| `subcategory` | keyword | Specific subcategory |
| `requester.employee_id` | keyword | Employee who submitted ticket |
| `requester.department` | keyword | NY State department |
| `requester.location` | keyword | Office location |
| `assignee.team` | keyword | Support team assigned |
| `assignee.agent_id` | keyword | Support agent ID |
| `subject` | text/keyword | Ticket subject |
| `description` | text | Full ticket description |
| `resolution_time_minutes` | integer | Time to resolve (if resolved) |
| `sla_breach` | boolean | Whether SLA was breached |
| `tags` | keyword[] | Tags for categorization |

## Analytics Available

The dashboard includes:

1. **KPIs (Top Row)**
   - Total Tickets
   - Open Tickets
   - Average Resolution Time
   - SLA Breaches

2. **Trends**
   - Tickets Over Time (area chart)
   - Tickets by Category (horizontal bar)
   - Tickets by Status (horizontal bar)
   - Tickets by Department (horizontal bar)

## Sample Queries

### ES|QL Queries

```esql
// Total tickets in last week
FROM ods-tickets
| WHERE created_date >= NOW() - 7d
| STATS count = COUNT()

// Most common issues
FROM ods-tickets
| STATS count = COUNT() BY category, subcategory
| SORT count DESC
| LIMIT 10

// Average resolution time by priority
FROM ods-tickets
| WHERE status == "resolved"
| STATS avg_time = AVG(resolution_time_minutes) BY priority
| SORT priority DESC

// Tickets by department
FROM ods-tickets
| STATS count = COUNT() BY department = requester.department
| SORT count DESC
```

### Natural Language Queries (Agent Builder)

- "What tickets were submitted in the last week?"
- "What are the most common IT issues?"
- "Show me tickets from the DMV department"
- "What's the average resolution time for password reset requests?"
- "How many critical tickets are still open?"

## Troubleshooting

### Connection Issues

**Error: Cannot connect to Elasticsearch**
- Verify `ELASTICSEARCH_HOST` is correct
- Check credentials in `ELASTICSEARCH_USERNAME` and `ELASTICSEARCH_PASSWORD`
- For self-signed certs, set `ELASTICSEARCH_VERIFY_CERTS="false"`

### Index Already Exists

The script will prompt to delete and recreate. To keep existing data:
- Use a different index name
- Or manually delete: `curl -X DELETE "https://your-cluster:9200/ods-tickets"`

### Data Not Appearing in Kibana

1. Verify index exists: `curl "https://your-cluster:9200/_cat/indices/ods-tickets"`
2. Check document count: `curl "https://your-cluster:9200/ods-tickets/_count"`
3. Refresh Kibana data view
4. Check time range in Kibana (should include last 30 days)

## Next Steps

Once tickets are ingested:

1. ✅ Verify data in Kibana Discover
2. ✅ Create/import dashboard
3. ✅ Test Agent Builder queries
4. ⏭️ Add Employee/HR dataset (next dataset)

## Files Reference

- **Data Generation**: `data-generation/generate_tickets.py`
- **Ingestion**: `ingestion/python/ingest_tickets.py`
- **Dashboard Config**: `kibana-configs/dashboards/tickets-analytics.json`
- **Data View Config**: `kibana-configs/data-views/ods-tickets.json`
