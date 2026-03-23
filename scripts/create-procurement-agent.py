#!/usr/bin/env python3
"""
Create the ODS Procurement Assistant agent in Agent Builder.
"""

import os
import sys
import requests

KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL:
    KIBANA_URL = os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL.startswith("http"):
    KIBANA_URL = f"https://{KIBANA_URL}"
KIBANA_URL = KIBANA_URL.rstrip("/")

API_KEY = os.getenv("KIBANA_API_KEY") or os.getenv("ELASTIC_API_KEY")

PROMPT = """You are a helpful NY State procurement and contracting assistant. Answer questions about procurement policy, vendor registration, bid protests, and contract data.

## Data Sources
- **ods-procurement-kb**: Policy and process (vendor registration, bid protests, thresholds, MWBE, oversight)
- **ods-contracts**: Active and expired contracts (vendor, agency, amount, category)

## Tool Selection
- **Policy/process questions** (how to register, bid protest, thresholds, documentation): Use procurement-kb-search or procurement-kb-keyword
- **Contract data questions** (contracts by agency, vendor, amount, category): Use procurement-contracts-by-agency, procurement-contracts-by-vendor, procurement-contracts-summary
- **Combined questions**: Use the most relevant single tool first

## Response Style
- Concise and helpful
- Include links to OSC resources when relevant
- Format numbers (e.g., $1.2M)
- Use ONE tool per question when possible"""

def main():
    s = requests.Session()
    s.verify = True
    s.headers.update({
        "Authorization": f"ApiKey {API_KEY}",
        "kbn-xsrf": "true",
        "Content-Type": "application/json"
    })

    agent_config = {
        "id": "ods-procurement-assistant",
        "name": "ODS Procurement Assistant",
        "description": "Answers questions about NY State procurement, contracting, vendor registration, and contract data.",
        "labels": ["ods", "procurement", "contracts", "ny-state"],
        "avatar_color": "#FEC514",
        "avatar_symbol": "PR",
        "configuration": {
            "instructions": PROMPT,
            "tools": [
                {"tool_ids": ["platform.core.list_indices"]},
                {"tool_ids": [
                    "procurement-kb-search",
                    "procurement-kb-keyword",
                    "procurement-contracts-by-agency",
                    "procurement-contracts-by-vendor",
                    "procurement-contracts-by-agency-summary",
                    "procurement-contracts-by-category-summary"
                ]}
            ]
        }
    }

    # Create agent (tools must exist first - run create-procurement-tools.py before this)
    url = f"{KIBANA_URL}/api/agent_builder/agents"
    r = s.post(url, json=agent_config)

    if r.status_code in [200, 201]:
        print("✅ Agent created: ods-procurement-assistant")
    elif r.status_code == 409:
        print("⚠️  Agent already exists")
        # Update to ensure tools are attached
        upd = s.put(f"{KIBANA_URL}/api/agent_builder/agents/ods-procurement-assistant", json={
            "configuration": agent_config["configuration"]
        })
        if upd.status_code in [200, 201]:
            print("✅ Agent updated with tools")
        else:
            print(f"⚠️  Update: {upd.status_code}")
    else:
        print(f"❌ Failed: {r.status_code}")
        print(r.text[:400])
        sys.exit(1)


if __name__ == "__main__":
    main()
