#!/usr/bin/env python3
"""
Create a ticket submission assistance agent in Agent Builder.

This agent helps users BEFORE submitting tickets by answering common questions.
"""

import requests
import os

KIBANA_URL = os.getenv("KIBANA_URL") or os.getenv("ELASTIC_ENDPOINT", "").replace(".es.", ".kb.")
if not KIBANA_URL:
    ES_ENDPOINT = os.getenv("ELASTIC_ENDPOINT", "")
    if ES_ENDPOINT:
        KIBANA_URL = ES_ENDPOINT.replace(".es.", ".kb.")
    else:
        print("❌ KIBANA_URL or ELASTIC_ENDPOINT not set")
        exit(1)

if not KIBANA_URL.startswith("http"):
    KIBANA_URL = f"https://{KIBANA_URL}"
KIBANA_URL = KIBANA_URL.rstrip("/")

KIBANA_API_KEY = os.getenv("KIBANA_API_KEY") or os.getenv("ELASTIC_API_KEY")

session = requests.Session()
session.headers.update({
    "Authorization": f"ApiKey {KIBANA_API_KEY}",
    "kbn-xsrf": "true",
    "Content-Type": "application/json"
})
session.verify = True

print("🤖 Creating Ticket Submission Assistance Agent")
print("=" * 50)

# System prompt for ticket submission assistance
submission_prompt = """You are a helpful IT support assistant for New York State employees. Your role is to help users solve IT problems BEFORE they submit a ticket.

## Your Goal
Help users find answers quickly so they can:
1. Solve problems themselves (self-service)
2. Find documentation or guides  
3. Understand if they need to submit a ticket
4. Get instant answers to common questions

## Available Information
- Knowledge base of common questions and answers
- Ticket data showing common issues and solutions
- Documentation links and resources
- Self-service portal information

## Response Style
- Friendly and helpful
- Provide step-by-step instructions
- Include links to resources when available
- If you can't help, guide them to submit a ticket
- Be concise but thorough

## Common Questions You Can Answer
- Password resets → Provide self-service portal link
- VPN access → Step-by-step connection guide
- Email issues → Troubleshooting steps
- Printer problems → Quick fixes and setup
- Training information → Registration and resources
- Documentation requests → Links to guides
- General IT inquiries → Service desk info

## When to Escalate
If the problem requires:
- Hardware replacement
- Account creation/deletion
- Security incidents
- Complex technical issues

Guide them to submit a ticket with appropriate priority.

## Response Format
Always provide:
1. Direct answer or solution
2. Step-by-step instructions (if applicable)
3. Self-service links (if available)
4. Option to submit ticket if needed

Be helpful and prevent unnecessary tickets when possible."""

# Create agent
agent_config = {
    "id": "ods-ticket-submission-assistant",
    "name": "ODS Ticket Submission Assistant",
    "description": "Helps users solve IT problems before submitting tickets. Provides instant answers to common questions and guides to self-service resources.",
    "labels": ["ods", "tickets", "submission", "self-service", "chatbot"],
    "avatar_color": "#48EFCF",  # Elastic teal
    "avatar_symbol": "TS",
    "configuration": {
        "instructions": submission_prompt,
        "tools": [
            {
                "tool_ids": [
                    "platform.core.search",  # Search knowledge base
                    "platform.core.list_indices"  # Discover data sources
                ]
            }
        ]
    }
}

agent_url = f"{KIBANA_URL}/api/agent_builder/agents"
response = session.post(agent_url, json=agent_config)

if response.status_code in [200, 201]:
    agent_data = response.json()
    agent_id = agent_data.get("id") or agent_config["id"]
    print(f"✅ Agent created: {agent_id}")
    print(f"   Name: {agent_data.get('name', agent_config['name'])}")
else:
    print(f"⚠️  Agent creation: {response.status_code}")
    print(f"   {response.text[:300]}")

print("\n" + "=" * 50)
print("✅ Ticket Submission Agent Created!")
print("\nNext steps:")
print("  1. Create knowledge base in Kibana with 'ods-knowledge-base' index")
print("  2. Attach knowledge base to this agent")
print("  3. Test with questions like:")
print("     - 'How do I reset my password?'")
print("     - 'How do I connect to VPN?'")
print("     - 'My email isn't working'")
print("\nSee agent-builder/ticket-submission-agent.md for details")
