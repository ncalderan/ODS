#!/usr/bin/env python3
"""
Ingest procurement knowledge base into Elasticsearch.
Uses ods-knowledge-base index with procurement category.
"""

import json
import os
import sys
from pathlib import Path
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

INDEX_NAME = "ods-procurement-kb"
BATCH_SIZE = 100

ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT") or os.getenv("ELASTICSEARCH_HOST", "https://localhost:9200")
ES_API_KEY = os.getenv("ELASTIC_API_KEY")

# Reuse existing KB mapping if index exists; otherwise create with procurement-friendly mapping
INDEX_MAPPING = {
    "mappings": {
        "properties": {
            "id": {"type": "keyword"},
            "category": {"type": "keyword"},
            "subcategory": {"type": "keyword"},
            "question": {"type": "text"},
            "questions": {"type": "keyword"},
            "answer": {"type": "text"},
            "tags": {"type": "keyword"},
            "metadata": {"type": "object", "enabled": False},
        }
    },
    "settings": {"number_of_shards": 1, "number_of_replicas": 0},
}


def create_es_client():
    endpoint = ES_ENDPOINT
    if ".elastic-cloud.com" in endpoint and ":443" not in endpoint:
        endpoint = f"{endpoint}:443"
    if ES_API_KEY:
        return Elasticsearch([endpoint], api_key=ES_API_KEY, verify_certs=True, request_timeout=60)
    return Elasticsearch([endpoint], basic_auth=(os.getenv("ELASTICSEARCH_USERNAME", "elastic"), os.getenv("ELASTICSEARCH_PASSWORD", "")), verify_certs=True, request_timeout=60)


def main():
    kb_file = Path(__file__).parent.parent.parent / "data-generation" / "procurement_knowledge_base.json"
    if not kb_file.exists():
        print(f"❌ Run: python data-generation/generate_procurement_kb.py")
        sys.exit(1)

    entries = json.loads(kb_file.read_text())
    es = create_es_client()

    if es.indices.exists(index=INDEX_NAME):
        es.indices.delete(index=INDEX_NAME)
        print(f"🗑️  Deleted existing {INDEX_NAME}")
    if not es.indices.exists(index=INDEX_NAME):
        es.indices.create(index=INDEX_NAME, body=INDEX_MAPPING)
        print(f"✅ Created {INDEX_NAME}")

    def gen():
        for entry in entries:
            for q in entry.get("questions", [entry.get("question", "")]):
                if not q:
                    continue
                yield {
                    "_index": INDEX_NAME,
                    "_source": {
                        "id": entry["id"],
                        "category": entry["category"],
                        "subcategory": entry["subcategory"],
                        "question": q,
                        "questions": entry.get("questions", []),
                        "answer": entry["answer"],
                        "tags": entry.get("tags", []),
                        "metadata": {},
                    },
                }

    docs = list(gen())
    success, _ = bulk(es, docs, chunk_size=BATCH_SIZE, request_timeout=60)
    es.indices.refresh(index=INDEX_NAME)
    print(f"✅ Ingested {success} procurement KB documents")


if __name__ == "__main__":
    main()
