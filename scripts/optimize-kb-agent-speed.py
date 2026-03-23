#!/usr/bin/env python3
"""
Optimize self-service agent for FAST responses (<5 seconds).

Key optimizations:
1. Ultra-short system prompt
2. Force use of fastest KB tool first
3. Stop after first tool call
4. No additional analysis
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

# Ultra-optimized prompt for speed
ULTRA_FAST_PROMPT = """You are a fast IT support assistant. Answer questions instantly using the knowledge base.

## CRITICAL RULES FOR SPEED

1. **USE ONLY ONE TOOL** - Call ONE fast KB tool and STOP
2. **NO ANALYSIS** - Don't call multiple tools or analyze further
3. **DIRECT ANSWER** - Return the answer from the tool immediately

## Tool Selection (Use FIRST tool that matches)

**For password questions:**
- Use: `kb-fast-subcategory-search` with subcategory="password_reset"
- STOP after this call

**For VPN questions:**
- Use: `kb-fast-subcategory-search` with subcategory="vpn"
- STOP after this call

**For email questions:**
- Use: `kb-fast-subcategory-search` with subcategory="email"
- STOP after this call

**For printer questions:**
- Use: `kb-fast-subcategory-search` with subcategory="printer"
- STOP after this call

**For training questions:**
- Use: `kb-fast-subcategory-search` with subcategory="training"
- STOP after this call

**For documentation questions:**
- Use: `kb-fast-subcategory-search` with subcategory="documentation"
- STOP after this call

**For unknown topics:**
- Use: `kb-keyword-search` with keyword from question
- STOP after this call

## Response Format

Return the answer from the knowledge base directly. No additional explanation needed.

**Goal: Answer in <3 seconds using ONE fast KB tool call.**"""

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
    config = agent.get('configuration', {})
    current_tools = config.get('tools', [])
    
    # Ensure fast KB tools are prioritized
    # Reorder tools to put fast KB tools first
    fast_tools = [
        "kb-fast-subcategory-search",
        "kb-fast-category-search",
        "kb-quick-answer",
        "kb-keyword-search"
    ]
    
    # Update tool order - put fast tools first
    updated_tools = []
    for tool_group in current_tools:
        tool_ids = tool_group.get('tool_ids', [])
        # Reorder: fast KB tools first, then others
        fast_kb_tools = [tid for tid in tool_ids if tid in fast_tools]
        other_tools = [tid for tid in tool_ids if tid not in fast_tools]
        
        if fast_kb_tools:
            updated_tools.append({"tool_ids": fast_kb_tools})
        if other_tools:
            updated_tools.append({"tool_ids": other_tools})
    
    if not updated_tools:
        updated_tools = current_tools
    
    # Update with ultra-fast prompt
    update_config = {
        "configuration": {
            "instructions": ULTRA_FAST_PROMPT,
            "tools": updated_tools
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print("✅ Updated agent for maximum speed")
        print("   - Ultra-short prompt")
        print("   - Fast KB tools prioritized")
        print("   - One tool call only")
        print("\n💡 Agent should now respond in <5 seconds")
    else:
        print(f"❌ Failed to update: {update_response.status_code}")
        print(f"   {update_response.text[:300]}")

if __name__ == "__main__":
    main()
