#!/bin/bash
# Setup script for Ticketing System dataset
# This script automates the full setup process

set -e  # Exit on error

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "🚀 ODS Demo - Ticketing System Setup"
echo "===================================="
echo ""

# Check prerequisites
echo "📋 Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed"
    exit 1
fi

if [ -z "$ELASTIC_ENDPOINT" ] && [ -z "$ELASTICSEARCH_HOST" ]; then
    echo "⚠️  Elasticsearch endpoint not set"
    echo "   For Elastic Cloud: export ELASTIC_ENDPOINT='https://your-cluster.es.region.aws.elastic-cloud.com'"
    echo "   For self-managed: export ELASTICSEARCH_HOST='https://your-cluster:9200'"
    exit 1
fi

if [ -z "$ELASTIC_API_KEY" ] && [ -z "$ELASTICSEARCH_PASSWORD" ]; then
    echo "⚠️  Elasticsearch authentication not set"
    echo "   For Elastic Cloud: export ELASTIC_API_KEY='your-api-key'"
    echo "   For self-managed: export ELASTICSEARCH_USERNAME='elastic'"
    echo "                     export ELASTICSEARCH_PASSWORD='your-password'"
    exit 1
fi

echo "✅ Prerequisites check passed"
echo ""

# Step 1: Generate data
echo "📊 Step 1: Generating ticket data..."
cd "$PROJECT_ROOT/data-generation"

if [ ! -f "requirements.txt" ]; then
    echo "❌ requirements.txt not found"
    exit 1
fi

# Install dependencies if needed
if ! python3 -c "import faker" &> /dev/null; then
    echo "   Installing Python dependencies..."
    pip3 install -r requirements.txt
fi

# Generate tickets
python3 generate_tickets.py
echo ""

# Step 2: Ingest data
echo "📤 Step 2: Ingesting data into Elasticsearch..."
cd "$PROJECT_ROOT/ingestion/python"

if [ ! -f "ingest_tickets.py" ]; then
    echo "❌ ingest_tickets.py not found"
    exit 1
fi

python3 ingest_tickets.py
echo ""

# Summary
echo "✅ Setup complete!"
echo ""
echo "Next steps:"
echo "  1. Open Kibana and create data view for 'ods-tickets'"
echo "  2. Import dashboard from kibana-configs/dashboards/tickets-analytics.json"
echo "  3. Test queries in Discover or Agent Builder"
echo ""
echo "📖 See docs/TICKETING_SETUP.md for detailed instructions"
