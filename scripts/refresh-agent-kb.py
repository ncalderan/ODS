#!/usr/bin/env python3
"""
Refresh agent knowledge base to pick up reindexed data.
"""

import os
import sys
import requests

KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL:
    ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT", "")
    if ES_ENDPOINT:
        KIBANA_URL = ES_ENDPOINT.replace(".es.", ".kb.")
    else:
        print("❌ KIBANA_URL or ELASTIC_ENDPOINT not set")
        sys.exit(1)

if not KIBANA_URL.startswith("http"):
    KIBANA_URL = f"https://{KIBANA_URL}"
KIBANA_URL = KIBANA_URL.rstrip("/")

KIBANA_API_KEY = os.getenv("KIBANA_API_KEY") or os.getenv("ELASTIC_API_KEY")

def get_session():
    """Create requests session with auth."""
    session = requests.Session()
    session.verify = True
    session.headers.update({
        "Authorization": f"ApiKey {KIBANA_API_KEY}",
        "kbn-xsrf": "true",
        "Content-Type": "application/json"
    })
    return session

def refresh_knowledge_base(session, kb_id):
    """Refresh knowledge base to pick up new data."""
    endpoints = [
        f"/api/ml/knowledge_base/{kb_id}/refresh",
        f"/internal/ml/knowledge_base/{kb_id}/refresh",
        f"/api/ent/search/knowledge_base/{kb_id}/refresh",
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            response = session.post(url)
            
            if response.status_code in [200, 201]:
                print(f"✅ Knowledge base refreshed via {endpoint}")
                return True
        except Exception as e:
            continue
    
    return False

def main():
    print("🔄 Refreshing agent knowledge bases...")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    session = get_session()
    
    # Try to refresh common KB IDs
    kb_ids = [
        "ods-tickets-kb",
        "ods-knowledge-base-kb",
    ]
    
    refreshed = False
    for kb_id in kb_ids:
        print(f"Trying to refresh: {kb_id}...")
        if refresh_knowledge_base(session, kb_id):
            refreshed = True
    
    if not refreshed:
        print("\n⚠️  Could not refresh via API")
        print("\n💡 Manual refresh steps:")
        print("   1. Go to Kibana → Machine Learning → Agent Builder")
        print("   2. Open your agent configuration")
        print("   3. Go to Knowledge Base section")
        print("   4. Click 'Refresh' or 'Reindex' button")
        print("   5. Or remove and re-add the knowledge base")
        print("\n   The knowledge base data has been reindexed in Elasticsearch.")
        print("   The agent should pick up the new data automatically, but")
        print("   refreshing ensures the latest data is available immediately.")

if __name__ == "__main__":
    main()
