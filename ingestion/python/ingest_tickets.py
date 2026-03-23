#!/usr/bin/env python3
"""
Ingest ticket data into Elasticsearch.

This script:
- Reads tickets from JSON file
- Creates index with proper mapping
- Ingests tickets in batches
- Provides progress feedback
"""

import json
import os
import sys
from pathlib import Path
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# Configuration
INDEX_NAME = "ods-tickets"
BATCH_SIZE = 500

# Get Elasticsearch connection from environment or use defaults
# Support both API key (Elastic Cloud) and username/password auth
ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT") or os.getenv("ELASTICSEARCH_HOST", "https://localhost:9200")
ES_API_KEY = os.getenv("ELASTIC_API_KEY")
ES_USER = os.getenv("ELASTICSEARCH_USERNAME", "elastic")
ES_PASSWORD = os.getenv("ELASTICSEARCH_PASSWORD", "")
ES_VERIFY_CERTS = os.getenv("ELASTICSEARCH_VERIFY_CERTS", "true").lower() == "true"

# Index mapping for tickets
INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "ticket_id": {"type": "keyword"},
            "created_date": {"type": "date"},
            "status": {"type": "keyword"},
            "priority": {"type": "keyword"},
            "category": {"type": "keyword"},
            "subcategory": {"type": "keyword"},
            "requester": {
                "properties": {
                    "employee_id": {"type": "keyword"},
                    "department": {"type": "keyword"},
                    "location": {"type": "keyword"}
                }
            },
            "assignee": {
                "properties": {
                    "team": {"type": "keyword"},
                    "agent_id": {"type": "keyword"}
                }
            },
            "subject": {
                "type": "text",
                "fields": {
                    "keyword": {"type": "keyword"}
                }
            },
            "description": {"type": "text"},
            "resolution_time_minutes": {"type": "integer"},
            "sla_breach": {"type": "boolean"},
            "tags": {"type": "keyword"}
        }
    },
    "settings": {
        "number_of_shards": 1,
        "number_of_replicas": 0
    }
}


def create_es_client():
    """Create Elasticsearch client."""
    try:
        # Ensure endpoint has a port (required by Elasticsearch client)
        endpoint = ES_ENDPOINT
        if '://' in endpoint:
            # Parse URL
            if endpoint.count(':') == 2 and not endpoint.split(':')[2].startswith('//'):
                # Has port already (e.g., https://host:9200)
                pass
            elif '.elastic-cloud.com' in endpoint and ':443' not in endpoint:
                # Elastic Cloud endpoint without port - add :443
                endpoint = f"{endpoint}:443"
            elif ':' not in endpoint.split('://')[1]:
                # No port specified - default to 9200 for non-Cloud
                endpoint = f"{endpoint}:9200"
        
        # Use API key if provided (Elastic Cloud), otherwise use username/password
        if ES_API_KEY:
            es = Elasticsearch(
                [endpoint],
                api_key=ES_API_KEY,
                verify_certs=ES_VERIFY_CERTS,
                request_timeout=60
            )
            auth_method = "API Key"
        else:
            es = Elasticsearch(
                [endpoint],
                basic_auth=(ES_USER, ES_PASSWORD),
                verify_certs=ES_VERIFY_CERTS,
                request_timeout=60
            )
            auth_method = "Username/Password"
        
        # Test connection
        if not es.ping():
            raise Exception("Cannot connect to Elasticsearch")
        
        print(f"✅ Connected using {auth_method}")
        return es
    except Exception as e:
        print(f"❌ Error connecting to Elasticsearch: {e}")
        print(f"\nConnection details:")
        print(f"  Endpoint: {ES_ENDPOINT}")
        if ES_API_KEY:
            print(f"  Auth: API Key (***{ES_API_KEY[-4:]})")
        else:
            print(f"  Auth: {ES_USER}")
        print(f"  Verify certs: {ES_VERIFY_CERTS}")
        print(f"\nSet environment variables:")
        print(f"  # For Elastic Cloud (API Key):")
        print(f"  export ELASTIC_ENDPOINT='https://your-cluster.es.region.aws.elastic-cloud.com'")
        print(f"  export ELASTIC_API_KEY='your-api-key'")
        print(f"\n  # For self-managed (Username/Password):")
        print(f"  export ELASTICSEARCH_HOST='https://your-cluster:9200'")
        print(f"  export ELASTICSEARCH_USERNAME='elastic'")
        print(f"  export ELASTICSEARCH_PASSWORD='your-password'")
        sys.exit(1)


