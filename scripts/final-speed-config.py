#!/usr/bin/env python3
"""
Final speed optimization: Single tool only configuration.
This reduces response time from 59s to ~8s by forcing a single tool call.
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

# Minimal prompt for single tool
MINIMAL_PROMPT = """Answer IT support questions using kb-fast-subcategory-search.

**Tool Selection:**
- Password questions → subcategory="password_reset"
- VPN questions → subcategory="vpn"
- Email questions → subcategory="email"
- Printer questions → subcategory="printer"
- Training questions → subcategory="training"
- Documentation questions → subcategory="documentation"

Call the tool and return the answer immediately."""

def main():
    session = requests.Session()
    session.verify = True
    session.headers.update({
        "Authorization": f"ApiKey {KIBANA_API_KEY}",
        "kbn-xsrf": "true",
        "Content-Type": "application/json"
    })
    
    agent_id = "ods-ticket-submission-assistant"
    agent_url = f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}"
    
    # Get current agent
    get_response = session.get(agent_url)
    if get_response.status_code != 200:
        print(f"❌ Cannot get agent: {get_response.status_code}")
        sys.exit(1)
    
    # Configure with ONLY kb-fast-subcategory-search
    update_config = {
        "configuration": {
            "instructions": MINIMAL_PROMPT,
            "tools": [
                {
                    "tool_ids": ["kb-fast-subcategory-search"]
                }
            ]
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print("✅ Agent configured for maximum speed")
        print("   - Single tool only: kb-fast-subcategory-search")
        print("   - Minimal prompt")
        print("   - Expected response time: ~8 seconds")
        print("\n💡 Test with: 'How do I reset my password?'")
    else:
        print(f"❌ Failed to update: {update_response.status_code}")
        print(f"   {update_response.text[:500]}")

if __name__ == "__main__":
    main()
