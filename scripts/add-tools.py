#!/usr/bin/env python3
"""
Add additional tools to the ODS Analytics Assistant agent.

Adds:
1. Index discovery tool (ods-* pattern)
2. Specific ES|QL tools for common ticket queries
"""

import json
import os
import sys
import requests
from pathlib import Path

# Configuration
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

def create_tool(session, tool_config):
    """Create a tool via API."""
    url = f"{KIBANA_URL}/api/agent_builder/tools"
    response = session.post(url, json=tool_config)
    
    if response.status_code in [200, 201]:
        print(f"✅ Created tool: {tool_config['id']}")
        return True
    elif response.status_code == 409:
        print(f"⚠️  Tool already exists: {tool_config['id']}")
        return True
    else:
        print(f"❌ Failed to create {tool_config['id']}: {response.status_code}")
        print(f"   {response.text[:200]}")
        return False

def update_agent_tools(session, agent_id, new_tool_ids):
    """Update agent to include new tools."""
    # Get current agent config
    agent_url = f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}"
    get_response = session.get(agent_url)
    
    if get_response.status_code != 200:
        print(f"❌ Cannot get agent: {get_response.status_code}")
        return False
    
    agent = get_response.json()
    config = agent.get('configuration', {})
    current_tools = config.get('tools', [])
    
    # Add new tools to existing tool groups or create new group
    # Find the ES|QL tool group or create one
    esql_group = None
    for group in current_tools:
        tool_ids = group.get('tool_ids', [])
        if 'ods-tickets-esql-tool' in tool_ids:
            esql_group = group
            break
    
    if esql_group:
        # Add to existing ES|QL group
        esql_group['tool_ids'].extend(new_tool_ids)
        esql_group['tool_ids'] = list(set(esql_group['tool_ids']))  # Remove duplicates
    else:
        # Create new group for ES|QL tools
        current_tools.append({
            "tool_ids": new_tool_ids
        })
    
    # Update agent
    update_config = {
        "configuration": {
            "instructions": config.get('instructions', ''),
            "tools": current_tools
        }
    }
    
    update_response = session.put(agent_url, json=update_config)
    
    if update_response.status_code in [200, 201]:
        print(f"✅ Updated agent with new tools")
        return True
    else:
        print(f"❌ Failed to update agent: {update_response.status_code}")
        print(f"   {update_response.text[:200]}")
        return False

