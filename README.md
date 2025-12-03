# RAG Retrieval System

A simple Retrieval-Augmented Generation (RAG) retrieval system that finds relevant context from a dataset based on user queries.

## Features

- Ingests data from Kaggle datasets
- Creates embeddings using OpenAI's text-embedding-3-small
- Stores embeddings in Chroma vector database
- Retrieves relevant context chunks based on user queries
- Minimal UI to display retrieved context with similarity scores

## Project Structure

```
.
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py      # FastAPI application
│   │   ├── models.py    # Data models
│   │   ├── rag.py       # RAG retrieval logic
│   │   └── ingest.py    # Data ingestion
│   ├── requirements.txt
│   └── .env.example
├── frontend/            # React frontend
│   ├── src/
│   │   ├── App.jsx
│   │   ├── index.jsx
│   │   └── styles.css
│   ├── package.json
│   └── public/
├── data/                # Dataset storage
└── README.md
```

## Setup

### Quick Start (Recommended)

**IMPORTANT: Before running the quick start, you MUST create the `.env` file with your OpenAI API key!**

1. **Create `.env` file** in the `backend/` directory:
   ```bash
   cd backend
   # Create .env file with your OpenAI API key
   echo OPENAI_API_KEY=your_actual_api_key_here > .env
   ```
   Or manually create `backend/.env` with:
   ```
   OPENAI_API_KEY=your_actual_api_key_here
   CHUNK_SIZE=500
   CHUNK_OVERLAP=50
   SIMILARITY_THRESHOLD=0.5
   TOP_K=5
   ```

2. **Run the PowerShell script**:
   ```powershell
   .\start.ps1
   ```

This will automatically:
- Create sample dataset if it doesn't exist
- Start the backend server
- Start the frontend server
- Display all service URLs

**Note:** The system will NOT work without a valid OpenAI API key in the `.env` file!

### Manual Setup

#### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Create `.env` file in the `backend/` directory:
```bash
# Create .env file with the following content:
OPENAI_API_KEY=your_api_key_here
CHUNK_SIZE=500
CHUNK_OVERLAP=50
SIMILARITY_THRESHOLD=0.5
TOP_K=5
```

4. Run the FastAPI server:
```bash
uvicorn app.main:app --reload
```

#### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

## Usage

1. **Create Sample Dataset** (optional): Run `python scripts/sample_dataset.py` to create a test dataset
2. **Ingest Dataset**: 
   - Use the UI: Click "Show Data Ingestion" and enter file path
   - Or use the API: `POST /ingest` endpoint with file path
3. **Query**: Use the UI to enter queries and retrieve relevant context chunks
4. **View Results**: See retrieved chunks with similarity scores and chunk IDs

## UI Features

- **Data Ingestion**: Ingest datasets directly from the UI
- **Query Interface**: Search with configurable Top-K and similarity threshold
- **Results Display**: View chunks with similarity scores, IDs, and metadata
- **Statistics**: See total chunks in the vector database

## API Endpoints

- `POST /ingest` - Ingest dataset from file
  - Body: `{"file_path": "data/file.csv", "text_column": "description"}`
- `POST /query` - Query the vector database
  - Body: `{"query": "your question", "top_k": 5, "similarity_threshold": 0.5}`
- `GET /health` - Health check
- `GET /stats` - Get collection statistics

See full API documentation at `http://localhost:8000/docs` when the server is running.

## Dataset Requirements

- Very small dataset (<30k characters for text, <200 rows for structured data)
- Text-based content only
- Must be downloadable from Kaggle

## Cost Considerations

- Uses OpenAI text-embedding-3-small (very cost-effective)
- Estimated cost for small datasets: < $0.10 USD
- For a 30k character dataset: ~$0.000075 (well under $1 requirement)

## Quick Start

See [QUICK_START.md](QUICK_START.md) for a 5-minute setup guide.

## Detailed Setup

See [SETUP.md](SETUP.md) for comprehensive setup instructions and troubleshooting.

