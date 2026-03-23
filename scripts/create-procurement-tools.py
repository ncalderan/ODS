#!/usr/bin/env python3
"""
Create ES|QL tools for the ODS Procurement Assistant agent.
"""

import os
import sys
import requests

KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL.startswith("http"):
    KIBANA_URL = f"https://{KIBANA_URL}"
KIBANA_URL = KIBANA_URL.rstrip("/")
API_KEY = os.getenv("KIBANA_API_KEY") or os.getenv("ELASTIC_API_KEY")


def session():
    s = requests.Session()
    s.verify = True
    s.headers.update({"Authorization": f"ApiKey {API_KEY}", "kbn-xsrf": "true", "Content-Type": "application/json"})
    return s


def create_tool(s, tool):
    r = s.post(f"{KIBANA_URL}/api/agent_builder/tools", json=tool)
    if r.status_code in [200, 201]:
        print(f"  ✅ {tool['id']}")
        return True
    if r.status_code == 409:
        print(f"  ⚠️  {tool['id']} (exists)")
        return True
    print(f"  ❌ {tool['id']}: {r.status_code} {r.text[:150]}")
    return False


def update_agent_tools(s, agent_id, tool_ids):
    r = s.get(f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}")
    if r.status_code != 200:
        print(f"❌ Cannot get agent: {r.status_code}")
        return False
    cfg = r.json().get("configuration", {})
    tools = cfg.get("tools", [])
    tools.append({"tool_ids": tool_ids})
    r2 = s.put(f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}", json={"configuration": {"instructions": cfg.get("instructions", ""), "tools": tools}})
    if r2.status_code in [200, 201]:
        print("  ✅ Agent tools updated")
        return True
    print(f"  ❌ Update failed: {r2.status_code}")
    return False


def main():
    s = session()
    print("Creating procurement tools...")

    tools = [
        {
            "id": "procurement-kb-search",
            "type": "esql",
            "description": "Search procurement policy KB by category or subcategory. Use for: vendor registration, bid protest, thresholds, oversight, MWBE.",
            "tags": ["procurement", "kb", "policy"],
            "configuration": {
                "query": """FROM ods-procurement-kb
| WHERE category == ?category OR subcategory == ?subcategory
| KEEP id, category, subcategory, question, answer, tags
| LIMIT 5""",
                "params": {
                    "category": {"type": "keyword", "description": "Category", "optional": True},
                    "subcategory": {"type": "keyword", "description": "Subcategory: vendor_registration, bid_protest, thresholds, oversight, mwbe, etc.", "optional": True}
                }
            }
        },
        {
            "id": "procurement-kb-keyword",
            "type": "esql",
            "description": "Search procurement KB by keyword in question or answer. Use when category is unknown.",
            "tags": ["procurement", "kb", "search"],
            "configuration": {
                "query": """FROM ods-procurement-kb
| WHERE question LIKE ?keyword OR answer LIKE ?keyword
| KEEP id, category, subcategory, question, answer
| LIMIT 5""",
                "params": {"keyword": {"type": "keyword", "description": "Keyword to search", "optional": False}}
            }
        },
        {
            "id": "procurement-contracts-by-agency",
            "type": "esql",
            "description": "Get contracts by agency. Returns vendor, amount, category, status.",
            "tags": ["procurement", "contracts", "agency"],
            "configuration": {
                "query": """FROM ods-contracts
| WHERE agency == ?agency
| KEEP contract_number, vendor_name, agency, contract_amount, contract_category, status, start_date, end_date
| SORT contract_amount DESC
| LIMIT 20""",
                "params": {"agency": {"type": "keyword", "description": "Agency name", "optional": False}}
            }
        },
        {
            "id": "procurement-contracts-by-vendor",
            "type": "esql",
            "description": "Get contracts by vendor name (partial match).",
            "tags": ["procurement", "contracts", "vendor"],
            "configuration": {
                "query": """FROM ods-contracts
| WHERE vendor_name LIKE ?vendor
| KEEP contract_number, vendor_name, agency, contract_amount, contract_category, status
| SORT contract_amount DESC
| LIMIT 20""",
                "params": {"vendor": {"type": "keyword", "description": "Vendor name or partial", "optional": False}}
            }
        },
        {
            "id": "procurement-contracts-by-agency-summary",
            "type": "esql",
            "description": "Get contract summary by agency: count and total value per agency. Use for 'contracts by agency' or 'which agencies have most contracts'.",
            "tags": ["procurement", "contracts", "summary"],
            "configuration": {
                "query": """FROM ods-contracts
| WHERE status == ?status
| STATS count = COUNT(), total = SUM(contract_amount) BY agency
| SORT total DESC
| LIMIT 15""",
                "params": {
                    "status": {"type": "keyword", "description": "active or expired", "optional": True, "defaultValue": "active"}
                }
            }
        },
        {
            "id": "procurement-contracts-by-category-summary",
            "type": "esql",
            "description": "Get contract summary by category: count and total value per contract category.",
            "tags": ["procurement", "contracts", "summary"],
            "configuration": {
                "query": """FROM ods-contracts
| WHERE status == ?status
| STATS count = COUNT(), total = SUM(contract_amount) BY contract_category
| SORT total DESC
| LIMIT 15""",
                "params": {
                    "status": {"type": "keyword", "description": "active or expired", "optional": True, "defaultValue": "active"}
                }
            }
        },
    ]

    for t in tools:
        create_tool(s, t)

    print("\nUpdating agent...")
    update_agent_tools(s, "ods-procurement-assistant", [t["id"] for t in tools])

    print("\n✅ Done. Agent: ods-procurement-assistant")


if __name__ == "__main__":
    main()
