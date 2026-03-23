#!/usr/bin/env python3
"""
Test Elastic Workflows API endpoints to find the correct format.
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

def test_workflow_endpoints(session, workflow_id="send-email-workflow"):
    """Test different workflow API endpoint formats."""
    test_inputs = {
        "email": "test@example.com",
        "subject": "Test Email",
        "body": "Test body"
    }
    
    endpoints_to_try = [
        # Try with different endpoint patterns
        (f"/api/workflows/workflows/{workflow_id}/execute", {"email": "test@example.com", "subject": "Test", "body": "Test"}),
        (f"/api/workflows/workflows/{workflow_id}/run", {"email": "test@example.com", "subject": "Test", "body": "Test"}),
        (f"/api/workflows/execute", {"workflow_id": workflow_id, "inputs": test_inputs}),
        (f"/api/workflows/execute", {"workflow_id": workflow_id, "input": test_inputs}),
        (f"/internal/workflows/workflows/{workflow_id}/execute", {"email": "test@example.com", "subject": "Test", "body": "Test"}),
        # Try saved objects API for workflows
        (f"/api/saved_objects/workflow/{workflow_id}", None),
    ]
    
    print(f"🧪 Testing workflow API endpoints for: {workflow_id}\n")
    
    for endpoint, payload in endpoints_to_try:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            
            if payload:
                response = session.post(url, json=payload)
            else:
                response = session.get(url)
            
            print(f"📡 {endpoint}")
            print(f"   Method: {'POST' if payload else 'GET'}")
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"   ✅ SUCCESS!")
                try:
                    result = response.json()
                    print(f"   Response: {json.dumps(result, indent=2)[:300]}")
                except:
                    print(f"   Response: {response.text[:300]}")
                return endpoint, payload
            elif response.status_code == 404:
                print(f"   ⚠️  Not found")
            elif response.status_code == 400:
                try:
                    error = response.json()
                    print(f"   ⚠️  Bad request: {error.get('message', 'Unknown error')[:100]}")
                except:
                    print(f"   ⚠️  Bad request: {response.text[:100]}")
            elif response.status_code == 401:
                print(f"   ⚠️  Unauthorized - check API key")
            elif response.status_code == 403:
                print(f"   ⚠️  Forbidden - check permissions")
            else:
                print(f"   ⚠️  Status {response.status_code}")
                try:
                    error = response.json()
                    print(f"   Error: {json.dumps(error, indent=2)[:200]}")
                except:
                    print(f"   Response: {response.text[:200]}")
        except Exception as e:
            print(f"   ❌ Exception: {str(e)[:100]}")
        
        print()
    
    return None, None

def list_saved_objects_workflows(session):
    """Try to list workflows via saved objects API."""
    try:
        url = f"{KIBANA_URL}/api/saved_objects/_find"
        params = {"type": "workflow", "per_page": 100}
        response = session.get(url, params=params)
        
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return None

def main():
    print("🔍 Testing Elastic Workflows API...")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    session = get_session()
    
    # First, try to find workflows
    print("1. Looking for workflows...")
    workflows_data = list_saved_objects_workflows(session)
    
    if workflows_data and workflows_data.get('saved_objects'):
        workflows = workflows_data['saved_objects']
        print(f"   ✅ Found {len(workflows)} workflow(s):\n")
        
        for workflow in workflows:
            workflow_id = workflow.get('id')
            attrs = workflow.get('attributes', {})
            title = attrs.get('title') or workflow_id
            
            print(f"   - {title}")
            print(f"     ID: {workflow_id}")
            
            # Test this workflow
            print(f"\n2. Testing API endpoints for '{workflow_id}'...")
            endpoint, payload = test_workflow_endpoints(session, workflow_id)
            
            if endpoint:
                print(f"\n✅ Found working endpoint!")
                print(f"   Endpoint: {endpoint}")
                print(f"   Payload format: {json.dumps(payload, indent=2) if payload else 'GET request'}")
                print(f"\n💡 Update WorkflowsScene.jsx with:")
                print(f"   Workflow ID: '{workflow_id}'")
    else:
        print("   ⚠️  No workflows found via saved objects API")
        print("\n2. Testing with default workflow ID 'send-email-workflow'...")
        endpoint, payload = test_workflow_endpoints(session)
        
        if not endpoint:
            print("\n❌ No working endpoint found")
            print("\n💡 Next steps:")
            print("   1. Make sure the workflow is imported in Kibana")
            print("   2. Check the workflow ID in Kibana UI")
            print("   3. Verify Elastic Workflows is enabled")
            print("   4. Check API permissions")

if __name__ == "__main__":
    main()
