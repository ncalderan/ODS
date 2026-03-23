#!/usr/bin/env python3
"""
List available connectors in Kibana to find the email connector ID.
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

def list_connectors(session):
    """List all connectors."""
    endpoints = [
        "/api/actions/connectors",
        "/api/actions",
        "/internal/actions/connectors",
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            response = session.get(url)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                continue
            else:
                print(f"⚠️  {endpoint}: {response.status_code}")
        except Exception as e:
            continue
    
    return None

def main():
    print("🔍 Finding Email Connector...")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    session = get_session()
    
    connectors_data = list_connectors(session)
    
    if connectors_data:
        # Handle different response formats
        if isinstance(connectors_data, dict):
            connectors_list = connectors_data.get('data') or connectors_data.get('connectors') or connectors_data.get('items') or []
        elif isinstance(connectors_data, list):
            connectors_list = connectors_data
        else:
            connectors_list = []
        
        if connectors_list:
            print(f"✅ Found {len(connectors_list)} connector(s):\n")
            
            email_connectors = []
            for connector in connectors_list:
                connector_id = connector.get('id') or connector.get('connector_id')
                connector_type = connector.get('connector_type_id') or connector.get('type')
                name = connector.get('name') or connector_id
                
                print(f"  - {name}")
                print(f"    ID: {connector_id}")
                print(f"    Type: {connector_type}")
                
                if connector_type == 'email' or 'email' in name.lower() or 'smtp' in name.lower():
                    email_connectors.append(connector_id)
                print()
            
            if email_connectors:
                print(f"\n🎯 Email connector(s) found:")
                for conn_id in email_connectors:
                    print(f"   Use: connector-id: \"{conn_id}\"")
                print(f"\n💡 Update send-email-workflow.yaml with one of these IDs")
            else:
                print("\n⚠️  No email connector found")
                print("   Elastic Cloud SMTP connector ID is usually:")
                print("   - \".elastic-cloud-smtp\"")
                print("   - \"Elastic-Cloud-SMTP\"")
                print("   - Or check Stack Management → Connectors")
        else:
            print("⚠️  No connectors found")
            print("\n💡 Elastic Cloud SMTP connector ID is usually:")
            print("   - \".elastic-cloud-smtp\"")
            print("   - \"Elastic-Cloud-SMTP\"")
    else:
        print("❌ Could not list connectors")
        print("\n💡 Elastic Cloud SMTP connector ID is usually:")
        print("   - \".elastic-cloud-smtp\"")
        print("   - \"Elastic-Cloud-SMTP\"")
        print("   Check: Stack Management → Connectors")

if __name__ == "__main__":
    main()
