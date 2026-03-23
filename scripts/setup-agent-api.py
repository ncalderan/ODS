#!/usr/bin/env python3
"""
Setup Agent Builder agent for ODS demo using the official Kibana API.

Uses the Agent Builder API endpoints:
- /api/agent_builder/tools - Create ES|QL tools
- /api/agent_builder/agents - Create agents

Reference: https://www.elastic.co/docs/explore-analyze/ai-features/agent-builder/kibana-api
"""

import json
import os
import sys
import requests
from pathlib import Path

# Configuration
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent

# Get Kibana connection from environment
KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL:
    ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT", "")
    if ES_ENDPOINT:
        KIBANA_URL = ES_ENDPOINT.replace(".es.", ".kb.")
    else:
        print("❌ KIBANA_URL or ELASTIC_ENDPOINT not set")
        sys.exit(1)

# Ensure https
if not KIBANA_URL.startswith("http"):
    KIBANA_URL = f"https://{KIBANA_URL}"
KIBANA_URL = KIBANA_URL.rstrip("/")

# Auth
KIBANA_API_KEY = os.getenv("KIBANA_API_KEY") or os.getenv("ELASTIC_API_KEY")
KIBANA_USERNAME = os.getenv("KIBANA_USERNAME", "elastic")
KIBANA_PASSWORD = os.getenv("KIBANA_PASSWORD", "")

# Verify certs
VERIFY_CERTS = os.getenv("KIBANA_VERIFY_CERTS", "true").lower() == "true"

def get_session():
    """Create requests session with auth."""
    session = requests.Session()
    session.verify = VERIFY_CERTS
    
    if KIBANA_API_KEY:
        session.headers.update({
            "Authorization": f"ApiKey {KIBANA_API_KEY}",
            "kbn-xsrf": "true",
            "Content-Type": "application/json"
        })
    else:
        session.auth = (KIBANA_USERNAME, KIBANA_PASSWORD)
        session.headers.update({
            "kbn-xsrf": "true",
            "Content-Type": "application/json"
        })
    
    return session

def test_connection(session):
    """Test Kibana connection."""
    try:
        response = session.get(f"{KIBANA_URL}/api/status")
        if response.status_code == 200:
            info = response.json()
            print(f"✅ Connected to Kibana")
            print(f"   Version: {info.get('version', {}).get('number', 'unknown')}")
            return True
        else:
            print(f"❌ Connection failed: {response.status_code}")
            print(f"   Response: {response.text[:200]}")
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def load_system_prompt():
    """Load system prompt from file."""
    prompt_file = PROJECT_ROOT / "agent-builder" / "system-prompt.md"
    if prompt_file.exists():
        with open(prompt_file, 'r') as f:
            content = f.read()
            # Extract main content, skip markdown headers
            lines = content.split('\n')
            prompt_lines = []
            for line in lines:
                # Skip markdown headers but keep content
                if not line.startswith('#') or line.startswith('##'):
                    prompt_lines.append(line)
            return '\n'.join(prompt_lines).strip()
    
    # Fallback
    return """You are an AI assistant for the New York State Operational Data Store (ODS). 
Your role is to help users query and analyze operational data to gain insights about IT service tickets.

You have access to IT Service Tickets data including categories, priorities, status, resolution times, departments, and more.
You can use ES|QL queries and analytics tools to answer questions.

Always provide accurate counts, cite sources, and offer insights. Use ES|QL queries for complex aggregations and analysis."""

def create_esql_tool(session):
    """Create ES|QL tool for querying tickets."""
    print("\n🔧 Creating ES|QL Tool...")
    
    tool_config = {
        "id": "ods-tickets-esql-tool",
        "type": "esql",
        "description": "Execute ES|QL queries against the ods-tickets index. Use this for complex queries, aggregations, filtering, and time-based analysis.",
        "tags": ["ods", "tickets", "analytics"],
        "configuration": {
            "query": "FROM ods-tickets | WHERE created_date >= ?startTime AND created_date <= ?endTime | STATS count = COUNT() BY category | SORT count DESC | LIMIT ?limit",
            "params": {
                "startTime": {
                    "type": "date",
                    "description": "Start time for the query in ISO format (e.g., '2026-02-01T00:00:00Z') or relative (e.g., 'now-7d')",
                    "optional": True,
                    "defaultValue": "now-30d"
                },
                "endTime": {
                    "type": "date",
                    "description": "End time for the query in ISO format or 'now'",
                    "optional": True,
                    "defaultValue": "now"
                },
                "limit": {
                    "type": "integer",
                    "description": "Maximum number of results to return",
                    "optional": True,
                    "defaultValue": 20
                }
            }
        }
    }
    
    try:
        url = f"{KIBANA_URL}/api/agent_builder/tools"
        response = session.post(url, json=tool_config)
        
        if response.status_code in [200, 201]:
            tool_data = response.json()
            tool_id = tool_data.get("id") or tool_config["id"]
            print(f"✅ ES|QL tool created: {tool_id}")
            return tool_id
        elif response.status_code == 409:
            print(f"⚠️  Tool already exists, using existing tool")
            return tool_config["id"]
        else:
            print(f"⚠️  Could not create tool: {response.status_code}")
            print(f"   Response: {response.text[:500]}")
            return None
    except Exception as e:
        print(f"⚠️  Error creating tool: {e}")
        return None

