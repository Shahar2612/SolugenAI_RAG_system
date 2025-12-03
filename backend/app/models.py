from pydantic import BaseModel
from typing import List, Optional


class IngestRequest(BaseModel):
    """Request model for data ingestion"""
    file_path: str
    text_column: Optional[str] = None  # For CSV files, specify which column contains text


class QueryRequest(BaseModel):
    """Request model for querying"""
    query: str
    top_k: Optional[int] = 5
    similarity_threshold: Optional[float] = 0.5


class ChunkResult(BaseModel):
    """Model for a retrieved chunk"""
    chunk_id: str
    text: str
    similarity_score: float
    metadata: Optional[dict] = None


class QueryResponse(BaseModel):
    """Response model for query results"""
    query: str
    chunks: List[ChunkResult]
    total_chunks: int


class IngestResponse(BaseModel):
    """Response model for ingestion"""
    message: str
    total_chunks: int
    dataset_size: int

