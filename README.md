# 🚀 LinkedIn Content Agent

An AI-powered web application that transforms URLs into engaging LinkedIn posts using a multi-stage pipeline.

## ✨ Features

- **URL Analysis**: Automatically fetch and analyze web content
- **Fiche Generation**: Create structured summaries (Fiches de Veille)
- **Tone Selection**: Choose from multiple writing styles
- **Post Generation**: Generate LinkedIn-ready posts with AI
- **Web Interface**: Modern React UI for easy interaction

## 🏗️ Architecture

### Backend (FastAPI)
- `POST /api/analyze` - Process URL and create fiche
- `POST /api/generate-post` - Generate LinkedIn post
- `GET /api/fiches` - List all fiches
- `GET /api/tones` - List available tones

### Frontend (React + Vite)
- URL input and validation
- Fiche preview
- Tone of voice selector
- Post generation and copy

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 18+
- OpenAI API key

### Backend Setup

```bash
cd backend
pip install -r requirements.txt

# Set your API key
export OPENAI_API_KEY="sk-..."

# Run the API server
python api.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The web interface will be available at `http://localhost:3000`

## 📖 Usage

1. **Open the web interface** at `http://localhost:3000`
2. **Paste a URL** (LinkedIn article, Medium post, etc.)
3. **Click "Analyze"** to generate a fiche
4. **Choose your tone** (Professional, Technical, Storytelling, or Provocative)
5. **Generate post** and copy to clipboard
6. **Paste on LinkedIn** and publish!

## 🎨 Available Tones

- **Professional & Engaging**: Balanced, accessible, optimistic
- **Technical Expert**: Deep technical insights, jargon-friendly
- **Storytelling**: Narrative-driven, emotional connection
- **Provocative & Bold**: Strong opinions, conversation-starting

## 📁 Project Structure

```
linkedin-agent/
├── backend/
│   ├── api.py              # FastAPI server
│   ├── data/
│   │   ├── urls.txt        # Processed URLs
│   │   ├── raw/            # Downloaded content
│   │   ├── fiches/         # Generated fiches
│   │   └── samples/        # Tone samples
│   ├── src/
│   │   ├── data_cleaner.py # URL filtering
│   │   ├── fetcher.py      # Content download
│   │   ├── enricher.py     # Fiche creation
│   │   └── generator.py    # Post generation
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── App.jsx         # Main component
│   │   └── App.css         # Styles
│   ├── package.json
│   └── vite.config.js
└── README.md
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file in the `backend/` directory:

```env
OPENAI_API_KEY=sk-your-key-here
```

### Custom Tone of Voice

Add your writing samples to `backend/data/samples/` as `.txt` files. The agent will analyze and mimic your style.

## 🛠️ Development

### CLI Mode (Legacy)

You can still use the CLI version:

```bash
python src/main.py --mode all --input backend/data/urls.txt
```

### API Documentation

Visit `http://localhost:8000/docs` for interactive API documentation.

## 📝 License

MIT

## 🤝 Contributing

Contributions welcome! Please open an issue or PR.

---

**Built with ❤️ using FastAPI, React, and OpenAI**
