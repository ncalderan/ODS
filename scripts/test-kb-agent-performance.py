#!/usr/bin/env python3
"""
Test knowledge base agent performance with different questions.
"""

import os
import sys
import requests
import time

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

test_questions = [
    "How do I reset my password?",
    "How do I connect to VPN?",
    "My email isn't working",
    "Printer not working",
    "How do I get training?",
    "Where can I find documentation?",
    "IT service desk hours",
    "I forgot my password",
    "Can't access VPN",
    "Email login issues"
]

def test_agent(question, agent_id, timeout=60):
    """Test agent with a question and measure response time."""
    session = requests.Session()
    session.verify = True
    session.headers.update({
        "Authorization": f"ApiKey {KIBANA_API_KEY}",
        "kbn-xsrf": "true",
        "Content-Type": "application/json"
    })
    
    url = f"{KIBANA_URL}/api/agent_builder/converse"
    payload = {
        "input": question,
        "agent_id": agent_id
    }
    
    start_time = time.time()
    try:
        response = session.post(url, json=payload, timeout=timeout)
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', '')
            return {
                'success': True,
                'time': elapsed_time,
                'response_length': len(response_text),
                'response_preview': response_text[:150] + '...' if len(response_text) > 150 else response_text
            }
        else:
            return {
                'success': False,
                'time': elapsed_time,
                'error': f"HTTP {response.status_code}: {response.text[:100]}"
            }
    except requests.exceptions.Timeout:
        elapsed_time = time.time() - start_time
        return {
            'success': False,
            'time': elapsed_time,
            'error': f"Timeout after {elapsed_time:.1f}s"
        }
    except Exception as e:
        elapsed_time = time.time() - start_time
        return {
            'success': False,
            'time': elapsed_time,
            'error': str(e)
        }

def main():
    print("🧪 Testing Knowledge Base Agent Performance")
    print("=" * 60)
    print(f"Agent: ods-ticket-submission-assistant")
    print(f"Questions to test: {len(test_questions)}")
    print("=" * 60)
    
    results = []
    agent_id = "ods-ticket-submission-assistant"
    
    for i, question in enumerate(test_questions, 1):
        print(f"\n[{i}/{len(test_questions)}] Testing: {question}")
        result = test_agent(question, agent_id, timeout=60)
        
        if result['success']:
            print(f"   ✅ Response time: {result['time']:.2f}s")
            print(f"   📝 Response: {result['response_preview']}")
            results.append(result)
        else:
            print(f"   ❌ Failed: {result['error']}")
            results.append(result)
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Performance Summary")
    print("=" * 60)
    
    successful = [r for r in results if r['success']]
    failed = [r for r in results if not r['success']]
    
    if successful:
        times = [r['time'] for r in successful]
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f"\n✅ Successful queries: {len(successful)}/{len(results)}")
        print(f"   Average response time: {avg_time:.2f}s")
        print(f"   Fastest: {min_time:.2f}s")
        print(f"   Slowest: {max_time:.2f}s")
        
        # Categorize by speed
        fast = [t for t in times if t < 5]
        medium = [t for t in times if 5 <= t < 10]
        slow = [t for t in times if t >= 10]
        
        print(f"\n   Speed breakdown:")
        print(f"   - Fast (<5s): {len(fast)} queries")
        print(f"   - Medium (5-10s): {len(medium)} queries")
        print(f"   - Slow (>10s): {len(slow)} queries")
    else:
        print("\n⚠️  No successful queries")
    
    if failed:
        print(f"\n❌ Failed queries: {len(failed)}")
        for i, result in enumerate(failed, 1):
            print(f"   {i}. {result['error']}")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main()
