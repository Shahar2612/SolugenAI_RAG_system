from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import IngestRequest, QueryRequest, QueryResponse, IngestResponse, ChunkResult
from app.rag import ingest_texts, query_vector_db, clear_collection, get_collection_count
from app.ingest import ingest_file
import os

app = FastAPI(title="RAG Retrieval System", version="1.0.0")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "collection_count": get_collection_count()
    }


@app.post("/ingest", response_model=IngestResponse)
async def ingest_data(request: IngestRequest):
    """
    Ingest data from a file into the vector database.
    
    The file should be placed in the data/ directory or provide full path.
    """
    try:
        # Check if OpenAI API key is set
        if not os.getenv("OPENAI_API_KEY"):
            raise HTTPException(
                status_code=500,
                detail="OPENAI_API_KEY not set in environment variables"
            )
        
        # Ingest file
        texts, total_chars = ingest_file(request.file_path, request.text_column)
        
        if not texts:
            raise HTTPException(
                status_code=400,
                detail="No text data found in file"
            )
        
        # Check dataset size (should be < 30k characters)
        if total_chars > 30000:
            raise HTTPException(
                status_code=400,
                detail=f"Dataset too large: {total_chars} characters. Maximum allowed: 30,000 characters"
            )
        
        # Clear existing collection before ingesting new data
        clear_collection()
        
        # Ingest texts into vector database
        total_chunks = ingest_texts(texts)
        
        return IngestResponse(
            message=f"Successfully ingested {len(texts)} documents",
            total_chunks=total_chunks,
            dataset_size=total_chars
        )
    
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except HTTPException:
        # Re-raise HTTP exceptions as-is
        raise
    except Exception as e:
        import traceback
        error_trace = traceback.format_exc()
        print(f"Error ingesting data: {str(e)}")
        print(f"Traceback: {error_trace}")
        raise HTTPException(status_code=500, detail=f"Error ingesting data: {str(e)}")


@app.post("/query", response_model=QueryResponse)
async def query_data(request: QueryRequest):
    """
    Query the vector database for relevant context chunks.
    """
    try:
        if not request.query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        # Get top_k and threshold from request or use defaults
        top_k = request.top_k or 5
        threshold = request.similarity_threshold or 0.5
        
        # Query vector database
        chunks = query_vector_db(
            query=request.query,
            top_k=top_k,
            similarity_threshold=threshold
        )
        
        # Convert to response model
        chunk_results = [
            ChunkResult(
                chunk_id=chunk["chunk_id"],
                text=chunk["text"],
                similarity_score=chunk["similarity_score"],
                metadata=chunk.get("metadata", {})
            )
            for chunk in chunks
        ]
        
        return QueryResponse(
            query=request.query,
            chunks=chunk_results,
            total_chunks=len(chunk_results)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error querying data: {str(e)}")


@app.get("/stats")
async def get_stats():
    """Get statistics about the vector database"""
    return {
        "total_chunks": get_collection_count(),
        "collection_name": "rag_collection"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