def create_agent(session, tool_id=None):
    """Create agent with configuration."""
    print("\n🤖 Creating Agent...")
    
    system_prompt = load_system_prompt()
    
    # Build tools array
    tools_config = []
    
    # Add platform core tools for knowledge base search
    platform_tools = [
        "platform.core.search",
        "platform.core.list_indices"
    ]
    
    if platform_tools:
        tools_config.append({
            "tool_ids": platform_tools
        })
    
    # Add custom ES|QL tool if created
    if tool_id:
        tools_config.append({
            "tool_ids": [tool_id]
        })
    
    agent_config = {
        "id": "ods-analytics-assistant",
        "name": "ODS Analytics Assistant",
        "description": "AI assistant for querying and analyzing New York State Operational Data Store - IT Service Tickets",
        "labels": ["ods", "tickets", "analytics", "new-york-state"],
        "avatar_color": "#0B64DD",  # Elastic blue
        "avatar_symbol": "ODS",
        "configuration": {
            "instructions": system_prompt,
            "tools": tools_config
        }
    }
    
    try:
        url = f"{KIBANA_URL}/api/agent_builder/agents"
        response = session.post(url, json=agent_config)
        
        if response.status_code in [200, 201]:
            agent_data = response.json()
            agent_id = agent_data.get("id") or agent_config["id"]
            print(f"✅ Agent created: {agent_id}")
            print(f"   Name: {agent_data.get('name', agent_config['name'])}")
            return agent_id
        elif response.status_code == 409:
            print(f"⚠️  Agent already exists")
            # Try to get existing agent
            get_url = f"{url}/{agent_config['id']}"
            get_response = session.get(get_url)
            if get_response.status_code == 200:
                agent_data = get_response.json()
                agent_id = agent_data.get("id")
                print(f"✅ Using existing agent: {agent_id}")
                return agent_id
            return agent_config["id"]
        else:
            print(f"⚠️  Could not create agent: {response.status_code}")
            print(f"   Response: {response.text[:500]}")
            return None
    except Exception as e:
        print(f"⚠️  Error creating agent: {e}")
        return None

def main():
    """Main setup function."""
    print("🚀 Setting up Agent Builder for ODS Demo")
    print("=" * 50)
    print(f"\nKibana URL: {KIBANA_URL}")
    print(f"Using API: /api/agent_builder/*")
    
    session = get_session()
    
    # Test connection
    if not test_connection(session):
        print("\n❌ Cannot connect to Kibana")
        print("\nPlease set:")
        print("  export KIBANA_URL='https://your-kibana:5601'")
        print("  export KIBANA_API_KEY='your-api-key'")
        print("  OR")
        print("  export ELASTIC_ENDPOINT='https://your-cluster.es.region.aws.elastic-cloud.com'")
        print("  export ELASTIC_API_KEY='your-api-key'")
        sys.exit(1)
    
    # Create ES|QL tool
    tool_id = create_esql_tool(session)
    
    # Create agent
    agent_id = create_agent(session, tool_id)
    
    print("\n" + "=" * 50)
    if agent_id:
        print("✅ Setup complete!")
        print(f"\nAgent ID: {agent_id}")
        print(f"\nNext steps:")
        print(f"  1. Open Kibana: {KIBANA_URL}")
        print(f"  2. Go to: Machine Learning → Agent Builder")
        print(f"  3. Find agent: 'ODS Analytics Assistant'")
        print(f"  4. Test with queries like:")
        print(f"     - 'What tickets were submitted in the last week?'")
        print(f"     - 'What are the most common IT issues?'")
        print(f"     - 'Show me tickets from the DMV department'")
        print(f"\nNote: Knowledge base setup may need to be done in UI:")
        print(f"  - Go to Agent Builder → Knowledge Bases")
        print(f"  - Create knowledge base with 'ods-tickets' index")
        print(f"  - Attach to agent")
    else:
        print("⚠️  Setup incomplete")
        print("\nPlease check errors above and try again")
        print("Or follow manual setup: agent-builder/QUICK_SETUP.md")

if __name__ == "__main__":
    main()
