import os

import os
from src.tone_analyzer import get_tone_prompt
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

def generate_posts(fiche_paths):
    """
    Generates LinkedIn posts based on the provided fiche files.
    """
    if not fiche_paths:
        return "No fiches provided."
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or not OpenAI:
       return "⚠️ Error: Config missing."

    client = OpenAI(api_key=api_key)
    tone_prompt = get_tone_prompt()
    
    generated_content = "# Weekly LinkedIn Posts\n\n"
    
    for i, fpath in enumerate(fiche_paths[:5]): # Limit batch
        with open(fpath, "r", encoding="utf-8") as f:
            fiche_content = f.read()
            
        print(f"  - Generating post for {os.path.basename(fpath)}...")
        
        prompt = f"""
        Role: Expert LinkedIn Ghostwriter.
        Task: Write a high-impact LinkedIn post based on this analysis fiche.
        
        INPUT CONTEXT (Fiche):
        {fiche_content}
        
        YOUR TONE OF VOICE:
        {tone_prompt}
        
        FORMATTING RULES:
        - Strong Hook (First 2 lines determine read rate).
        - Short paragraphs (1-2 sentences max).
        - Use emojis sparingly but effectively.
        - Engaging closing question (CTA).
        - 3-5 Relevant Hashtags.
        """
        
        try:
            response = client.chat.completions.create(
                model="gpt-4o",
                messages=[
                    {"role": "system", "content": "You are a LinkedIn content star."},
                    {"role": "user", "content": prompt}
                ]
            )
            post_text = response.choices[0].message.content
            generated_content += f"## Post {i+1} (Source: {os.path.basename(fpath)})\n\n{post_text}\n\n---\n\n"
            
        except Exception as e:
            generated_content += f"## Post {i+1}\nError: {str(e)}\n\n"

    return generated_content
