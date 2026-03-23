#!/usr/bin/env python3
"""
Test speed optimization - verify password reset question is fast.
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

def test_question(question, agent_id, expected_max_time=10):
    """Test a question and measure response time."""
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
        response = session.post(url, json=payload, timeout=120)
        elapsed_time = time.time() - start_time
        
        if response.status_code == 200:
            result = response.json()
            response_text = result.get('response', {}).get('message', '')[:100]
            
            status = "✅" if elapsed_time < expected_max_time else "⚠️"
            print(f"{status} Question: {question}")
            print(f"   Response time: {elapsed_time:.2f}s")
            print(f"   Response: {response_text}...")
            
            # Check tool calls
            steps = result.get('steps', [])
            tool_calls = [s for s in steps if s.get('type') == 'tool_call']
            print(f"   Tool calls: {len(tool_calls)}")
            
            return elapsed_time
        else:
            print(f"❌ Error: {response.status_code}")
            print(f"   {response.text[:200]}")
            return None
    except Exception as e:
        elapsed_time = time.time() - start_time
        print(f"❌ Exception: {e}")
        return None

def main():
    print("🚀 Testing Speed Optimization")
    print("=" * 60)
    
    agent_id = "ods-ticket-submission-assistant"
    
    test_questions = [
        "How do I reset my password?",
        "I forgot my password",
        "How do I connect to VPN?",
        "My email isn't working"
    ]
    
    results = []
    for question in test_questions:
        print(f"\n📋 Testing: {question}")
        elapsed = test_question(question, agent_id, expected_max_time=10)
        if elapsed:
            results.append((question, elapsed))
        time.sleep(2)  # Brief pause between tests
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Speed Summary")
    print("=" * 60)
    
    if results:
        times = [t for _, t in results]
        avg_time = sum(times) / len(times)
        min_time = min(times)
        max_time = max(times)
        
        print(f"\nAverage response time: {avg_time:.2f}s")
        print(f"Fastest: {min_time:.2f}s")
        print(f"Slowest: {max_time:.2f}s")
        
        fast_count = len([t for t in times if t < 5])
        medium_count = len([t for t in times if 5 <= t < 10])
        slow_count = len([t for t in times if t >= 10])
        
        print(f"\nSpeed breakdown:")
        print(f"  ✅ Fast (<5s): {fast_count}/{len(results)}")
        print(f"  ⚠️  Medium (5-10s): {medium_count}/{len(results)}")
        print(f"  ❌ Slow (>10s): {slow_count}/{len(results)}")
        
        if avg_time < 5:
            print("\n🎉 Excellent! Average response time is under 5 seconds!")
        elif avg_time < 10:
            print("\n⚠️  Good, but can be improved. Target is <5 seconds.")
        else:
            print("\n❌ Too slow. Need further optimization.")
    else:
        print("\n⚠️  No successful tests")

if __name__ == "__main__":
    main()