def main():
    """Add tools to agent."""
    print("🔧 Adding Tools to ODS Analytics Assistant")
    print("=" * 50)
    
    session = get_session()
    
    # Tool 1: Index Discovery Tool
    print("\n1. Creating Index Discovery Tool...")
    index_tool = {
        "id": "ods-index-discovery",
        "type": "esql",
        "description": "Discover and list ODS indices matching the ods-* pattern. Use this to identify available data sources in the ODS.",
        "tags": ["ods", "indices", "discovery"],
        "configuration": {
            "query": "SHOW indices FROM ods-*",
            "params": {}
        }
    }
    create_tool(session, index_tool)
    
    # Tool 2: Ticket Count Tool
    print("\n2. Creating Ticket Count Tool...")
    count_tool = {
        "id": "ods-ticket-count",
        "type": "esql",
        "description": "Get total count of tickets matching filters. Use for quick counts and statistics.",
        "tags": ["ods", "tickets", "count"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS total = COUNT(), open = COUNT(*[WHERE status == \"open\"]), resolved = COUNT(*[WHERE status == \"resolved\"])",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time (ISO format or relative like 'now-7d')",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time (ISO format or 'now')",
                    "optional": True,
                    "defaultValue": "now"
                }
            }
        }
    }
    create_tool(session, count_tool)
    
    # Tool 3: Tickets by Category Tool
    print("\n3. Creating Tickets by Category Tool...")
    category_tool = {
        "id": "ods-tickets-by-category",
        "type": "esql",
        "description": "Get ticket breakdown by category. Shows which types of issues are most common.",
        "tags": ["ods", "tickets", "category"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY category | SORT count DESC | LIMIT ?limit",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results",
                    "optional": True,
                    "defaultValue": 10
                }
            }
        }
    }
    create_tool(session, category_tool)
    
    # Tool 4: Tickets by Department Tool
    print("\n4. Creating Tickets by Department Tool...")
    dept_tool = {
        "id": "ods-tickets-by-department",
        "type": "esql",
        "description": "Get ticket breakdown by department. Shows which NY State departments submit the most tickets.",
        "tags": ["ods", "tickets", "department"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY department = requester.department | SORT count DESC | LIMIT ?limit",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results",
                    "optional": True,
                    "defaultValue": 15
                }
            }
        }
    }
    create_tool(session, dept_tool)
    
    # Tool 5: Resolution Time Analysis Tool
    print("\n5. Creating Resolution Time Analysis Tool...")
    resolution_tool = {
        "id": "ods-resolution-time-analysis",
        "type": "esql",
        "description": "Analyze resolution times for resolved tickets. Provides average, median, min, max by category or department.",
        "tags": ["ods", "tickets", "resolution", "sla"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE status == \"resolved\" AND created_date >= ?startTime AND created_date <= ?endTime | STATS avg_time = AVG(resolution_time_minutes), median_time = MEDIAN(resolution_time_minutes), min_time = MIN(resolution_time_minutes), max_time = MAX(resolution_time_minutes), count = COUNT() BY category | SORT avg_time DESC",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                }
            }
        }
    }
    create_tool(session, resolution_tool)
    
    # Tool 6: Tickets Over Time Tool
    print("\n6. Creating Tickets Over Time Tool...")
    time_tool = {
        "id": "ods-tickets-over-time",
        "type": "esql",
        "description": "Get ticket trends over time. Shows daily/hourly counts for trend analysis.",
        "tags": ["ods", "tickets", "trends", "time"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY bucket = DATE_TRUNC(?interval, created_date) | SORT bucket",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                },
                "interval": {
                    "type": "keyword",
                    "description": "Time interval: '1 day', '1 hour', '1 week'",
                    "optional": True,
                    "defaultValue": "1 day"
                }
            }
        }
    }
    create_tool(session, time_tool)
    
    # Tool 7: Priority Analysis Tool
    print("\n7. Creating Priority Analysis Tool...")
    priority_tool = {
        "id": "ods-priority-analysis",
        "type": "esql",
        "description": "Analyze tickets by priority level. Shows distribution and status breakdown by priority.",
        "tags": ["ods", "tickets", "priority"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY priority, status | SORT priority DESC, count DESC",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                }
            }
        }
    }
    create_tool(session, priority_tool)
    
    # Tool 8: SLA Breach Analysis Tool
    print("\n8. Creating SLA Breach Analysis Tool...")
    sla_tool = {
        "id": "ods-sla-breach-analysis",
        "type": "esql",
        "description": "Analyze SLA breaches. Shows which tickets breached SLA by priority and category.",
        "tags": ["ods", "tickets", "sla", "breach"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE sla_breach == true AND created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY priority, category | SORT count DESC",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time",
                    "optional": True,
                    "defaultValue": "now"
                }
            }
        }
    }
    create_tool(session, sla_tool)
    
    # Update agent with all new tools
    print("\n" + "=" * 50)
    print("Updating agent with new tools...")
    
    new_tool_ids = [
        "ods-index-discovery",
        "ods-ticket-count",
        "ods-tickets-by-category",
        "ods-tickets-by-department",
        "ods-resolution-time-analysis",
        "ods-tickets-over-time",
        "ods-priority-analysis",
        "ods-sla-breach-analysis"
    ]
    
    update_agent_tools(session, "ods-analytics-assistant", new_tool_ids)
    
    print("\n" + "=" * 50)
    print("✅ All tools added!")
    print(f"\nTotal tools available: {len(new_tool_ids) + 1} (including original ES|QL tool)")
    print("\nTools added:")
    for tool_id in new_tool_ids:
        print(f"  - {tool_id}")

if __name__ == "__main__":
    main()
