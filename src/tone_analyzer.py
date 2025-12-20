import os

def load_tone_samples(samples_dir="data/samples"):
    """
    Reads all text files in the samples directory to build a tone of voice context.
    """
    if not os.path.exists(samples_dir):
        os.makedirs(samples_dir, exist_ok=True)
        return ""
        
    samples = []
    for filename in os.listdir(samples_dir):
        if filename.endswith(".txt") or filename.endswith(".md"):
            path = os.path.join(samples_dir, filename)
            with open(path, "r") as f:
                samples.append(f.read())
                
    return "\n---\n".join(samples)

def get_tone_prompt(samples_dir="data/samples"):
    """
    Returns a prompt string describing the tone based on samples.
    If no samples, returns a generic professional tone.
    """
    samples_text = load_tone_samples(samples_dir)
    
    if not samples_text:
        return "You should write in a professional, engaging, and authentic LinkedIn style. Use short paragraphs and clear hooks."
        
    return f"""
    Here are samples of my previous writing. Analyze the tone, sentence structure, and vocabulary. 
    Write the new content mimicking this style exactly.
    
    SAMPLES:
    {samples_text}
    """
