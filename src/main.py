import os
import argparse
from src.ingest import load_links
from src.generator import generate_posts

def main():
    parser = argparse.ArgumentParser(description="LinkedIn Content Agent")
    parser.add_argument("--input", help="Path to input file containing links", default="data/links.txt")
    parser.add_argument("--mode", choices=["analyze", "generate"], default="generate", help="Action to perform")
    
    args = parser.parse_args()
    
    print("🚀 LinkedIn Content Agent Initialized")
    
    # Ensure data directories exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    if args.mode == "analyze":
        print(f"Reading links from {args.input}...")
        links = load_links(args.input)
        print(f"Found {len(links)} links.")
        # TODO: Implement deeper analysis
        
    elif args.mode == "generate":
        print(f"Generating posts based on content from {args.input}...")
        links = load_links(args.input)
        posts = generate_posts(links)
        
        output_file = "output/weekly_posts.md"
        with open(output_file, "w") as f:
            f.write(posts)
        
        print(f"✅ Generated posts saved to {output_file}")

if __name__ == "__main__":
    main()
