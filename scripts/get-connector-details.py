#!/usr/bin/env python3
"""
Get detailed information about the email connector.
"""

import os
import sys
import requests
import json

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

def get_connector_details(session, connector_id):
    """Get detailed connector information."""
    endpoints = [
        f"/api/actions/connectors/{connector_id}",
        f"/api/actions/connector/{connector_id}",
        f"/internal/actions/connectors/{connector_id}",
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            response = session.get(url)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code != 404:
                print(f"⚠️  {endpoint}: {response.status_code}")
        except Exception as e:
            continue
    
    return None

def main():
    connector_id = "elastic-cloud-email"
    
    print(f"🔍 Getting connector details for: {connector_id}\n")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    session = get_session()
    
    connector = get_connector_details(session, connector_id)
    
    if connector:
        print("✅ Connector details:\n")
        print(json.dumps(connector, indent=2))
        
        # Extract key info
        conn_id = connector.get('id') or connector.get('connector_id')
        conn_name = connector.get('name')
        conn_type = connector.get('connector_type_id') or connector.get('type')
        
        print(f"\n📋 Summary:")
        print(f"   ID: {conn_id}")
        print(f"   Name: {conn_name}")
        print(f"   Type: {conn_type}")
        
        print(f"\n💡 Try these connector-id formats in workflow:")
        print(f"   1. connector-id: \"{conn_id}\"")
        print(f"   2. connector-id: \".{conn_id}\"")
        print(f"   3. connector-id: \"{conn_name}\"")
    else:
        print("❌ Could not get connector details")
        print("\n💡 Try these formats:")
        print("   - connector-id: \"elastic-cloud-email\"")
        print("   - connector-id: \".elastic-cloud-email\"")
        print("   - Or check the connector name in Kibana UI")

if __name__ == "__main__":
    main()
