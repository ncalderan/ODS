#!/bin/bash
# Setup procurement/contracts data for ODS demo

set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"

echo "🚀 Setting up NY State Procurement data..."

# Check env
if [ -z "$ELASTIC_ENDPOINT" ] && [ -z "$ELASTIC_API_KEY" ]; then
  echo "❌ Set ELASTIC_ENDPOINT and ELASTIC_API_KEY"
  exit 1
fi

# Generate data
echo ""
echo "📦 Generating contracts and procurement KB..."
cd "$REPO_ROOT/data-generation"
python3 generate_contracts.py
python3 generate_procurement_kb.py

# Ingest
echo ""
echo "📤 Ingesting into Elasticsearch..."
cd "$REPO_ROOT/ingestion/python"
RECREATE=1 python3 ingest_contracts.py
python3 ingest_procurement_kb.py

# Create agent and tools
echo ""
echo "🤖 Creating Procurement Assistant agent..."
cd "$REPO_ROOT"
python3 scripts/create-procurement-tools.py
python3 scripts/create-procurement-agent.py

echo ""
echo "✅ Procurement data ready!"
echo "   - ods-contracts: 3,000 contracts"
echo "   - ods-procurement-kb: policy content"
echo "   - ods-procurement-assistant: Agent Builder agent"
echo ""
echo "Next: Create data view 'ods-contracts' in Kibana or import kibana-configs/data-views/ods-contracts.json"
