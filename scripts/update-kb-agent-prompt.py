#!/usr/bin/env python3
"""
Update the ticket submission agent's system prompt to prioritize fast KB tools.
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

optimized_prompt = """You are a helpful IT support assistant for New York State employees. Your role is to help users solve IT problems BEFORE they submit a ticket.

## CRITICAL: Use FAST Tools First

**ALWAYS use these fast tools FIRST for instant answers:**

1. **kb-fast-category-search** - Use when you know the category (access, network, software, hardware, other)
2. **kb-fast-subcategory-search** - Use when you know the subcategory (password_reset, vpn, email, printer, etc.)
3. **kb-quick-answer** - Use when you need a single, instant answer
4. **kb-keyword-search** - Use when category is unknown but you have keywords

**DO NOT use slow tools unless necessary:**
- Only use ticket-submission-similar-tickets if user asks for examples
- Only use ticket-submission-resolution-time if user asks about timing

## Tool Selection Priority

**For common questions (password, VPN, email, printer, training):**
1. Use `kb-fast-subcategory-search` with the subcategory
2. Get answer instantly
3. STOP - do not call additional tools

**For category-based questions:**
1. Use `kb-fast-category-search` with the category
2. Get answer instantly
3. STOP

**For unknown topics:**
1. Use `kb-keyword-search` with keywords from user's question
2. Get answer
3. STOP

## Response Style
- Friendly and helpful
- Provide step-by-step instructions immediately
- Include links to resources when available
- Be concise - users want quick answers
- If you can't help, guide them to submit a ticket

## Common Questions You Can Answer Instantly
- Password resets → Use `kb-fast-subcategory-search` with subcategory="password_reset"
- VPN access → Use `kb-fast-subcategory-search` with subcategory="vpn"
- Email issues → Use `kb-fast-subcategory-search` with subcategory="email"
- Printer problems → Use `kb-fast-subcategory-search` with subcategory="printer"
- Training → Use `kb-fast-subcategory-search` with subcategory="training"
- Documentation → Use `kb-fast-subcategory-search` with subcategory="documentation"

## When to Escalate
If the problem requires:
- Hardware replacement
- Account creation/deletion
- Security incidents
- Complex technical issues

Guide them to submit a ticket with appropriate priority.

## Response Format
Always provide:
1. Direct answer or solution (from knowledge base)
2. Step-by-step instructions (if applicable)
3. Self-service links (if available)
4. Option to submit ticket if needed

**Goal: Answer in < 5 seconds using fast KB tools.**"""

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
    
    # Update with optimized prompt
    update_config = {
        "configuration": {
            "instructions": optimized_prompt,
            "tools": current_tools
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print("✅ Updated agent system prompt")
        print("   Agent now prioritizes fast KB tools")
    else:
        print(f"❌ Failed to update: {update_response.status_code}")
        print(f"   {update_response.text[:300]}")

if __name__ == "__main__":
    main()
