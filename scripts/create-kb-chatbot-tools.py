#!/usr/bin/env python3
"""
Create optimized tools for knowledge base chatbot to speed up responses.

Focus: Fast, direct access to knowledge base content.
"""

import json
import os
import sys
import requests
import time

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

def test_tool_performance(session, tool_id, test_query, agent_id):
    """Test tool performance by making a query."""
    print(f"\n🧪 Testing {tool_id}...")
    
    start_time = time.time()
    
    # Query agent with test question
    url = f"{KIBANA_URL}/api/agent_builder/converse"
    payload = {
        "input": test_query,
        "agent_id": agent_id
    }
    
    try:
        response = session.post(url, json=payload, timeout=30)
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', '')[:100]
            print(f"   ✅ Response time: {elapsed_time:.2f}s")
            print(f"   📝 Response preview: {response_text}...")
            return elapsed_time
        else:
            print(f"   ❌ Error: {response.status_code}")
            print(f"   {response.text[:200]}")
            return None
    except Exception as e:
        elapsed_time = time.time() - start_time
        print(f"   ❌ Exception: {e}")
        return None

def update_agent_tools(session, agent_id, new_tool_ids):
    """Update agent to include new tools."""
    agent_url = f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}"
    get_response = session.get(agent_url)
    
    if get_response.status_code != 200:
        print(f"❌ Cannot get agent: {get_response.status_code}")
        return False
    
    agent = get_response.json()
    config = agent.get('configuration', {})
    current_tools = config.get('tools', [])
    
    # Add new tools
    current_tools.append({
        "tool_ids": new_tool_ids
    })
    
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
    """Create optimized tools for knowledge base chatbot."""
    print("🚀 Creating Optimized Knowledge Base Chatbot Tools")
    print("=" * 60)
    
    session = get_session()
    agent_id = "ods-ticket-submission-assistant"
    
    # Tool 1: Fast KB Search by Category (Optimized)
    print("\n1. Creating Fast KB Category Search Tool...")
    fast_category_tool = {
        "id": "kb-fast-category-search",
        "type": "esql",
        "description": "FAST: Search knowledge base by category. Use this FIRST for category-based questions (password, VPN, email, printer, etc.). Returns instant answers.",
        "tags": ["kb", "fast", "category", "self-service"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| WHERE category == ?category
| KEEP id, category, subcategory, question, answer, metadata
| LIMIT 1""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category: access, network, software, hardware, other",
                    "optional": False
                }
            }
        }
    }
    create_tool(session, fast_category_tool)
    
    # Tool 2: Fast KB Search by Subcategory (Optimized)
    print("\n2. Creating Fast KB Subcategory Search Tool...")
    fast_subcategory_tool = {
        "id": "kb-fast-subcategory-search",
        "type": "esql",
        "description": "FAST: Search knowledge base by subcategory. Use this for specific issues (password_reset, vpn, email, printer, training, etc.). Returns instant answers.",
        "tags": ["kb", "fast", "subcategory", "self-service"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| WHERE subcategory == ?subcategory
| KEEP id, category, subcategory, question, answer, metadata
| LIMIT 1""",
            "params": {
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory: password_reset, vpn, email, printer, training, documentation, general_inquiry, account_unlock, mfa_setup, wifi, etc.",
                    "optional": False
                }
            }
        }
    }
    create_tool(session, fast_subcategory_tool)
    
    # Tool 3: KB Quick Answer (Single Result)
    print("\n3. Creating KB Quick Answer Tool...")
    quick_answer_tool = {
        "id": "kb-quick-answer",
        "type": "esql",
        "description": "FASTEST: Get single answer from knowledge base. Use when you know the exact category/subcategory. Returns one result immediately.",
        "tags": ["kb", "fastest", "quick", "single-result"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| WHERE (category == ?category OR subcategory == ?subcategory)
| KEEP question, answer, metadata
| LIMIT 1""",
            "params": {
                "category": {
                    "type": "keyword",
                    "description": "Category filter",
                    "optional": True
                },
                "subcategory": {
                    "type": "keyword",
                    "description": "Subcategory filter",
                    "optional": True
                }
            }
        }
    }
    create_tool(session, quick_answer_tool)
    
    # Tool 4: KB List All Categories
    print("\n4. Creating KB Categories List Tool...")
    categories_tool = {
        "id": "kb-list-categories",
        "type": "esql",
        "description": "List all available knowledge base categories. Use to discover what topics are covered.",
        "tags": ["kb", "discovery", "categories"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| STATS count = COUNT() BY category, subcategory
| SORT category, subcategory""",
            "params": {}
        }
    }
    create_tool(session, categories_tool)
    
    # Tool 5: KB Search by Keyword (Optimized)
    print("\n5. Creating KB Keyword Search Tool...")
    keyword_search_tool = {
        "id": "kb-keyword-search",
        "type": "esql",
        "description": "Search knowledge base by keyword in question or answer. Use when category is unknown.",
        "tags": ["kb", "search", "keyword"],
        "configuration": {
            "query": """FROM ods-knowledge-base
| WHERE question LIKE ?keyword OR answer LIKE ?keyword
| KEEP id, category, subcategory, question, answer
| LIMIT 3""",
            "params": {
                "keyword": {
                    "type": "keyword",
                    "description": "Keyword to search for",
                    "optional": False
                }
            }
        }
    }
    create_tool(session, keyword_search_tool)
    
    # Update agent with new tools
    print("\n" + "=" * 60)
    print("Updating agent with optimized tools...")
    
    new_tool_ids = [
        "kb-fast-category-search",
        "kb-fast-subcategory-search",
        "kb-quick-answer",
        "kb-list-categories",
        "kb-keyword-search"
    ]
    
    update_agent_tools(session, agent_id, new_tool_ids)
    
    # Test performance
    print("\n" + "=" * 60)
    print("🧪 Testing Tool Performance")
    print("=" * 60)
    
    test_cases = [
        ("How do I reset my password?", "password reset"),
        ("How do I connect to VPN?", "VPN connection"),
        ("My email isn't working", "email issue"),
        ("Printer not working", "printer problem"),
    ]
    
    results = []
    for question, description in test_cases:
        print(f"\n📋 Test: {description}")
        elapsed = test_tool_performance(session, "kb-fast-category-search", question, agent_id)
        if elapsed:
            results.append((description, elapsed))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Performance Summary")
    print("=" * 60)
    if results:
        avg_time = sum(t for _, t in results) / len(results)
        print(f"\nAverage response time: {avg_time:.2f}s")
        print(f"Fastest: {min(t for _, t in results):.2f}s")
        print(f"Slowest: {max(t for _, t in results):.2f}s")
        print("\nIndividual results:")
        for desc, time_taken in results:
            print(f"  - {desc}: {time_taken:.2f}s")
    else:
        print("⚠️  No successful tests")
    
    print("\n✅ Tool creation and testing complete!")
    print(f"\nTools created: {len(new_tool_ids)}")
    print("Agent: ods-ticket-submission-assistant")

if __name__ == "__main__":
    main()
