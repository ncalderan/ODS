#!/usr/bin/env python3
"""
Ingest knowledge base content into Elasticsearch for ticket submission chatbot.

This creates an index with Q&A pairs that can be searched by the chatbot.
"""

import json
import os
import sys
from pathlib import Path
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# Configuration
INDEX_NAME = "ods-knowledge-base"
BATCH_SIZE = 100

# Get Elasticsearch connection from environment
ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT") or os.getenv("ELASTICSEARCH_HOST", "https://localhost:9200")
ES_API_KEY = os.getenv("ELASTIC_API_KEY")
ES_USER = os.getenv("ELASTICSEARCH_USERNAME", "elastic")
ES_PASSWORD = os.getenv("ELASTICSEARCH_PASSWORD", "")
ES_VERIFY_CERTS = os.getenv("ELASTICSEARCH_VERIFY_CERTS", "true").lower() == "true"

# Index mapping for knowledge base
INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "id": {"type": "keyword"},
            "category": {"type": "keyword"},
            "subcategory": {"type": "keyword"},
            "questions": {
                "type": "text",
                "fields": {
                    "keyword": {"type": "keyword"}
                }
            },
            "answer": {
                "type": "text",
                "fields": {
                    "keyword": {"type": "keyword"}
                }
            },
            "tags": {"type": "keyword"},
            "metadata.deflection_potential": {"type": "keyword"},
            "metadata.can_be_automated": {"type": "boolean"},
            "metadata.estimated_resolution_time": {"type": "keyword"}
        }
    },
    "settings": {
        "number_of_shards": 1,
        "number_of_replicas": 0
    }
}

def create_es_client():
    """Create Elasticsearch client."""
    endpoint = ES_ENDPOINT
    if '.elastic-cloud.com' in endpoint and ':443' not in endpoint:
        endpoint = f"{endpoint}:443"
    
    try:
        if ES_API_KEY:
            es = Elasticsearch([endpoint], api_key=ES_API_KEY, verify_certs=ES_VERIFY_CERTS)
        else:
            es = Elasticsearch([endpoint], basic_auth=(ES_USER, ES_PASSWORD), verify_certs=ES_VERIFY_CERTS)
        
        if not es.ping():
            raise Exception("Cannot connect to Elasticsearch")
        return es
    except Exception as e:
        print(f"❌ Error connecting to Elasticsearch: {e}")
        sys.exit(1)

def create_index(es):
    """Create index with mapping if it doesn't exist."""
    if es.indices.exists(index=INDEX_NAME):
        print(f"⚠️  Index '{INDEX_NAME}' already exists.")
        print(f"🗑️  Deleting existing index to update with new data...")
        es.indices.delete(index=INDEX_NAME)
        print(f"🗑️  Deleted existing index")
    
    es.indices.create(index=INDEX_NAME, body=INDEX_MAPPING)
    print(f"✅ Created index: {INDEX_NAME}")

def load_knowledge_base(file_path):
    """Load knowledge base from JSON file."""
    with open(file_path, 'r') as f:
        kb_entries = json.load(f)
    return kb_entries

def ingest_knowledge_base(es, kb_entries):
    """Ingest knowledge base entries."""
    def gen_docs():
        for entry in kb_entries:
            # Create a document for each question-answer pair
            # This allows better semantic search
            for question in entry.get('questions', []):
                yield {
                    "_index": INDEX_NAME,
                    "_source": {
                        "id": entry['id'],
                        "category": entry['category'],
                        "subcategory": entry['subcategory'],
                        "question": question,
                        "questions": entry['questions'],  # All questions for context
                        "answer": entry['answer'],
                        "tags": entry.get('tags', []),
                        "metadata": entry.get('metadata', {})
                    }
                }
    
    print(f"\n📤 Ingesting {len(kb_entries)} knowledge base entries...")
    
    success_count = 0
    error_count = 0
    
    for i in range(0, len(kb_entries), BATCH_SIZE):
        batch = kb_entries[i:i + BATCH_SIZE]
        batch_num = (i // BATCH_SIZE) + 1
        total_batches = (len(kb_entries) + BATCH_SIZE - 1) // BATCH_SIZE
        
        try:
            success, failed = bulk(es, gen_docs(), chunk_size=BATCH_SIZE, max_retries=3)
            success_count += success
            if failed:
                error_count += len(failed)
                print(f"  ⚠️  Batch {batch_num}/{total_batches}: {len(failed)} errors")
            else:
                print(f"  ✅ Batch {batch_num}/{total_batches}: {len(batch)} entries")
        except Exception as e:
            print(f"  ❌ Batch {batch_num}/{total_batches} failed: {e}")
            error_count += len(batch)
    
    print(f"\n📊 Ingestion Summary:")
    print(f"  ✅ Success: {success_count}")
    if error_count > 0:
        print(f"  ❌ Errors: {error_count}")
    
    es.indices.refresh(index=INDEX_NAME)
    print(f"🔄 Index refreshed")

def main():
    """Main ingestion function."""
    script_dir = Path(__file__).parent
    kb_file = script_dir.parent.parent / "data-generation" / "knowledge_base.json"
    
    if not kb_file.exists():
        print(f"❌ Knowledge base file not found: {kb_file}")
        print(f"\nPlease generate knowledge base first:")
        print(f"  cd data-generation")
        print(f"  python generate_knowledge_base.py")
        sys.exit(1)
    
    print("🚀 Starting knowledge base ingestion...")
    print(f"📁 Reading from: {kb_file}")
    
    kb_entries = load_knowledge_base(kb_file)
    print(f"📊 Loaded {len(kb_entries)} knowledge base entries")
    
    es = create_es_client()
    print(f"✅ Connected to Elasticsearch")
    
    create_index(es)
    ingest_knowledge_base(es, kb_entries)
    
    print(f"\n🎉 Ingestion complete!")
    print(f"\nNext steps:")
    print(f"  1. Create knowledge base in Kibana with index '{INDEX_NAME}'")
    print(f"  2. Create ticket submission agent")
    print(f"  3. Test with sample questions")

if __name__ == "__main__":
    main()
