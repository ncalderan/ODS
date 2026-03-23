#!/usr/bin/env python3
"""
Import Elastic Workflow into Kibana.
"""

import os
import sys
import requests
import yaml
from pathlib import Path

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

def load_workflow_yaml(file_path):
    """Load workflow YAML file."""
    with open(file_path, 'r') as f:
        content = f.read()
    return content

def import_workflow(session, workflow_yaml):
    """Import workflow into Kibana."""
    endpoints = [
        "/api/workflows/workflows",
        "/api/workflows",
        "/internal/workflows/workflows",
    ]
    
    for endpoint in endpoints:
        try:
            url = f"{KIBANA_URL}{endpoint}"
            
            # Try different request formats
            payloads = [
                {"workflow": workflow_yaml},  # Wrapped in workflow key
                {"yaml": workflow_yaml},     # Wrapped in yaml key
                workflow_yaml,                # Raw YAML string
            ]
            
            for payload in payloads:
                try:
                    if isinstance(payload, str):
                        # Send as raw YAML
                        headers = {
                            "Authorization": f"ApiKey {KIBANA_API_KEY}",
                            "kbn-xsrf": "true",
                            "Content-Type": "application/yaml"
                        }
                        response = session.post(url, data=payload, headers=headers)
                    else:
                        # Send as JSON
                        response = session.post(url, json=payload)
                    
                    if response.status_code in [200, 201]:
                        result = response.json()
                        workflow_id = result.get('id') or result.get('workflow_id') or 'unknown'
                        print(f"✅ Workflow imported successfully!")
                        print(f"   Workflow ID: {workflow_id}")
                        return workflow_id
                    elif response.status_code == 400:
                        # Try to get error details
                        try:
                            error = response.json()
                            print(f"⚠️  {endpoint}: {error.get('message', 'Bad request')}")
                        except:
                            print(f"⚠️  {endpoint}: Bad request")
                    elif response.status_code != 404:
                        print(f"⚠️  {endpoint}: {response.status_code}")
                except Exception as e:
                    continue
        except Exception as e:
            continue
    
    return None

def main():
    script_dir = Path(__file__).parent
    workflow_file = script_dir.parent / "workflows" / "send-email-workflow.yaml"
    
    if not workflow_file.exists():
        print(f"❌ Workflow file not found: {workflow_file}")
        sys.exit(1)
    
    print("🚀 Importing Elastic Workflow...")
    print(f"📁 Reading from: {workflow_file}")
    print(f"📡 Kibana URL: {KIBANA_URL}\n")
    
    workflow_yaml = load_workflow_yaml(workflow_file)
    
    session = get_session()
    
    workflow_id = import_workflow(session, workflow_yaml)
    
    if workflow_id:
        print(f"\n🎉 Success!")
        print(f"\nNext steps:")
        print(f"  1. Update WorkflowsScene.jsx with workflow ID: '{workflow_id}'")
        print(f"  2. Or use the Advanced section in the UI to set it")
        print(f"  3. Configure email service credentials in the workflow")
        print(f"  4. Test the workflow in Kibana UI first")
    else:
        print("\n❌ Could not import workflow via API")
        print("\n💡 Manual Import Instructions:")
        print("  1. Open Kibana: Stack Management → Workflows")
        print("  2. Click 'Import workflow' or 'Create workflow'")
        print("  3. Copy the contents of:")
        print(f"     {workflow_file}")
        print("  4. Paste into the import dialog")
        print("  5. Save the workflow")
        print("  6. Note the workflow ID shown after import")
        print("  7. Update WorkflowsScene.jsx with that ID")

if __name__ == "__main__":
    main()
