#!/usr/bin/env python3
"""
Ingest contract data into Elasticsearch.
"""

import json
import os
import sys
from pathlib import Path
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

INDEX_NAME = "ods-contracts"
BATCH_SIZE = 500

ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT") or os.getenv("ELASTICSEARCH_HOST", "https://localhost:9200")
ES_API_KEY = os.getenv("ELASTIC_API_KEY")
ES_USER = os.getenv("ELASTICSEARCH_USERNAME", "elastic")
ES_PASSWORD = os.getenv("ELASTICSEARCH_PASSWORD", "")
ES_VERIFY_CERTS = os.getenv("ELASTICSEARCH_VERIFY_CERTS", "true").lower() == "true"

INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "contract_id": {"type": "keyword"},
            "contract_number": {"type": "keyword"},
            "vendor_name": {"type": "keyword", "fields": {"text": {"type": "text"}}},
            "vendor_address": {"type": "text"},
            "agency": {"type": "keyword", "fields": {"text": {"type": "text"}}},
            "business_unit": {"type": "keyword"},
            "description": {"type": "text"},
            "contract_amount": {"type": "float"},
            "expenditures_to_date": {"type": "float"},
            "start_date": {"type": "date"},
            "end_date": {"type": "date"},
            "approval_date": {"type": "date"},
            "approver": {"type": "keyword"},
            "contract_category": {"type": "keyword"},
            "method_of_award": {"type": "keyword"},
            "number_of_bids": {"type": "integer"},
            "status": {"type": "keyword"},
            "created_date": {"type": "date"},
        }
    },
    "settings": {"number_of_shards": 1, "number_of_replicas": 0},
}


def create_es_client():
    endpoint = ES_ENDPOINT
    if ".elastic-cloud.com" in endpoint and ":443" not in endpoint:
        endpoint = f"{endpoint}:443"
    elif ":" not in endpoint.split("://")[1]:
        endpoint = f"{endpoint}:9200"

    if ES_API_KEY:
        es = Elasticsearch([endpoint], api_key=ES_API_KEY, verify_certs=ES_VERIFY_CERTS, request_timeout=60)
    else:
        es = Elasticsearch([endpoint], basic_auth=(ES_USER, ES_PASSWORD), verify_certs=ES_VERIFY_CERTS, request_timeout=60)

    if not es.ping():
        raise Exception("Cannot connect to Elasticsearch")
    return es


def main():
    contracts_file = Path(__file__).parent.parent.parent / "data-generation" / "contracts.json"
    if not contracts_file.exists():
        print(f"❌ Run: python data-generation/generate_contracts.py")
        sys.exit(1)

    contracts = json.loads(contracts_file.read_text())
    es = create_es_client()

    force = os.getenv("RECREATE", "").lower() in ("1", "true", "yes")
    if es.indices.exists(index=INDEX_NAME):
        if force:
            es.indices.delete(index=INDEX_NAME)
            print(f"🗑️  Deleted existing {INDEX_NAME}")
        else:
            print(f"⚠️  Index exists. Set RECREATE=1 to overwrite.")
            sys.exit(0)

    es.indices.create(index=INDEX_NAME, body=INDEX_MAPPING)
    print(f"✅ Created {INDEX_NAME}")

    def gen():
        for c in contracts:
            yield {"_index": INDEX_NAME, "_source": c}

    success, failed = bulk(es, gen(), chunk_size=BATCH_SIZE, request_timeout=60)
    es.indices.refresh(index=INDEX_NAME)
    print(f"✅ Ingested {success} contracts")
    if failed:
        print(f"❌ Failed: {len(failed)}")


if __name__ == "__main__":
    main()
