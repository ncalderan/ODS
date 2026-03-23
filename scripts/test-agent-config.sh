#!/bin/bash
# Test Agent Builder configuration and verify prerequisites

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "🔍 Testing Agent Builder Configuration"
echo "======================================"
echo ""

# Check if Elasticsearch connection is set
if [ -z "$ELASTIC_ENDPOINT" ] && [ -z "$ELASTICSEARCH_HOST" ]; then
    echo "⚠️  Elasticsearch endpoint not set"
    exit 1
fi

# Check if ods-tickets index exists
echo "📊 Checking ods-tickets index..."
cd "$PROJECT_ROOT"

python3 << 'EOF'
import os
import sys
from elasticsearch import Elasticsearch

endpoint = os.getenv('ELASTIC_ENDPOINT') or os.getenv('ELASTICSEARCH_HOST', 'https://localhost:9200')
if '.elastic-cloud.com' in endpoint and ':443' not in endpoint:
    endpoint = f"{endpoint}:443"

api_key = os.getenv('ELASTIC_API_KEY')
username = os.getenv('ELASTICSEARCH_USERNAME', 'elastic')
password = os.getenv('ELASTICSEARCH_PASSWORD', '')

try:
    if api_key:
        es = Elasticsearch([endpoint], api_key=api_key, verify_certs=True)
    else:
        es = Elasticsearch([endpoint], basic_auth=(username, password), verify_certs=False)
    
    # Check if index exists
    if es.indices.exists(index='ods-tickets'):
        count = es.count(index='ods-tickets')['count']
        print(f"✅ Index 'ods-tickets' exists with {count:,} documents")
        
        # Check sample document structure
        sample = es.search(index='ods-tickets', size=1)['hits']['hits']
        if sample:
            doc = sample[0]['_source']
            required_fields = ['ticket_id', 'created_date', 'status', 'category', 'requester']
            missing = [f for f in required_fields if f not in doc]
            if missing:
                print(f"⚠️  Missing fields: {missing}")
            else:
                print("✅ Document structure looks good")
    else:
        print("❌ Index 'ods-tickets' does not exist")
        print("   Run: ./scripts/setup-tickets.sh")
        sys.exit(1)
        
except Exception as e:
    print(f"❌ Error: {e}")
    sys.exit(1)
EOF

echo ""
echo "✅ Prerequisites check passed!"
echo ""
echo "Next steps:"
echo "  1. Open Kibana: https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com"
echo "  2. Go to: Machine Learning → Agent Builder"
echo "  3. Follow setup guide: agent-builder/AGENT_SETUP.md"
echo ""
