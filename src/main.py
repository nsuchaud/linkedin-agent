import os
import argparse
from src.ingest import load_links
from src.fetcher import fetch_url
from src.enricher import create_fiche
from src.generator import generate_posts
from dotenv import load_dotenv

# Load env vars
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="LinkedIn Content Agent")
    parser.add_argument("--input", help="Path to input file containing links", default="data/urls.txt")
    parser.add_argument("--mode", choices=["process", "generate", "all"], default="all", help="Action to perform")
    
    args = parser.parse_args()
    
    print("🚀 LinkedIn Content Agent Initialized")
    
    # Ensure data directories exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("output", exist_ok=True)

    links = load_links(args.input)
    if not links:
        print(f"⚠️ No links found in {args.input}. Please add URLs.")
        return

    fiches_paths = []

    # Step 1 & 2: Fetch and Enrich
    if args.mode in ["process", "all"]:
        print(f"\nPhase 1: Processing {len(links)} links...")
        for link in links:
            # 1. Fetch Raw
            raw_path = fetch_url(link)
            if raw_path:
                # 2. Create Fiche
                fiche_path = create_fiche(raw_path, link)
                if fiche_path:
                    fiches_paths.append(fiche_path)
    
    # If skipping process, load existing fiches
    if args.mode == "generate" or (args.mode == "all" and not fiches_paths):
         # Logic to find existing fiches could go here, but for now we rely on the list
         # Or we can scan the directory? Let's keep it simple: relies on pipeline or passing file
         # For "generate" mode only, let's scan data/fiches
         if args.mode == "generate":
             import glob
             fiches_paths = glob.glob("data/fiches/*.md")

    # Step 3: Generate Posts
    if args.mode in ["generate", "all"] and fiches_paths:
        print(f"\nPhase 2: Generating posts from {len(fiches_paths)} fiches...")
        posts = generate_posts(fiches_paths) # Note: generator now accepts paths to fiches
        
        output_file = "output/weekly_posts.md"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(posts)
        
        print(f"✅ Generated posts saved to {output_file}")
    elif args.mode in ["generate", "all"]:
        print("⚠️ No fiches available to generate posts.")

if __name__ == "__main__":
    main()
