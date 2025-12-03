# Quick Start Guide

## Prerequisites

- Python 3.8+
- Node.js 16+
- OpenAI API key

## 5-Minute Setup

### ⚠️ CRITICAL FIRST STEP: Create `.env` File

**You MUST create the `.env` file with your OpenAI API key BEFORE running any scripts!**

```bash
cd backend
# Create .env file with your OpenAI API key
echo OPENAI_API_KEY=your_actual_api_key_here > .env
```

Or manually create `backend/.env` file with:
```
OPENAI_API_KEY=your_actual_api_key_here
CHUNK_SIZE=500
CHUNK_OVERLAP=50
SIMILARITY_THRESHOLD=0.5
TOP_K=5
```

**⚠️ The system will NOT work without a valid OpenAI API key in the `.env` file!**

### Option A: Quick Start Script (Recommended)

After creating the `.env` file above, simply run:
```powershell
.\start.ps1
```

This automatically:
- Creates sample dataset if needed
- Starts backend server
- Starts frontend server

### Option B: Manual Setup

### Step 1: Backend Setup (Terminal 1)

```bash
cd backend
pip install -r requirements.txt

# Create .env file
echo OPENAI_API_KEY=your_key_here > .env

# Start server
uvicorn app.main:app --reload
```

### Step 2: Frontend Setup (Terminal 2)

```bash
cd frontend
npm install
npm start
```

### Step 3: Create Sample Dataset

```bash
# From project root (Terminal 3)
python scripts/sample_dataset.py
```

This creates `data/sample_qa.csv` and `data/sample_qa.json`

### Step 4: Ingest Dataset

**Option A: Using the UI**
1. Open http://localhost:3000
2. Click "Show Data Ingestion"
3. Enter: `data/sample_qa.csv`
4. Enter text column: `answer` (optional)
5. Click "Ingest Dataset"

**Option B: Using API**
```bash
curl -X POST "http://localhost:8000/ingest" \
  -H "Content-Type: application/json" \
  -d '{"file_path": "data/sample_qa.csv", "text_column": "answer"}'
```

### Step 5: Query!

1. In the UI, enter a query like: "What is machine learning?"
2. Adjust Top-K and similarity threshold if needed
3. Click "Search"
4. View the retrieved chunks with similarity scores!

## Example Queries

- "What is machine learning?"
- "How do embeddings work?"
- "What is RAG?"
- "Explain vector databases"

## Troubleshooting

**Backend won't start?**
- ⚠️ **MOST COMMON ISSUE**: Make sure you created `backend/.env` file with your OpenAI API key!
- Check Python version: `python --version` (need 3.8+)
- Install dependencies: `pip install -r requirements.txt`
- Verify `.env` file exists: `ls backend/.env` (or `dir backend\.env` on Windows)
- Check `.env` contains: `OPENAI_API_KEY=your_actual_key_here`

**Frontend won't start?**
- Check Node version: `node --version` (need 16+)
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`

**No results from queries?**
- Make sure you ingested data first
- Try lowering the similarity threshold (e.g., 0.3)
- Check that the dataset was ingested successfully (check stats)

**File not found error?**
- Make sure file is in `data/` directory
- Use relative path: `data/your_file.csv`
- Check file exists: `ls data/`

## Next Steps

- Try your own Kaggle dataset (must be < 30k characters)
- Experiment with different chunk sizes and overlap
- Adjust similarity thresholds for different use cases
- Check API docs at http://localhost:8000/docs

