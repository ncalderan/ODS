#!/usr/bin/env python3
"""
Add workflow as a tool to the knowledge base agent (ods-ticket-submission-assistant).

This allows the agent to execute the email workflow when users ask about password resets.
"""

import os
import sys
import requests
from requests.auth import HTTPBasicAuth
from urllib3.exceptions import InsecureRequestWarning

# Suppress SSL warnings for self-signed certs
requests.packages.urllib3.disable_warnings(InsecureRequestWarning)

# Configuration
KIBANA_URL = os.getenv('KIBANA_URL', 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com:9243')
API_KEY = os.getenv('ELASTIC_API_KEY', 'Vm9sbmtKd0IyTGZjUzBBaFJFWlQ6aU0tRXhoYUU2ZllNcEc5d3BUVDNkUQ==')
USERNAME = os.getenv('KIBANA_USERNAME', 'logen')
PASSWORD = os.getenv('KIBANA_PASSWORD', 'changeme')

# Workflow and agent IDs
WORKFLOW_ID = '2575fa73-2e72-4368-bf33-7bb7766310a1'
AGENT_ID = 'ods-ticket-submission-assistant'
WORKFLOW_TOOL_ID = 'send_email_workflow'  # Tool created via UI

def get_session():
    """Create requests session with auth - same pattern as ES|QL tools."""
    session = requests.Session()
    session.verify = False  # Disable SSL verification for self-signed certs
    if API_KEY:
        session.headers.update({
            'Authorization': f'ApiKey {API_KEY}',
            'kbn-xsrf': 'true',
            'Content-Type': 'application/json'
        })
    else:
        session.auth = HTTPBasicAuth(USERNAME, PASSWORD)
        session.headers.update({
            'kbn-xsrf': 'true',
            'Content-Type': 'application/json'
        })
    return session

def create_workflow_tool(session, workflow_id):
    """Create a workflow tool - same pattern as ES|QL tools."""
    print(f"\n🔧 Creating workflow tool for workflow: {workflow_id}")
    
    tool_config = {
        "id": "send_password_reset_email",
        "type": "workflow",
        "description": "Sends password reset instructions via email to a user. Use this when a user asks how to reset their password or requests password reset instructions. The workflow will send an email with New York State password reset instructions.",
        "configuration": {
            "workflow_id": workflow_id
        },
        "tags": ["email", "password-reset", "notification"]
    }
    
    # Create the tool - same pattern as ES|QL tools
    url = f"{KIBANA_URL}/api/agent_builder/tools"
    response = session.post(url, json=tool_config)
    
    if response.status_code in [200, 201]:
        print(f"✅ Created tool: {tool_config['id']}")
        return tool_config['id']
    elif response.status_code == 409:
        print(f"⚠️  Tool already exists: {tool_config['id']}")
        return tool_config['id']
    else:
        print(f"❌ Failed to create {tool_config['id']}: {response.status_code}")
        print(f"   {response.text[:300]}")
        return None

def find_workflow_tool(session, workflow_id):
    """Find existing workflow tool for this workflow."""
    print(f"🔍 Searching for existing workflow tool...")
    
    url = f"{KIBANA_URL}/api/agent_builder/tools"
    response = session.get(url)
    
    if response.status_code == 200:
        tools = response.json().get('tools', []) or response.json().get('data', [])
        for tool in tools:
            if tool.get('type') == 'workflow' and tool.get('workflow_id') == workflow_id:
                tool_id = tool.get('id') or tool.get('tool_id')
                print(f"✅ Found existing workflow tool: {tool_id}")
                return tool_id
    
    print(f"⚠️  No existing workflow tool found")
    return None

def add_workflow_tool_directly_to_agent(session, agent_id, workflow_id):
    """Add workflow tool directly to agent config - bypass standalone tool creation."""
    print(f"\n🤖 Adding workflow tool directly to agent {agent_id}...")
    
    # Get current agent config
    agent_url = f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}"
    get_response = session.get(agent_url)
    
    if get_response.status_code != 200:
        print(f"❌ Cannot get agent: {get_response.status_code}")
        print(f"   {get_response.text[:200]}")
        return False
    
    agent = get_response.json()
    config = agent.get('configuration', {})
    current_tools = config.get('tools', [])
    
    # Create workflow tool config inline (like ES|QL tools are added)
    workflow_tool_config = {
        "type": "workflow",
        "id": "send_password_reset_email",
        "description": "Sends password reset instructions via email to a user. Use this when a user asks how to reset their password or requests password reset instructions.",
        "configuration": {
            "workflow_id": workflow_id
        }
    }
    
    # Add workflow tool directly to tools array
    current_tools.append({
        "tool_ids": ["send_password_reset_email"],
        # Try adding the tool config inline
        "tool": workflow_tool_config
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
        print(f"✅ Updated agent with workflow tool")
        return True
    else:
        print(f"❌ Failed to update agent: {update_response.status_code}")
        print(f"   {update_response.text[:300]}")
        return False

def add_tool_to_agent(session, agent_id, tool_id):
    """Add existing tool to agent - same pattern as ES|QL tools."""
    print(f"\n🤖 Adding tool {tool_id} to agent {agent_id}...")
    
    # Get current agent config
    agent_url = f"{KIBANA_URL}/api/agent_builder/agents/{agent_id}"
    get_response = session.get(agent_url)
    
    if get_response.status_code != 200:
        print(f"❌ Cannot get agent: {get_response.status_code}")
        return False
    
    agent = get_response.json()
    config = agent.get('configuration', {})
    current_tools = config.get('tools', [])
    
    # Add new tools - create a new group (same pattern as ES|QL tools)
    current_tools.append({
        "tool_ids": [tool_id]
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
    """Main function."""
    print("=" * 60)
    print("Add Workflow Tool to Knowledge Base Agent")
    print("=" * 60)
    print(f"Kibana URL: {KIBANA_URL}")
    print(f"Workflow ID: {WORKFLOW_ID}")
    print(f"Agent ID: {AGENT_ID}")
    
    # Use same session pattern as ES|QL tools (API key)
    session = get_session()
    
    # Use the tool ID that was created via UI
    print(f"\n✅ Using workflow tool created via UI: {WORKFLOW_TOOL_ID}")
    
    # Add the existing tool to agent
    success = add_tool_to_agent(session, AGENT_ID, WORKFLOW_TOOL_ID)
    
    if success:
        print("\n" + "=" * 60)
        print("✅ SUCCESS!")
        print("=" * 60)
        print(f"\nThe workflow tool has been added to agent '{AGENT_ID}'")
        print("\nNow when users ask about password resets, the agent can:")
        print("  1. Answer with instructions from the knowledge base")
        print("  2. Offer to send password reset email via workflow")
        print("  3. Execute the workflow automatically when appropriate")
        print("\nTest it by asking:")
        print('  "How do I reset my password?"')
        print('  "Send me password reset instructions"')
        print('  "I need to reset my password"')
    else:
        print("\n❌ Failed to add tool to agent")
        sys.exit(1)

if __name__ == '__main__':
    main()
