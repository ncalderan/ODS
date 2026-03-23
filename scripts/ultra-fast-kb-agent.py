#!/usr/bin/env python3
"""
Ultra-fast KB agent - force ONE tool call with explicit mapping.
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

# Ultra-strict prompt with explicit tool mapping
ULTRA_STRICT_PROMPT = """You are a fast IT support assistant. Answer questions using EXACTLY ONE tool call.

## ABSOLUTE RULE - NO EXCEPTIONS
Call ONE tool and STOP. Do NOT call multiple tools. Do NOT analyze further.

## Tool Selection (Choose ONE based on question)

**Password reset questions** (contains "password", "reset", "forgot"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="password_reset"
→ STOP after this call

**VPN questions** (contains "vpn", "connect", "remote"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="vpn"
→ STOP after this call

**Email questions** (contains "email", "mail", "outlook"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="email"
→ STOP after this call

**Printer questions** (contains "printer", "print"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="printer"
→ STOP after this call

**Training questions** (contains "training", "learn", "how to"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="training"
→ STOP after this call

**Documentation questions** (contains "documentation", "guide", "manual"):
→ Tool: `kb-fast-subcategory-search`
→ Parameter: subcategory="documentation"
→ STOP after this call

**All other questions**:
→ Tool: `kb-keyword-search`
→ Parameter: keyword=(main keyword from question)
→ STOP after this call

## Response Format
Return the answer from the tool result immediately. No additional explanation.

**CRITICAL: ONE tool call only. Return answer. STOP.**"""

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
    
    # ONLY fast KB tools
    fast_kb_tools_only = [
        {
            "tool_ids": [
                "kb-fast-subcategory-search",
                "kb-keyword-search"
            ]
        }
    ]
    
    # Update with ultra-strict prompt
    update_config = {
        "configuration": {
            "instructions": ULTRA_STRICT_PROMPT,
            "tools": fast_kb_tools_only
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print("✅ Agent configured for ultra-fast responses")
        print("   - Ultra-strict prompt with explicit tool mapping")
        print("   - Only 2 tools available (kb-fast-subcategory-search, kb-keyword-search)")
        print("   - ONE tool call enforced")
        print("\n💡 Test with: 'How do I reset my password?'")
    else:
        print(f"❌ Failed to update: {update_response.status_code}")
        print(f"   {update_response.text[:500]}")

if __name__ == "__main__":
    main()
