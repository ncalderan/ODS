#!/bin/bash
# Verify Agent Builder setup

echo "🔍 Verifying Agent Builder Setup"
echo "================================="
echo ""

KIBANA_URL="${KIBANA_URL:-https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com}"
API_KEY="${ELASTIC_API_KEY:-Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ==}"

echo "Kibana URL: $KIBANA_URL"
echo ""

# Check if we can connect
echo "📡 Testing Kibana connection..."
response=$(curl -s -w "\n%{http_code}" \
  -H "Authorization: ApiKey $API_KEY" \
  -H "kbn-xsrf: true" \
  "$KIBANA_URL/api/status" 2>/dev/null)

http_code=$(echo "$response" | tail -n1)
if [ "$http_code" = "200" ]; then
    echo "✅ Kibana connection successful"
else
    echo "❌ Cannot connect to Kibana (HTTP $http_code)"
    exit 1
fi

echo ""
echo "📋 Setup Checklist:"
echo ""
echo "Please verify in Kibana UI ($KIBANA_URL):"
echo ""
echo "✅ Knowledge Base Created:"
echo "   - Name: ODS Tickets Knowledge Base"
echo "   - Index: ods-tickets"
echo "   - Go to: Machine Learning → Agent Builder → Knowledge Bases"
echo ""
echo "✅ Agent Created:"
echo "   - Name: ODS Analytics Assistant"
echo "   - Knowledge Base: Attached"
echo "   - ES|QL Tool: query_tickets_esql configured"
echo "   - Go to: Machine Learning → Agent Builder → Agents"
echo ""
echo "🧪 Test Queries:"
echo "   1. 'What tickets were submitted in the last week?'"
echo "   2. 'What are the most common IT issues?'"
echo "   3. 'Show me tickets from the DMV department'"
echo ""
echo "📖 Full setup guide: agent-builder/QUICK_SETUP.md"
