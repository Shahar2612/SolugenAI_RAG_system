import React, { useState } from 'react';
import axios from 'axios';
import './styles.css';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

function App() {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [topK, setTopK] = useState(5);
  const [threshold, setThreshold] = useState(0.5);
  const [stats, setStats] = useState(null);
  const [showIngest, setShowIngest] = useState(false);
  const [ingestPath, setIngestPath] = useState('');
  const [textColumn, setTextColumn] = useState('');
  const [ingestLoading, setIngestLoading] = useState(false);
  const [ingestSuccess, setIngestSuccess] = useState(null);

  // Fetch stats on component mount
  React.useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      const response = await axios.get(`${API_BASE_URL}/stats`);
      setStats(response.data);
    } catch (err) {
      console.error('Error fetching stats:', err);
    }
  };

  const handleIngest = async (e) => {
    e.preventDefault();
    
    if (!ingestPath.trim()) {
      setError('Please enter a file path');
      return;
    }

    setIngestLoading(true);
    setError(null);
    setIngestSuccess(null);

    try {
      const payload = { file_path: ingestPath.trim() };
      if (textColumn.trim()) {
        payload.text_column = textColumn.trim();
      }

      const response = await axios.post(`${API_BASE_URL}/ingest`, payload);
      setIngestSuccess(response.data);
      
      // Refresh stats
      await fetchStats();
      
      // Clear form
      setIngestPath('');
      setTextColumn('');
    } catch (err) {
      setError(
        err.response?.data?.detail || 
        err.message || 
        'Error ingesting data'
      );
    } finally {
      setIngestLoading(false);
    }
  };

  const handleQuery = async (e) => {
    e.preventDefault();
    
    if (!query.trim()) {
      setError('Please enter a query');
      return;
    }

    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await axios.post(`${API_BASE_URL}/query`, {
        query: query.trim(),
        top_k: topK,
        similarity_threshold: threshold
      });

      setResults(response.data);
    } catch (err) {
      setError(
        err.response?.data?.detail || 
        err.message || 
        'Error querying the database'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>RAG Retrieval System</h1>
        <p className="subtitle">Retrieve relevant context from your dataset</p>
      </header>

      <div className="container">
        <div className="stats-bar">
          {stats && (
            <div className="stat-item">
              <span className="stat-label">Total Chunks:</span>
              <span className="stat-value">{stats.total_chunks}</span>
            </div>
          )}
          <button 
            className="toggle-ingest-button"
            onClick={() => setShowIngest(!showIngest)}
          >
            {showIngest ? 'Hide' : 'Show'} Data Ingestion
          </button>
        </div>

        {showIngest && (
          <div className="ingest-section">
            <h2>Ingest Dataset</h2>
            <p className="ingest-info">
              Place your dataset file in the <code>data/</code> directory, then enter the file path below.
              <br />
              Supported formats: CSV, JSON, TXT
            </p>
            <form onSubmit={handleIngest} className="ingest-form">
              <div className="form-group">
                <label htmlFor="ingestPath">File Path:</label>
                <input
                  id="ingestPath"
                  type="text"
                  value={ingestPath}
                  onChange={(e) => setIngestPath(e.target.value)}
                  placeholder="data/sample_qa.csv"
                  disabled={ingestLoading}
                />
              </div>
              <div className="form-group">
                <label htmlFor="textColumn">Text Column (optional, for CSV/JSON):</label>
                <input
                  id="textColumn"
                  type="text"
                  value={textColumn}
                  onChange={(e) => setTextColumn(e.target.value)}
                  placeholder="answer, description, text, etc."
                  disabled={ingestLoading}
                />
              </div>
              <button 
                type="submit" 
                className="submit-button"
                disabled={ingestLoading || !ingestPath.trim()}
              >
                {ingestLoading ? 'Ingesting...' : 'Ingest Dataset'}
              </button>
            </form>
            {ingestSuccess && (
              <div className="success-message">
                <strong>✅ Success!</strong>
                <p>{ingestSuccess.message}</p>
                <p>Total chunks: {ingestSuccess.total_chunks} | Dataset size: {ingestSuccess.dataset_size} characters</p>
              </div>
            )}
          </div>
        )}

        <div className="query-section">
          <form onSubmit={handleQuery} className="query-form">
            <div className="form-group">
              <label htmlFor="query">Enter your query:</label>
              <textarea
                id="query"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="What are you looking for?"
                rows="3"
                disabled={loading}
              />
            </div>

            <div className="form-controls">
              <div className="control-group">
                <label htmlFor="topK">Top K:</label>
                <input
                  id="topK"
                  type="number"
                  min="1"
                  max="20"
                  value={topK}
                  onChange={(e) => setTopK(parseInt(e.target.value) || 5)}
                  disabled={loading}
                />
              </div>

              <div className="control-group">
                <label htmlFor="threshold">Similarity Threshold:</label>
                <input
                  id="threshold"
                  type="number"
                  min="0"
                  max="1"
                  step="0.1"
                  value={threshold}
                  onChange={(e) => setThreshold(parseFloat(e.target.value) || 0.5)}
                  disabled={loading}
                />
              </div>
            </div>

            <button 
              type="submit" 
              className="submit-button"
              disabled={loading || !query.trim()}
            >
              {loading ? 'Searching...' : 'Search'}
            </button>
          </form>
        </div>

        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        {results && (
          <div className="results-section">
            <h2>Query: "{results.query}"</h2>
            <p className="results-count">
              Found {results.total_chunks} relevant chunk{results.total_chunks !== 1 ? 's' : ''}
            </p>

            {results.chunks.length === 0 ? (
              <div className="no-results">
                No chunks found above the similarity threshold ({threshold}).
                Try lowering the threshold or rephrasing your query.
              </div>
            ) : (
              <div className="chunks-list">
                {results.chunks.map((chunk, index) => (
                  <div key={chunk.chunk_id} className="chunk-card">
                    <div className="chunk-header">
                      <span className="chunk-id">Chunk ID: {chunk.chunk_id}</span>
                      <span className="similarity-score">
                        Similarity: {(chunk.similarity_score * 100).toFixed(2)}%
                      </span>
                    </div>
                    <div className="chunk-text">{chunk.text}</div>
                    {chunk.metadata && Object.keys(chunk.metadata).length > 0 && (
                      <div className="chunk-metadata">
                        <strong>Metadata:</strong>
                        <pre>{JSON.stringify(chunk.metadata, null, 2)}</pre>
                      </div>
                    )}
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>

      <footer className="footer">
        <p>RAG Retrieval System - No LLM generation, retrieval only</p>
      </footer>
    </div>
  );
}

export default App;

