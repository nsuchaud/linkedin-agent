import os

def load_links(file_path):
    """
    Reads a list of links from a text file.
    Expected format: One link per line.
    """
    if not os.path.exists(file_path):
        print(f"⚠️ Warning: Input file '{file_path}' not found. Returning empty list.")
        return []
    
    with open(file_path, "r") as f:
        links = [line.strip() for line in f if line.strip()]
    
    return links
