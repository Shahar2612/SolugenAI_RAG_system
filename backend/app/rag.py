import os
import chromadb
from chromadb.config import Settings
from openai import OpenAI
from typing import List, Dict, Optional
import tiktoken
from dotenv import load_dotenv

load_dotenv()

# Initialize OpenAI client
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Initialize ChromaDB
chroma_client = chromadb.PersistentClient(
    path="./chroma_db",
    settings=Settings(anonymized_telemetry=False)
)

# Get collection or create if it doesn't exist
collection = chroma_client.get_or_create_collection(
    name="rag_collection",
    metadata={"hnsw:space": "cosine"}
)

# Configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "50"))
EMBEDDING_MODEL = "text-embedding-3-small"


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> List[str]:
    """
    Split text into chunks with overlap.
    Uses tiktoken to count tokens for accurate chunking.
    """
    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)
    
    chunks = []
    start = 0
    
    while start < len(tokens):
        end = start + chunk_size
        chunk_tokens = tokens[start:end]
        chunk_text = encoding.decode(chunk_tokens)
        chunks.append(chunk_text)
        
        # Move start position with overlap
        start = end - overlap
        if start >= len(tokens):
            break
    
    return chunks


def create_embeddings(texts: List[str]) -> List[List[float]]:
    """
    Create embeddings for a list of texts using OpenAI.
    """
    try:
        response = openai_client.embeddings.create(
            model=EMBEDDING_MODEL,
            input=texts
        )
        return [item.embedding for item in response.data]
    except Exception as e:
        raise Exception(f"Error creating embeddings: {str(e)}")


def ingest_texts(texts: List[str], metadata: Optional[List[Dict]] = None) -> int:
    """
    Ingest texts into ChromaDB with embeddings.
    
    Args:
        texts: List of text chunks to ingest
        metadata: Optional list of metadata dictionaries
    
    Returns:
        Number of chunks ingested
    """
    if not texts:
        return 0
    
    # Create chunks
    all_chunks = []
    all_metadata = []
    chunk_ids = []
    
    for idx, text in enumerate(texts):
        chunks = chunk_text(text)
        for chunk_idx, chunk in enumerate(chunks):
            chunk_id = f"chunk_{idx}_{chunk_idx}"
            chunk_ids.append(chunk_id)
            all_chunks.append(chunk)
            
            # Add metadata
            chunk_metadata = {
                "source_index": idx,
                "chunk_index": chunk_idx,
                "total_chunks": len(chunks)
            }
            if metadata and idx < len(metadata):
                chunk_metadata.update(metadata[idx])
            all_metadata.append(chunk_metadata)
    
    # Create embeddings in batches to avoid rate limits
    batch_size = 100
    all_embeddings = []
    
    for i in range(0, len(all_chunks), batch_size):
        batch = all_chunks[i:i + batch_size]
        embeddings = create_embeddings(batch)
        all_embeddings.extend(embeddings)
    
    # Add to ChromaDB
    collection.add(
        ids=chunk_ids,
        embeddings=all_embeddings,
        documents=all_chunks,
        metadatas=all_metadata
    )
    
    return len(all_chunks)


def query_vector_db(
    query: str,
    top_k: int = 5,
    similarity_threshold: float = 0.5
) -> List[Dict]:
    """
    Query the vector database for similar chunks.
    
    Args:
        query: User query string
        top_k: Number of results to return
        similarity_threshold: Minimum similarity score (0-1)
    
    Returns:
        List of dictionaries with chunk information
    """
    if not query.strip():
        return []
    
    # Create query embedding
    query_embedding = create_embeddings([query])[0]
    
    # Query ChromaDB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )
    
    # Process results
    chunks = []
    if results['ids'] and len(results['ids'][0]) > 0:
        ids = results['ids'][0]
        documents = results['documents'][0]
        metadatas = results['metadatas'][0]
        distances = results['distances'][0]
        
        # Convert distance to similarity (cosine distance -> cosine similarity)
        # ChromaDB returns cosine distance (0 = identical, 2 = opposite)
        # Similarity = 1 - (distance / 2)
        for i in range(len(ids)):
            similarity = 1 - (distances[i] / 2)
            
            if similarity >= similarity_threshold:
                chunks.append({
                    "chunk_id": ids[i],
                    "text": documents[i],
                    "similarity_score": round(similarity, 4),
                    "metadata": metadatas[i] if metadatas else {}
                })
    
    return chunks


def clear_collection():
    """Clear all data from the collection"""
    try:
        chroma_client.delete_collection(name="rag_collection")
        global collection
        collection = chroma_client.create_collection(
            name="rag_collection",
            metadata={"hnsw:space": "cosine"}
        )
        return True
    except Exception as e:
        print(f"Error clearing collection: {e}")
        return False


def get_collection_count() -> int:
    """Get the number of chunks in the collection"""
    return collection.count()

