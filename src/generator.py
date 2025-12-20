import os

import os
from src.tone_analyzer import get_tone_prompt
try:
    from openai import OpenAI
except ImportError:
    OpenAI = None

def generate_posts(links):
    """
    Generates LinkedIn posts based on the provided links.
    """
    if not links:
        return "No links provided to generate content from."
    
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return "⚠️ Error: OPENAI_API_KEY environment variable is not set. Please set it in a .env file."
        
    if not OpenAI:
        return "⚠️ Error: OpenAI library not installed. Please run `pip install openai`."

    client = OpenAI(api_key=api_key)
    tone_prompt = get_tone_prompt()
    
    generated_content = "# Weekly LinkedIn Posts\n\n"
    
    # Simple batching: Generate one post per link for now
    # In a real scenario, we might want to summarize multiple links or pick top 3.
    for i, link in enumerate(links[:5]):
        print(f"Generating post for link: {link}...")
        
        prompt = f"""
        Role: content creator for LinkedIn.
        Task: Write a LinkedIn post based on the following link/topic: {link}
        
        Tone Instructions:
        {tone_prompt}
        
        Format:
        - Hook (1 sentence)
        - Body (Short paragraphs, easy to read)
        - Call to Action (Question or connection)
        - Hashtags
        """
        
        try:
            response = client.chat.completions.create(
                model="gpt-4",
                messages=[
                    {"role": "system", "content": "You are an expert LinkedIn copywriter."},
                    {"role": "user", "content": prompt}
                ]
            )
            post_text = response.choices[0].message.content
            generated_content += f"## Post {i+1} (Source: {link})\n\n{post_text}\n\n---\n\n"
            
        except Exception as e:
            generated_content += f"## Post {i+1} (Error)\nCould not generate post. Error: {str(e)}\n\n"

    return generated_content
