# Frontend - RAG Retrieval System

React frontend for the RAG retrieval system.

## Setup

1. Install dependencies:
```bash
npm install
```

2. Start the development server:
```bash
npm start
```

The app will open at `http://localhost:3000`

## Features

- Query input with configurable Top-K and similarity threshold
- Display retrieved chunks with similarity scores
- Show chunk IDs and metadata
- Real-time statistics about the vector database

## Configuration

Set `REACT_APP_API_URL` in `.env` if your backend is running on a different URL (default: `http://localhost:8000`)

