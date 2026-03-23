#!/usr/bin/env python3
"""
Setup Agent Builder agent for ODS demo using Kibana API.

This script:
- Creates knowledge base with ods-tickets index
- Creates agent with system prompt and tools
- Configures ES|QL tool for queries
"""

import json
import os
import sys
import requests
from pathlib import Path
from urllib.parse import urljoin

# Configuration
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent

# Get Kibana connection from environment
KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL:
    # Try to construct from Elastic endpoint
    ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT", "")
    if ES_ENDPOINT:
        KIBANA_URL = ES_ENDPOINT.replace(".es.", ".kb.")
    else:
        print("❌ KIBANA_URL or ELASTIC_ENDPOINT not set")
        sys.exit(1)

# Ensure https and no port (Kibana uses default 443)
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
            "kbn-xsrf": "true"
        })
    else:
        session.auth = (KIBANA_USERNAME, KIBANA_PASSWORD)
        session.headers.update({"kbn-xsrf": "true"})
    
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
            return False
    except Exception as e:
        print(f"❌ Connection error: {e}")
        return False

def create_knowledge_base(session):
    """Create knowledge base for ods-tickets."""
    print("\n📚 Creating Knowledge Base...")
    
    kb_config = {
        "name": "ODS Tickets Knowledge Base",
        "description": "Knowledge base for IT service tickets in the ODS",
        "index": "ods-tickets",
        "retrieval": {
            "type": "hybrid",
            "top_n": 10,
            "similarity_threshold": 0.7
        }
    }
    
    # Try to create knowledge base
    # Note: API endpoint may vary by Kibana version
    endpoints = [
        "/api/ml/knowledge_base",
        "/internal/ml/knowledge_base",
        "/api/ent/search/knowledge_base"
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            response = session.post(url, json=kb_config)
            
            if response.status_code in [200, 201]:
                kb_data = response.json()
                kb_id = kb_data.get("id") or kb_data.get("knowledge_base_id") or "ods-tickets-kb"
                print(f"✅ Knowledge base created: {kb_id}")
                return kb_id
            elif response.status_code == 409:
                print(f"⚠️  Knowledge base already exists")
                # Try to get existing
                get_url = f"{url}/{kb_config['name']}"
                get_response = session.get(get_url)
                if get_response.status_code == 200:
                    kb_data = get_response.json()
                    kb_id = kb_data.get("id") or kb_data.get("knowledge_base_id") or "ods-tickets-kb"
                    print(f"✅ Using existing knowledge base: {kb_id}")
                    return kb_id
        except Exception as e:
            continue
    
    print("⚠️  Could not create knowledge base via API")
    print("   You may need to create it manually in Kibana UI")
    print("   Go to: Machine Learning → Agent Builder → Knowledge Bases")
    return None

def load_system_prompt():
    """Load system prompt from file."""
    prompt_file = PROJECT_ROOT / "agent-builder" / "system-prompt.md"
    if prompt_file.exists():
        with open(prompt_file, 'r') as f:
            content = f.read()
            # Extract the main prompt (skip markdown headers)
            lines = content.split('\n')
            prompt_lines = []
            skip_headers = True
            for line in lines:
                if line.startswith('##') and 'Your Capabilities' in line:
                    skip_headers = False
                if not skip_headers and not line.startswith('#'):
                    prompt_lines.append(line)
            return '\n'.join(prompt_lines).strip()
    
    # Fallback to simplified prompt
    return """You are an AI assistant for the New York State Operational Data Store (ODS). 
Your role is to help users query and analyze operational data to gain insights about IT service tickets.

You have access to IT Service Tickets data including categories, priorities, status, resolution times, departments, and more.
You can use ES|QL queries and analytics tools to answer questions.

Always provide accurate counts, cite sources, and offer insights. Use ES|QL queries for complex aggregations and analysis."""

def create_agent(session, kb_id=None):
    """Create agent with configuration."""
    print("\n🤖 Creating Agent...")
    
    system_prompt = load_system_prompt()
    
    agent_config = {
        "name": "ODS Analytics Assistant",
        "description": "AI assistant for querying and analyzing IT service tickets",
        "system_prompt": system_prompt,
        "model": {
            "connector_id": "bedrock-connector",  # May need to be updated
            "model": "anthropic.claude-3-5-sonnet-20241022-v2:0"
        },
        "knowledge_base_ids": [kb_id] if kb_id else [],
        "tools": [
            {
                "type": "esql",
                "name": "query_tickets_esql",
                "description": "Execute ES|QL queries against the ods-tickets index",
                "index": "ods-tickets"
            }
        ],
        "settings": {
            "temperature": 0.2,
            "max_tokens": 2000
        }
    }
    
    # Try different API endpoints
    endpoints = [
        "/api/ml/agents",
        "/internal/ml/agents",
        "/api/ent/search/agents"
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            response = session.post(url, json=agent_config)
            
            if response.status_code in [200, 201]:
                agent_data = response.json()
                agent_id = agent_data.get("id") or agent_data.get("agent_id")
                print(f"✅ Agent created: {agent_id}")
                return agent_id
            elif response.status_code == 409:
                print(f"⚠️  Agent already exists")
                return None
        except Exception as e:
            continue
    
    print("⚠️  Could not create agent via API")
    print("   Agent Builder API may require UI setup")
    print("   Please create manually using agent-builder/AGENT_SETUP.md")
    return None

def main():
    """Main setup function."""
    print("🚀 Setting up Agent Builder for ODS Demo")
    print("=" * 50)
    print(f"\nKibana URL: {KIBANA_URL}")
    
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
    
    # Create knowledge base
    kb_id = create_knowledge_base(session)
    
    # Create agent
    agent_id = create_agent(session, kb_id)
    
    print("\n" + "=" * 50)
    if agent_id or kb_id:
        print("✅ Setup complete!")
        print("\nNext steps:")
        print("  1. Open Kibana: Machine Learning → Agent Builder")
        if not agent_id:
            print("  2. Create agent manually using:")
            print("     - System prompt from: agent-builder/system-prompt.md")
            print("     - Config reference: agent-builder/agent-config.json")
        else:
            print("  2. Test the agent with sample queries")
        print("  3. See agent-builder/AGENT_SETUP.md for details")
    else:
        print("⚠️  Manual setup required")
        print("\nPlease follow: agent-builder/AGENT_SETUP.md")
        print("\nThe API endpoints may vary by Kibana version.")
        print("You can create the agent manually in the Kibana UI.")

if __name__ == "__main__":
    main()
