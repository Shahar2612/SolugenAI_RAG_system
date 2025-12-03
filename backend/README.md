# Backend - RAG Retrieval System

FastAPI backend for the RAG retrieval system.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file:
```bash
cp .env.example .env
```

3. Add your OpenAI API key to `.env`:
```
OPENAI_API_KEY=your_api_key_here
```

## Running the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check
- `GET /health` - Check server status and collection count

### Ingest Data
- `POST /ingest` - Ingest a dataset file
  - Body: `{"file_path": "data/your_file.csv", "text_column": "description"}`

### Query
- `POST /query` - Query the vector database
  - Body: `{"query": "your question", "top_k": 5, "similarity_threshold": 0.5}`

### Stats
- `GET /stats` - Get collection statistics

## Example Dataset

You can use any small text-based dataset from Kaggle. For example:
- Product reviews
- Short articles
- Q&A datasets
- Story collections

Place the dataset file in the `data/` directory and reference it in the ingest request.

