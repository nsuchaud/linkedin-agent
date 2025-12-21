from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import sys
import os

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.fetcher import fetch_url
from src.enricher import create_fiche
from src.generator import generate_posts
from src.tone_analyzer import get_tone_prompt

app = FastAPI(title="LinkedIn Content Agent API")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class URLInput(BaseModel):
    url: str

class GeneratePostRequest(BaseModel):
    fiche_path: str
    tone: str = "default"

class BatchURLInput(BaseModel):
    urls: List[str]

@app.get("/")
def read_root():
    return {"message": "LinkedIn Content Agent API", "status": "running"}

@app.post("/api/analyze")
async def analyze_url(input: URLInput):
    """Process a single URL: Fetch + Enrich"""
    try:
        # Fetch raw content
        raw_path = fetch_url(input.url, output_dir="data/raw")
        if not raw_path:
            raise HTTPException(status_code=500, detail="Failed to fetch URL")
        
        # Create fiche
        fiche_path = create_fiche(raw_path, input.url, output_dir="data/fiches")
        if not fiche_path:
            raise HTTPException(status_code=500, detail="Failed to create fiche")
        
        # Read fiche content
        with open(fiche_path, 'r', encoding='utf-8') as f:
            fiche_content = f.read()
        
        return {
            "status": "success",
            "fiche_path": fiche_path,
            "fiche_content": fiche_content,
            "url": input.url
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/generate-post")
async def generate_post(request: GeneratePostRequest):
    """Generate a LinkedIn post from a fiche"""
    try:
        if not os.path.exists(request.fiche_path):
            raise HTTPException(status_code=404, detail="Fiche not found")
        
        # Generate post
        post = generate_posts([request.fiche_path])
        
        return {
            "status": "success",
            "post": post,
            "tone": request.tone
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/fiches")
async def list_fiches():
    """List all analyzed fiches"""
    try:
        fiches_dir = "data/fiches"
        if not os.path.exists(fiches_dir):
            return {"fiches": []}
        
        fiches = []
        for filename in os.listdir(fiches_dir):
            if filename.endswith('.md'):
                filepath = os.path.join(fiches_dir, filename)
                fiches.append({
                    "filename": filename,
                    "path": filepath
                })
        
        return {"fiches": fiches}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/tones")
async def list_tones():
    """List available tone of voice options"""
    return {
        "tones": [
            {"id": "default", "name": "Professional & Engaging"},
            {"id": "technical", "name": "Technical Expert"},
            {"id": "storytelling", "name": "Storytelling"},
            {"id": "provocative", "name": "Provocative & Bold"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
