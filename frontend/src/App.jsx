import { useState } from 'react'
import './App.css'

function App() {
    const [url, setUrl] = useState('')
    const [tone, setTone] = useState('default')
    const [loading, setLoading] = useState(false)
    const [fiche, setFiche] = useState(null)
    const [post, setPost] = useState(null)
    const [error, setError] = useState(null)

    const tones = [
        { id: 'default', name: 'Professional & Engaging' },
        { id: 'technical', name: 'Technical Expert' },
        { id: 'storytelling', name: 'Storytelling' },
        { id: 'provocative', name: 'Provocative & Bold' }
    ]

    const analyzeURL = async () => {
        if (!url.trim()) {
            setError('Please enter a URL')
            return
        }

        setLoading(true)
        setError(null)
        setFiche(null)
        setPost(null)

        try {
            const response = await fetch('/api/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ url })
            })

            if (!response.ok) throw new Error('Failed to analyze URL')

            const data = await response.json()
            setFiche(data)
        } catch (err) {
            setError(err.message)
        } finally {
            setLoading(false)
        }
    }

    const generatePost = async () => {
        if (!fiche) return

        setLoading(true)
        setError(null)

        try {
            const response = await fetch('/api/generate-post', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    fiche_path: fiche.fiche_path,
                    tone
                })
            })

            if (!response.ok) throw new Error('Failed to generate post')

            const data = await response.json()
            setPost(data.post)
        } catch (err) {
            setError(err.message)
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="app">
            <header className="header">
                <h1>🚀 LinkedIn Content Agent</h1>
                <p>Transform URLs into engaging LinkedIn posts</p>
            </header>

            <main className="container">
                {/* URL Input Section */}
                <section className="card">
                    <h2>📎 Add URL</h2>
                    <div className="input-group">
                        <input
                            type="url"
                            value={url}
                            onChange={(e) => setUrl(e.target.value)}
                            placeholder="https://example.com/article"
                            className="url-input"
                        />
                        <button
                            onClick={analyzeURL}
                            disabled={loading}
                            className="btn btn-primary"
                        >
                            {loading ? '⏳ Analyzing...' : '🔍 Analyze'}
                        </button>
                    </div>
                </section>

                {/* Error Display */}
                {error && (
                    <div className="alert alert-error">
                        ❌ {error}
                    </div>
                )}

                {/* Fiche Display */}
                {fiche && (
                    <section className="card">
                        <h2>📄 Fiche de Veille</h2>
                        <div className="fiche-content">
                            <pre>{fiche.fiche_content}</pre>
                        </div>

                        <div className="tone-selector">
                            <label htmlFor="tone">🎨 Choose Tone of Voice:</label>
                            <select
                                id="tone"
                                value={tone}
                                onChange={(e) => setTone(e.target.value)}
                                className="tone-select"
                            >
                                {tones.map(t => (
                                    <option key={t.id} value={t.id}>{t.name}</option>
                                ))}
                            </select>
                        </div>

                        <button
                            onClick={generatePost}
                            disabled={loading}
                            className="btn btn-success"
                        >
                            {loading ? '⏳ Generating...' : '✨ Generate LinkedIn Post'}
                        </button>
                    </section>
                )}

                {/* Post Display */}
                {post && (
                    <section className="card">
                        <h2>📱 LinkedIn Post</h2>
                        <div className="post-content">
                            <pre>{post}</pre>
                        </div>
                        <button
                            onClick={() => navigator.clipboard.writeText(post)}
                            className="btn btn-secondary"
                        >
                            📋 Copy to Clipboard
                        </button>
                    </section>
                )}
            </main>

            <footer className="footer">
                <p>Powered by AI • Built with ❤️</p>
            </footer>
        </div >
    )
}

export default App
