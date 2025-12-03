# Setup Guide

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Install Python dependencies
pip install -r requirements.txt

# Create .env file
# Copy the example and add your OpenAI API key
echo "OPENAI_API_KEY=your_key_here" > .env
echo "CHUNK_SIZE=500" >> .env
echo "CHUNK_OVERLAP=50" >> .env
echo "SIMILARITY_THRESHOLD=0.5" >> .env
echo "TOP_K=5" >> .env

# Start the FastAPI server
uvicorn app.main:app --reload
```

The backend will run on `http://localhost:8000`

### 2. Frontend Setup

```bash
# Navigate to frontend directory (in a new terminal)
cd frontend

# Install Node dependencies
npm install

# Start the React app
npm start
```

The frontend will run on `http://localhost:3000`

### 3. Prepare a Dataset

#### Option A: Use the Sample Dataset

```bash
# From project root
python scripts/sample_dataset.py
```

This creates `data/sample_qa.csv` and `data/sample_qa.json`

#### Option B: Use Your Own Kaggle Dataset

1. Download a small dataset from Kaggle (< 30k characters)
2. Place it in the `data/` directory
3. Supported formats: `.csv`, `.json`, `.txt`

### 4. Ingest the Dataset

#### Using the API directly:

```bash
# For CSV files
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"file_path": "data/sample_qa.csv", "text_column": "answer"}'

# For JSON files
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"file_path": "data/sample_qa.json", "text_column": "answer"}'

# For text files
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"file_path": "data/your_file.txt"}'
```

#### Using the test script:

```bash
python scripts/test_ingestion.py data/sample_qa.csv answer
```

### 5. Query the System

Use the React UI at `http://localhost:3000` or query via API:

```bash
curl -X POST "http://localhost:8000/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is machine learning?",
    "top_k": 5,
    "similarity_threshold": 0.5
  }'
```

## Environment Variables

Create a `.env` file in the `backend/` directory:

```
OPENAI_API_KEY=sk-your-key-here
CHUNK_SIZE=500
CHUNK_OVERLAP=50
SIMILARITY_THRESHOLD=0.5
TOP_K=5
```

## Cost Estimation

For a dataset with ~30,000 characters:
- Tokens: ~7,500 tokens (rough estimate)
- Cost with text-embedding-3-small: ~$0.000075 (less than $0.01)
- Well under the $1 requirement!

## Troubleshooting

### Backend Issues

1. **OpenAI API Key Error**: Make sure your `.env` file has the correct API key
2. **Port already in use**: Change the port in `uvicorn app.main:app --reload --port 8001`
3. **ChromaDB errors**: Delete the `chroma_db/` directory and restart

### Frontend Issues

1. **CORS errors**: Make sure backend is running and CORS is configured
2. **API connection failed**: Check that `REACT_APP_API_URL` matches your backend URL

### Dataset Issues

1. **File not found**: Make sure the file path is relative to the backend directory or use absolute path
2. **Dataset too large**: Ensure your dataset is under 30,000 characters
3. **No text found**: Check that your CSV has the correct column name or JSON has the correct field

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

