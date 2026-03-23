#!/usr/bin/env python3
"""
Discover workflow IDs in Kibana to help configure the presentation app.
"""

import os
import sys
import requests
import json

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

def list_workflows_via_saved_objects(session):
    """Try to list workflows via saved objects API."""
    try:
        url = f"{KIBANA_URL}/api/saved_objects/_find"
        params = {
            "type": "workflow",
            "per_page": 100
        }
        response = session.get(url, params=params)
        
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass
    
    return None

def list_workflows(session):
    """List all workflows."""
    # Try saved objects API first (workflows might be saved objects)
    print("Trying saved objects API...")
    saved_objects = list_workflows_via_saved_objects(session)
    if saved_objects and saved_objects.get('saved_objects'):
        print("✅ Found workflows via saved objects API!")
        return saved_objects
    
    # Try direct workflows API
    endpoints = [
        ("/api/workflows/workflows", "GET", None),
        ("/api/workflows", "GET", None),
        ("/internal/workflows/workflows", "GET", None),
        ("/api/workflows/workflows", "POST", {}),  # Some APIs use POST for listing
    ]
    
    for endpoint, method, body in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            if method == "GET":
                response = session.get(url)
            else:
                response = session.post(url, json=body or {})
            
            if response.status_code == 200:
                print(f"✅ Found workflows endpoint: {endpoint} ({method})")
                return response.json()
            elif response.status_code == 404:
                continue
            else:
                print(f"⚠️  {endpoint} ({method}): {response.status_code}")
                if response.status_code == 400:
                    try:
                        error = response.json()
                        print(f"   Error: {json.dumps(error, indent=2)[:200]}")
                    except:
                        print(f"   Response: {response.text[:200]}")
        except Exception as e:
            print(f"   Exception: {e}")
            continue
    
    return None

def main():
    print("🔍 Discovering Elastic Workflows...")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    session = get_session()
    
    # Try to list workflows
    workflows = list_workflows(session)
    
    if workflows:
        print("✅ Found workflows:\n")
        
        # Handle different response formats
        if isinstance(workflows, dict):
            if 'workflows' in workflows:
                workflows_list = workflows['workflows']
            elif 'data' in workflows:
                workflows_list = workflows['data']
            elif 'items' in workflows:
                workflows_list = workflows['items']
            else:
                workflows_list = [workflows]
        elif isinstance(workflows, list):
            workflows_list = workflows
        else:
            workflows_list = []
        
        if workflows_list:
            for i, workflow in enumerate(workflows_list, 1):
                # Handle saved objects format
                if 'id' in workflow and 'attributes' in workflow:
                    workflow_id = workflow.get('id')
                    attrs = workflow.get('attributes', {})
                    name = attrs.get('title') or attrs.get('name') or workflow_id
                    description = attrs.get('description') or ''
                else:
                    workflow_id = workflow.get('id') or workflow.get('workflow_id') or 'N/A'
                    name = workflow.get('name') or workflow.get('title') or 'Unnamed'
                    description = workflow.get('description') or ''
                
                print(f"{i}. {name}")
                print(f"   ID: {workflow_id}")
                if description:
                    print(f"   Description: {description[:60]}...")
                print()
            
            # Look for email-related workflow
            email_workflow = None
            for workflow in workflows_list:
                # Handle saved objects format
                if 'attributes' in workflow:
                    name = (workflow.get('attributes', {}).get('title') or workflow.get('attributes', {}).get('name') or workflow.get('id') or '').lower()
                else:
                    name = (workflow.get('name') or workflow.get('title') or '').lower()
                
                if 'email' in name or 'send' in name or 'password' in name:
                    email_workflow = workflow
                    break
            
            if email_workflow:
                if 'id' in email_workflow and 'attributes' in email_workflow:
                    workflow_id = email_workflow.get('id')
                else:
                    workflow_id = email_workflow.get('id') or email_workflow.get('workflow_id')
                print(f"\n🎯 Email workflow found!")
                print(f"   Use this ID in WorkflowsScene.jsx: '{workflow_id}'")
                print(f"\n   Update the code with:")
                print(f"   - Replace 'send-email-workflow' with '{workflow_id}'")
        else:
            print("⚠️  No workflows found in response")
            print(f"   Response: {json.dumps(workflows, indent=2)[:500]}")
    else:
        print("❌ Could not list workflows")
        print("\nTrying to test workflow execution endpoint...")
        
        # Try to execute with a test ID
        test_ids = ['send-email-workflow', 'send_email_workflow', 'send-email']
        
        for test_id in test_ids:
            endpoints = [
                f"/api/workflows/workflows/{test_id}/execute",
                f"/api/workflows/{test_id}/execute",
            ]
            
            for endpoint in endpoints:
                try:
                    url = f"{KIBANA_URL}{endpoint}"
                    response = session.post(url, json={"email": "test@example.com"})
                    
                    if response.status_code != 404:
                        print(f"✅ Endpoint exists: {endpoint}")
                        print(f"   Status: {response.status_code}")
                        if response.status_code != 200:
                            print(f"   Response: {response.text[:200]}")
                        break
                except Exception as e:
                    continue
    
    print("\n💡 Next steps:")
    print("   1. If you found a workflow ID, update WorkflowsScene.jsx")
    print("   2. Make sure the workflow is imported in Kibana")
    print("   3. Check workflow permissions")

if __name__ == "__main__":
    main()