def create_index(es):
    """Create index with mapping if it doesn't exist."""
    if es.indices.exists(index=INDEX_NAME):
        print(f"⚠️  Index '{INDEX_NAME}' already exists.")
        response = input("Delete and recreate? (y/N): ")
        if response.lower() == 'y':
            es.indices.delete(index=INDEX_NAME)
            print(f"🗑️  Deleted existing index")
        else:
            print(f"📝 Using existing index")
            return
    
    es.indices.create(index=INDEX_NAME, body=INDEX_MAPPING)
    print(f"✅ Created index: {INDEX_NAME}")


def load_tickets(file_path):
    """Load tickets from JSON file."""
    with open(file_path, 'r') as f:
        tickets = json.load(f)
    return tickets


def ingest_tickets(es, tickets):
    """Ingest tickets in batches."""
    print(f"\n📤 Ingesting {len(tickets)} tickets in batches of {BATCH_SIZE}...")
    
    success_count = 0
    error_count = 0
    total_batches = (len(tickets) + BATCH_SIZE - 1) // BATCH_SIZE
    
    for i in range(0, len(tickets), BATCH_SIZE):
        batch = tickets[i:i + BATCH_SIZE]
        batch_num = (i // BATCH_SIZE) + 1
        
        # Create generator for this batch only
        def gen_batch_docs():
            for ticket in batch:
                yield {
                    "_index": INDEX_NAME,
                    "_source": ticket
                }
        
        try:
            success, failed = bulk(
                es,
                gen_batch_docs(),
                chunk_size=BATCH_SIZE,
                max_retries=3,
                request_timeout=60
            )
            success_count += success
            if failed:
                error_count += len(failed)
                print(f"  ⚠️  Batch {batch_num}/{total_batches}: {len(failed)} errors")
            else:
                print(f"  ✅ Batch {batch_num}/{total_batches}: {len(batch)} tickets")
        except Exception as e:
            print(f"  ❌ Batch {batch_num}/{total_batches} failed: {e}")
            error_count += len(batch)
    
    print(f"\n📊 Ingestion Summary:")
    print(f"  ✅ Success: {success_count}")
    if error_count > 0:
        print(f"  ❌ Errors: {error_count}")
    
    # Refresh index to make data searchable
    es.indices.refresh(index=INDEX_NAME)
    print(f"🔄 Index refreshed")


def verify_ingestion(es):
    """Verify data was ingested correctly."""
    count = es.count(index=INDEX_NAME)['count']
    print(f"\n✅ Verification:")
    print(f"  Total documents in index: {count}")
    
    # Sample a few documents
    sample = es.search(index=INDEX_NAME, size=1)['hits']['hits']
    if sample:
        print(f"\n📄 Sample document:")
        print(json.dumps(sample[0]['_source'], indent=2))


def main():
    """Main ingestion function."""
    # Find tickets file
    script_dir = Path(__file__).parent
    tickets_file = script_dir.parent.parent / "data-generation" / "tickets.json"
    
    if not tickets_file.exists():
        print(f"❌ Tickets file not found: {tickets_file}")
        print(f"\nPlease generate tickets first:")
        print(f"  cd data-generation")
        print(f"  python generate_tickets.py")
        sys.exit(1)
    
    print("🚀 Starting ticket ingestion...")
    print(f"📁 Reading tickets from: {tickets_file}")
    
    # Load tickets
    tickets = load_tickets(tickets_file)
    print(f"📊 Loaded {len(tickets)} tickets")
    
    # Create ES client
    es = create_es_client()
    print(f"✅ Connected to Elasticsearch")
    
    # Create index
    create_index(es)
    
    # Ingest tickets
    ingest_tickets(es, tickets)
    
    # Verify
    verify_ingestion(es)
    
    print(f"\n🎉 Ingestion complete!")
    print(f"\nNext steps:")
    print(f"  1. Open Kibana and create data view for '{INDEX_NAME}'")
    print(f"  2. Import dashboard configs from kibana-configs/")
    print(f"  3. Test queries in Discover or Agent Builder")


if __name__ == "__main__":
    main()
