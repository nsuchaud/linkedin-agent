import os
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

def create_fiche(raw_file_path, url, output_dir="data/fiches"):
    """
    Uses LLM to summarize raw markdown into a structured 'Fiche'.
    """
    if not os.path.exists(output_dir):
        os.makedirs(output_dir, exist_ok=True)
        
    filename = os.path.basename(raw_file_path)
    output_path = os.path.join(output_dir, filename) # Keep same name
    
    if os.path.exists(output_path):
        print(f"  - Skipping fiche for {filename} (already exists)")
        return output_path

    with open(raw_file_path, "r", encoding="utf-8") as f:
        raw_content = f.read()

    # Truncate content if too huge for context window (simple safety)
    if len(raw_content) > 50000:
        raw_content = raw_content[:50000] + "\n...[Truncated]"

    print(f"  - Enriching {filename}...")
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or not OpenAI:
        print("  ❌ OpenAI API key missing or library not found.")
        return None

    client = OpenAI(api_key=api_key)
    
    prompt = f"""
    You are an expert analyst. Create a structured "Fiche de Veille" from the following text.
    
    SOURCE URL: {url}
    TEXT:
    {raw_content}
    
    OUTPUT FORMAT (Markdown):
    # [Title of the Article/Resource]
    
    ## Veille
    [List of relevant keywords/topics]
    
    ## Résumé
    [Concise summary in French, 2-3 paragraphs]
    
    ## Points Clés
    [Bulleted list of main insights, stats, or arguments]
    
    ## Analyse
    [Your brief analysis of why this matters for AI/Tech]
    
    ## Citation
    [One impactful quote if available]
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o", # Efficient model
            messages=[
                {"role": "system", "content": "You are a precise technical analyst assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        fiche_content = response.choices[0].message.content
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(fiche_content)
            
        return output_path

    except Exception as e:
        print(f"  ❌ Error enriching {filename}: {e}")
        return None
