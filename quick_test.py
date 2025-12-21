#!/usr/bin/env python3
"""
Quick test with a LinkedIn URL
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fetcher import fetch_url

# Test with LinkedIn URL
test_url = "https://www.linkedin.com/posts/lfrodrigues_10-must-read-ai-strategy-playbooks-from-activity-7378028211902939136-1mKi"

print(f"Testing fetch with: {test_url}\n")
result = fetch_url(test_url, output_dir="data/raw")

if result:
    print(f"\n✅ Success! File saved to: {result}")
    with open(result, 'r') as f:
        content = f.read()
        print(f"\nContent preview ({len(content)} chars):")
        print(content[:300] + "...")
else:
    print("\n❌ Failed to fetch")
