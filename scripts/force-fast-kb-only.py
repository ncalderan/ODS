#!/usr/bin/env python3
"""
Force agent to use ONLY fast KB tools - remove all slow tools.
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

# Ultra-minimal prompt - ONE tool only
MINIMAL_PROMPT = """Answer IT support questions using ONLY the fast KB search tools.

**RULES:**
1. Call EXACTLY ONE tool
2. Return the answer immediately
3. NO additional analysis

**Tool Selection:**
- Password questions → `kb-fast-subcategory-search` with subcategory="password_reset"
- VPN questions → `kb-fast-subcategory-search` with subcategory="vpn"
- Email questions → `kb-fast-subcategory-search` with subcategory="email"
- Printer questions → `kb-fast-subcategory-search` with subcategory="printer"
- Other → `kb-keyword-search` with keyword from question

**STOP after ONE tool call. Return answer directly.**"""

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
    
    agent = get_response.json()
    
    # ONLY fast KB tools - remove all others
    fast_kb_tools_only = [
        {
            "tool_ids": [
                "kb-fast-subcategory-search",
                "kb-fast-category-search",
                "kb-quick-answer",
                "kb-keyword-search"
            ]
        }
    ]
    
    # Update with minimal prompt and ONLY fast tools
    update_config = {
        "configuration": {
            "instructions": MINIMAL_PROMPT,
            "tools": fast_kb_tools_only
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print("✅ Agent optimized for speed")
        print("   - Removed ALL slow tools (platform.core.*, ticket-submission-*)")
        print("   - Only fast KB tools enabled")
        print("   - Ultra-minimal prompt")
        print("\n💡 Agent will now use ONLY fast KB tools")
    else:
        print(f"❌ Failed to update: {update_response.status_code}")
        print(f"   {update_response.text[:500]}")

if __name__ == "__main__":
    main()
