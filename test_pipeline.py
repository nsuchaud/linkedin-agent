#!/usr/bin/env python3
"""
Test script for the LinkedIn Content Agent
"""
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fetcher import fetch_url
from src.enricher import create_fiche
from src.generator import generate_posts

def test_pipeline():
    """Test the complete pipeline with a real URL"""
    
    # Test URL from user's list
    test_url = "https://medium.com/@charleneli_12015/are-you-building-an-ai-ready-culture-15e4fc65f9ca"
    
    print("🧪 Testing LinkedIn Content Agent Pipeline\n")
    print("=" * 60)
    
    # Step 1: Fetch
    print("\n📥 Step 1: Fetching URL...")
    print(f"URL: {test_url}")
    raw_path = fetch_url(test_url, output_dir="data/raw")
    
    if raw_path:
        print(f"✅ Fetched successfully: {raw_path}")
    else:
        print("❌ Fetch failed")
        return False
    
    # Step 2: Enrich (Create Fiche)
    print("\n🔍 Step 2: Creating Fiche...")
    fiche_path = create_fiche(raw_path, test_url, output_dir="data/fiches")
    
    if fiche_path:
        print(f"✅ Fiche created: {fiche_path}")
        
        # Show preview
        with open(fiche_path, 'r', encoding='utf-8') as f:
            content = f.read()
            preview = content[:500] + "..." if len(content) > 500 else content
            print(f"\n📄 Fiche Preview:\n{preview}\n")
    else:
        print("❌ Fiche creation failed")
        return False
    
    # Step 3: Generate Post
    print("\n✨ Step 3: Generating LinkedIn Post...")
    post = generate_posts([fiche_path])
    
    if post:
        print(f"✅ Post generated successfully!")
        print(f"\n📱 LinkedIn Post Preview:\n{post[:800]}...\n")
    else:
        print("❌ Post generation failed")
        return False
    
    print("=" * 60)
    print("\n🎉 All tests passed! Pipeline is working correctly.\n")
    return True

if __name__ == "__main__":
    # Check for API key
    if not os.getenv("OPENAI_API_KEY"):
        print("⚠️  Warning: OPENAI_API_KEY not set. Enrichment and generation will fail.")
        print("Set it with: export OPENAI_API_KEY='sk-...'")
        print("\nContinuing with fetch test only...\n")
    
    test_pipeline()
