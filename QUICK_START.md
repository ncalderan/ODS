# Quick Start Guide

## Your Elastic Cloud Connection

Your connection details are configured:
- **Endpoint**: `https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com`
- **Auth**: API Key

## Run the Setup

```bash
# 1. Set your connection (already done, but here for reference)
export ELASTIC_ENDPOINT="https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com"
export ELASTIC_API_KEY="Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ=="

# 2. Install Python dependencies (if not already installed)
cd data-generation
pip3 install -r requirements.txt

# 3. Run the automated setup
cd ../scripts
./setup-tickets.sh
```

## What Happens

1. ✅ Generates 5,000 realistic IT service tickets
2. ✅ Creates `ods-tickets` index in your Elasticsearch cluster
3. ✅ Ingests all tickets in batches
4. ✅ Verifies successful ingestion

## Next Steps After Setup

1. **Open Kibana** (your Kibana URL should be similar to your ES endpoint)
   - Usually: `https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com`

2. **Create Data View**
   - Go to: Stack Management → Data Views → Create data view
   - Name: `ODS Tickets`
   - Index pattern: `ods-tickets`
   - Time field: `created_date`
   - Save

3. **Explore Data**
   - Go to: Discover
   - Select "ODS Tickets" data view
   - You should see 5,000 tickets!

4. **Import Dashboard** (optional)
   - The dashboard config is in `kibana-configs/dashboards/tickets-analytics.json`
   - You can manually create it or use Kibana-as-code if set up

5. **Test Agent Builder**
   - Go to: Machine Learning → Agent Builder
   - Create a new agent
   - Add `ods-tickets` index to knowledge base
   - Try queries like:
     - "What tickets were submitted in the last week?"
     - "What are the most common IT issues?"

## Verify Setup

Check that data was ingested:

```bash
# Count documents (should show ~5000)
curl -X GET "https://nick-test-ramp.es.us-east-2.aws.elastic-cloud.com:443/ods-tickets/_count" \
  -H "Authorization: ApiKey Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ==" \
  -H "Content-Type: application/json"
```

## Troubleshooting

**Connection Issues:**
- The script automatically adds `:443` port for Elastic Cloud endpoints
- Verify your API key has write permissions

**Data Not Appearing:**
- Check Kibana time range (should include last 30 days)
- Refresh the data view
- Verify index exists in Stack Management → Index Management

## Files Generated

- `data-generation/tickets.json` - Generated ticket data (5,000 tickets)
- Elasticsearch index: `ods-tickets` - Ingested data

## Need Help?

See [docs/TICKETING_SETUP.md](docs/TICKETING_SETUP.md) for detailed documentation.
