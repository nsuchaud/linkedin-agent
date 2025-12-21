#!/usr/bin/env python3
"""
Data cleaner to extract B2B/professional URLs from chat dumps.
Filters out social media (Facebook, Instagram) and keeps business content.
"""
import re
from urllib.parse import urlparse

# B2B domains to keep
B2B_DOMAINS = [
    'linkedin.com',
    'medium.com',
    'substack.com',
    'hbr.org',
    'mckinsey.com',
    'bcg.com',
    'openai.com',
    'anthropic.com',
    'google.com',
    'googleblog.com',
    'microsoft.com',
    'aws.amazon.com',
    'techcrunch.com',
    'wired.com',
    'theverge.com',
    'arstechnica.com',
    'zdnet.com',
    'inovia.vc',
    'nngroup.com',
    'wsj.com',
    'economist.com'
]

# Domains to exclude
EXCLUDE_DOMAINS = [
    'facebook.com',
    'instagram.com',
    'youtube.com',
    'youtu.be',
    'spotify.com',
    'amazon.com',  # Unless it's AWS
    'amzn.eu',
    'linktr.ee',
    'jetlaggersclub.com',
    'figurants.com'
]

def is_b2b_url(url):
    """Check if URL is B2B/professional content."""
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower().replace('www.', '')
        
        # Check exclusions first
        for exclude in EXCLUDE_DOMAINS:
            if exclude in domain:
                return False
        
        # Check B2B domains
        for b2b in B2B_DOMAINS:
            if b2b in domain:
                return True
                
        return False
    except:
        return False

def extract_urls_from_dump(dump_text):
    """Extract all URLs from chat dump text."""
    # Regex to find URLs
    url_pattern = r'https?://[^\s<>"\']+'
    urls = re.findall(url_pattern, dump_text)
    return urls

def clean_chat_dump(input_file, output_file):
    """Process chat dump and extract B2B URLs."""
    with open(input_file, 'r', encoding='utf-8') as f:
        dump_text = f.read()
    
    all_urls = extract_urls_from_dump(dump_text)
    b2b_urls = [url for url in all_urls if is_b2b_url(url)]
    
    # Remove duplicates while preserving order
    seen = set()
    unique_urls = []
    for url in b2b_urls:
        if url not in seen:
            seen.add(url)
            unique_urls.append(url)
    
    # Write to output
    with open(output_file, 'w', encoding='utf-8') as f:
        for url in unique_urls:
            f.write(url + '\n')
    
    print(f"✅ Extracted {len(unique_urls)} unique B2B URLs from {len(all_urls)} total URLs")
    return unique_urls

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 3:
        print("Usage: python data_cleaner.py <input_dump.txt> <output_urls.txt>")
        sys.exit(1)
    
    clean_chat_dump(sys.argv[1], sys.argv[2])
