"""
Helper script to test the ingestion endpoint.
Run this after starting the FastAPI server.
"""

import requests
import json
import sys
from pathlib import Path

API_URL = "http://localhost:8000"


def test_ingest(file_path: str, text_column: str = None):
    """Test the ingestion endpoint"""
    print(f"Testing ingestion of: {file_path}")
    
    payload = {"file_path": file_path}
    if text_column:
        payload["text_column"] = text_column
    
    try:
        response = requests.post(f"{API_URL}/ingest", json=payload)
        response.raise_for_status()
        
        result = response.json()
        print(f"\n✅ Success!")
        print(f"   Message: {result['message']}")
        print(f"   Total chunks: {result['total_chunks']}")
        print(f"   Dataset size: {result['dataset_size']} characters")
        return True
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Error: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"   Response: {e.response.text}")
        return False


def test_query(query: str, top_k: int = 5, threshold: float = 0.5):
    """Test the query endpoint"""
    print(f"\nTesting query: '{query}'")
    
    payload = {
        "query": query,
        "top_k": top_k,
        "similarity_threshold": threshold
    }
    
    try:
        response = requests.post(f"{API_URL}/query", json=payload)
        response.raise_for_status()
        
        result = response.json()
        print(f"\n✅ Found {result['total_chunks']} chunks:")
        
        for i, chunk in enumerate(result['chunks'], 1):
            print(f"\n   Chunk {i}:")
            print(f"   ID: {chunk['chunk_id']}")
            print(f"   Similarity: {chunk['similarity_score']:.4f}")
            print(f"   Text: {chunk['text'][:100]}...")
        
        return True
    except requests.exceptions.RequestException as e:
        print(f"\n❌ Error: {e}")
        if hasattr(e, 'response') and e.response is not None:
            print(f"   Response: {e.response.text}")
        return False


def check_health():
    """Check if the API is running"""
    try:
        response = requests.get(f"{API_URL}/health")
        response.raise_for_status()
        result = response.json()
        print(f"✅ API is healthy")
        print(f"   Collection count: {result['collection_count']}")
        return True
    except requests.exceptions.RequestException as e:
        print(f"❌ API is not accessible: {e}")
        print(f"   Make sure the FastAPI server is running on {API_URL}")
        return False


if __name__ == "__main__":
    print("RAG Retrieval System - Test Script\n")
    
    # Check health
    if not check_health():
        sys.exit(1)
    
    # Test ingestion if file path provided
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        text_column = sys.argv[2] if len(sys.argv) > 2 else None
        
        if test_ingest(file_path, text_column):
            # Test a few queries
            print("\n" + "="*50)
            print("Testing queries...")
            print("="*50)
            
            test_query("What is machine learning?")
            test_query("What are embeddings?")
            test_query("How does RAG work?")
    else:
        print("Usage: python test_ingestion.py <file_path> [text_column]")
        print("\nExample:")
        print("  python test_ingestion.py data/sample_qa.csv answer")
        print("  python test_ingestion.py data/sample_qa.json answer")

