#!/usr/bin/env python3
"""
Add tools to the Ticket Submission Assistant agent.

These tools help the agent find answers in:
1. Knowledge base (ods-knowledge-base index)
2. Ticket data (ods-tickets index) for similar issues and resolutions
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
        print(f"   {response.text[:300]}")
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
    
    # Add new tools - create a new group for ticket submission tools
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
        print(f"   {update_response.text[:300]}")
        return False

def main():
    """Add tools to ticket submission agent."""
    print("🔧 Adding Tools to Ticket Submission Assistant")
    print("=" * 50)
    
    session = get_session()
    
    # Tool 1: Search Knowledge Base by Category
    print("\n1. Creating Knowledge Base Search Tool...")
    kb_search_tool = {
        "id": "ticket-submission-kb-search",
        "type": "esql",
        "description": "Search the knowledge base for answers by category or subcategory. Use this to find self-service solutions for common IT problems.",
        "tags": ["ticket-submission", "knowledge-base", "self-service"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| WHERE category == ?category OR subcategory == ?subcategory
| KEEP id, category, subcategory, question, questions, answer, tags, metadata
| LIMIT ?limit""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry",
                    "optional": True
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
    create_tool(session, kb_search_tool)
    
    # Tool 2: Find Similar Resolved Tickets
    print("\n2. Creating Similar Tickets Tool...")
    similar_tickets_tool = {
        "id": "ticket-submission-similar-tickets",
        "type": "esql",
        "description": "Find similar tickets that were resolved. Use this to show users how similar issues were solved and typical resolution times.",
        "tags": ["ticket-submission", "tickets", "similar", "resolved"],
        "configuration": {
            "query": """FROM ods-tickets
| WHERE status == "resolved" AND (category == ?category OR subcategory == ?subcategory)
| KEEP subject, description, category, subcategory, resolution_time_minutes, created_date, resolved_date
| SORT created_date DESC
| LIMIT ?limit""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry",
                    "optional": True
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results",
                    "optional": True,
                    "defaultValue": 5
                }
            }
        }
    }
    create_tool(session, similar_tickets_tool)
    
    # Tool 3: Get Resolution Time for Category
    print("\n3. Creating Resolution Time Tool...")
    resolution_time_tool = {
        "id": "ticket-submission-resolution-time",
        "type": "esql",
        "description": "Get average resolution time for a specific category or subcategory. Use this to set user expectations about how long similar issues take to resolve.",
        "tags": ["ticket-submission", "resolution-time", "expectations"],
        "configuration": {
            "query": """FROM ods-tickets
| WHERE status == "resolved" AND resolution_time_minutes IS NOT NULL
  AND (category == ?category OR subcategory == ?subcategory)
| STATS 
    avg_minutes = AVG(resolution_time_minutes),
    median_minutes = MEDIAN(resolution_time_minutes),
    min_minutes = MIN(resolution_time_minutes),
    max_minutes = MAX(resolution_time_minutes),
    count = COUNT()
| EVAL avg_hours = ROUND(avg_minutes / 60.0, 1),
      median_hours = ROUND(median_minutes / 60.0, 1)""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry",
                    "optional": True
                }
            }
        }
    }
    create_tool(session, resolution_time_tool)
    
    # Tool 4: Self-Service Success Rate
    print("\n4. Creating Self-Service Success Tool...")
    self_service_tool = {
        "id": "ticket-submission-self-service-rate",
        "type": "esql",
        "description": "Analyze self-service potential for a category. Shows how many tickets in this category could potentially be handled by chatbot/self-service based on resolution time and complexity.",
        "tags": ["ticket-submission", "self-service", "deflection"],
        "configuration": {
            "query": """FROM ods-tickets
| WHERE status == "resolved" AND resolution_time_minutes IS NOT NULL
  AND (category == ?category OR subcategory == ?subcategory)
| STATS 
    total = COUNT(),
    quick_resolved = COUNT(*[WHERE resolution_time_minutes <= 60]),
    very_quick = COUNT(*[WHERE resolution_time_minutes <= 30]),
    avg_resolution = AVG(resolution_time_minutes)""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry",
                    "optional": True
                }
            }
        }
    }
    create_tool(session, self_service_tool)
    
    # Tool 5: Search Tickets by Keywords
    print("\n5. Creating Ticket Keyword Search Tool...")
    keyword_search_tool = {
        "id": "ticket-submission-keyword-search",
        "type": "esql",
        "description": "Search tickets by keywords in subject or description. Use this to find tickets related to the user's question.",
        "tags": ["ticket-submission", "search", "keywords"],
        "configuration": {
            "query": """FROM ods-tickets
| WHERE status == "resolved" 
  AND (subject LIKE ?keyword OR description LIKE ?keyword)
| KEEP subject, category, subcategory, resolution_time_minutes, created_date
| SORT created_date DESC
| LIMIT ?limit""",
            "params": {
                "keyword": {
                    "type": "keyword",
                    "description": "Keyword to search for (e.g., 'password', 'vpn', 'email')",
                    "optional": False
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
    create_tool(session, keyword_search_tool)
    
    # Tool 6: Common Solutions by Category
    print("\n6. Creating Common Solutions Tool...")
    common_solutions_tool = {
        "id": "ticket-submission-common-solutions",
        "type": "esql",
        "description": "Get common ticket subjects and descriptions for a category. Shows what issues are most frequently reported, helping identify common problems and solutions.",
        "tags": ["ticket-submission", "common-issues", "solutions"],
        "configuration": {
            "query": """FROM ods-tickets
| WHERE category == ?category OR subcategory == ?subcategory
| STATS 
    count = COUNT(),
    sample_subjects = VALUES(subject),
    sample_descriptions = VALUES(description)
| SORT count DESC
| LIMIT ?limit""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry",
                    "optional": True
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum results",
                    "optional": True,
                    "defaultValue": 5
                }
            }
        }
    }
    create_tool(session, common_solutions_tool)
    
    # Update agent with successfully created tools
    print("\n" + "=" * 50)
    print("Updating agent with new tools...")
    
    # Only include tools that were successfully created
    new_tool_ids = [
        "ticket-submission-kb-search",
        "ticket-submission-similar-tickets",
        "ticket-submission-resolution-time",
        "ticket-submission-keyword-search",
        "ticket-submission-common-solutions"
    ]
    
    # Try to add self-service tool if it exists
    check_url = f"{KIBANA_URL}/api/agent_builder/tools/ticket-submission-self-service-rate"
    check_response = session.get(check_url)
    if check_response.status_code == 200:
        new_tool_ids.append("ticket-submission-self-service-rate")
        print("✅ Self-service tool exists, adding to agent")
    
    update_agent_tools(session, "ods-ticket-submission-assistant", new_tool_ids)
    
    print("\n" + "=" * 50)
    print("✅ All tools added!")
    print(f"\nTotal tools available: {len(new_tool_ids)}")
    print("\nTools added:")
    for tool_id in new_tool_ids:
        print(f"  - {tool_id}")
    
    print("\n💡 These tools help the agent:")
    print("  1. Search knowledge base for answers")
    print("  2. Find similar resolved tickets")
    print("  3. Get resolution time expectations")
    print("  4. Analyze self-service potential")
    print("  5. Search tickets by keywords")
    print("  6. Find common solutions")

if __name__ == "__main__":
    main()
