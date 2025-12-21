import os
import requests
from markdownify import markdownify as md
from urllib.parse import urlparse

def get_slug_from_url(url):
    """
    Generate a filename-friendly slug from a URL.
    """
    parsed = urlparse(url)
    # Get last part of path/query
    path_parts = parsed.path.strip("/").split("/")
    domain = parsed.netloc.replace("www.", "")
    
    if path_parts and path_parts[-1]:
        name = path_parts[-1]
    else:
        name = domain
        
    # Clean string
    slug = "".join(c if c.isalnum() or c in "-_" else "-" for c in name)
    slug = slug[:50] # Limit length
    return f"{domain}-{slug}"

def fetch_url(url, output_dir="data/raw"):
    """
    Downloads URL content and saves as markdown.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)

    slug = get_slug_from_url(url)
    output_path = os.path.join(output_dir, f"{slug}.md")
    
    if os.path.exists(output_path):
        print(f"  - Skipping {url} (already exists)")
        return output_path

    print(f"  - Downloading {url}...")
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'
        }
        response = requests.get(url, headers=headers, timeout=15)
        response.raise_for_status()
        
        # Convert to Markdown
        markdown_content = md(response.text)
        
        # Save
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(f"URL: {url}\n\n")
            f.write(markdown_content)
            
        return output_path
        
    except Exception as e:
        print(f"  ❌ Error fetching {url}: {e}")
        return None
