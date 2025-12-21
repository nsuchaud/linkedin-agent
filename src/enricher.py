import os
try:
    import google.generativeai as genai
except ImportError:
    genai = None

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
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or not genai:
        print("  ❌ GEMINI_API_KEY not set or library not found.")
        return None

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash-exp')
    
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
        response = model.generate_content(prompt)
        fiche_content = response.text
        
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(fiche_content)
            
        return output_path

    except Exception as e:
        print(f"  ❌ Error enriching {filename}: {e}")
        return None
