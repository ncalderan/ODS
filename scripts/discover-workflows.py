#!/usr/bin/env python3
"""
Discover workflows in Kibana to find the correct workflow ID.
"""
import os
import sys
import requests
from urllib.parse import urljoin

# Get credentials from environment
KIBANA_URL = os.getenv('KIBANA_URL', 'https://nick-test-ramp.kb.us-east-2.aws.elastic-cloud.com')
API_KEY = os.getenv('ELASTIC_API_KEY', os.getenv('VITE_ELASTIC_API_KEY'))

if not API_KEY:
    print("❌ Error: ELASTIC_API_KEY or VITE_ELASTIC_API_KEY environment variable required")
    sys.exit(1)

headers = {
    'Authorization': f'ApiKey {API_KEY}',
    'kbn-xsrf': 'true',
    'Content-Type': 'application/json'
}

print(f"🔍 Discovering workflows in Kibana...")
print(f"📡 Kibana URL: {KIBANA_URL}\n")

# Try multiple endpoints to find workflows
# Workflows might be stored as different saved object types
workflow_types_to_try = ['workflow', 'action', 'workflow-definition', 'workflow_template']

endpoints_to_try = []
# Try each potential workflow type
for wf_type in workflow_types_to_try:
    endpoints_to_try.append(('GET', f'/api/saved_objects/_find?type={wf_type}&fields=title,name&per_page=100'))

# Also try to get all saved object types to see what's available
endpoints_to_try.extend([
    ('GET', '/api/saved_objects/_find?type=*&per_page=100'),  # Try wildcard (might not work)
    ('POST', '/api/workflows/workflows'),  # Try POST instead of GET
    ('GET', '/api/workflows/workflows/_list'),
    ('GET', '/api/workflows'),
    ('GET', '/api/saved_objects/workflow'),
    ('GET', '/api/saved_objects/action'),  # Try action type
])

workflows_found = []

for method, endpoint in endpoints_to_try:
    try:
        url = urljoin(KIBANA_URL, endpoint)
        print(f"📡 Trying: {method} {endpoint}")
        
        if method == 'POST':
            response = requests.post(url, headers=headers, json={}, timeout=10)
        else:
            response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            print(f"   ✅ Success! Status: {response.status_code}")
            
            # Handle different response formats
            if isinstance(data, dict):
                # Check for saved_objects format
                if 'saved_objects' in data:
                    print(f"   📦 Found {len(data['saved_objects'])} saved objects")
                    # Group by type
                    types_found = {}
                    for obj in data['saved_objects']:
                        obj_type = obj.get('type', 'unknown')
                        if obj_type not in types_found:
                            types_found[obj_type] = []
                        types_found[obj_type].append(obj)
                    
                    print(f"   📊 Types found: {', '.join(types_found.keys())}")
                    
                    # Show all objects for debugging
                    for obj in data['saved_objects']:
                        workflow_id = obj.get('id', 'unknown')
                        obj_type = obj.get('type', 'unknown')
                        attrs = obj.get('attributes', {})
                        title = attrs.get('title') or attrs.get('name') or attrs.get('label') or 'No title'
                        
                        # Check if it's workflow-related
                        if (obj_type == 'workflow' or 
                            'workflow' in obj_type.lower() or 
                            'workflow' in title.lower() or
                            'email' in title.lower() and 'password' in title.lower()):
                            print(f"   📋 Found workflow-related object:")
                            print(f"      Type: {obj_type}")
                            print(f"      ID: {workflow_id}")
                            print(f"      Title: {title}")
                            workflows_found.append({'id': workflow_id, 'title': title, 'type': obj_type})
                        elif obj_type in ['action', 'workflow-definition']:
                            # These might be workflows too
                            print(f"   🔍 Found potential workflow ({obj_type}):")
                            print(f"      ID: {workflow_id}")
                            print(f"      Title: {title}")
                            # Check if title suggests it's our email workflow
                            if 'email' in title.lower() or 'password' in title.lower():
                                workflows_found.append({'id': workflow_id, 'title': title, 'type': obj_type})
                
                # Check for workflows array
                elif 'workflows' in data:
                    for workflow in data['workflows']:
                        workflow_id = workflow.get('id', 'unknown')
                        title = workflow.get('title', workflow.get('name', 'No title'))
                        print(f"   📋 Found workflow:")
                        print(f"      ID: {workflow_id}")
                        print(f"      Title: {title}")
                        workflows_found.append({'id': workflow_id, 'title': title})
                
                # Check if it's a list
                elif isinstance(data.get('data'), list):
                    for workflow in data['data']:
                        workflow_id = workflow.get('id', workflow.get('workflow_id', 'unknown'))
                        title = workflow.get('title', workflow.get('name', 'No title'))
                        print(f"   📋 Found workflow:")
                        print(f"      ID: {workflow_id}")
                        print(f"      Title: {title}")
                        workflows_found.append({'id': workflow_id, 'title': title})
                
                # Direct list
                elif isinstance(data, list):
                    for workflow in data:
                        workflow_id = workflow.get('id', workflow.get('workflow_id', 'unknown'))
                        title = workflow.get('title', workflow.get('name', 'No title'))
                        print(f"   📋 Found workflow:")
                        print(f"      ID: {workflow_id}")
                        print(f"      Title: {title}")
                        workflows_found.append({'id': workflow_id, 'title': title})
                
                else:
                    print(f"   ⚠️  Unexpected response format: {list(data.keys())}")
                    print(f"   Response preview: {str(data)[:200]}")
            elif isinstance(data, list):
                for workflow in data:
                    workflow_id = workflow.get('id', workflow.get('workflow_id', 'unknown'))
                    title = workflow.get('title', workflow.get('name', 'No title'))
                    print(f"   📋 Found workflow:")
                    print(f"      ID: {workflow_id}")
                    print(f"      Title: {title}")
                    workflows_found.append({'id': workflow_id, 'title': title})
            
            print()
        else:
            print(f"   ⚠️  Status: {response.status_code}")
            if response.status_code != 404:
                try:
                    error_data = response.json()
                    print(f"   Error: {error_data}")
                except:
                    print(f"   Response: {response.text[:200]}")
            print()
    except Exception as e:
        print(f"   ❌ Error: {e}\n")

if workflows_found:
    print("\n" + "="*60)
    print("✅ WORKFLOWS FOUND:")
    print("="*60)
    for wf in workflows_found:
        print(f"\n📋 Workflow:")
        print(f"   ID: {wf['id']}")
        print(f"   Title: {wf['title']}")
        print(f"\n   Use this ID in your app: {wf['id']}")
    print("\n" + "="*60)
else:
    print("\n❌ No workflows found via API.")
    print("\n💡 Try:")
    print("   1. Check that workflows are enabled in Kibana")
    print("   2. Verify the workflow is imported")
    print("   3. Check Kibana UI: Stack Management → Workflows")
    print("   4. The workflow ID might be visible in the URL when viewing the workflow")
