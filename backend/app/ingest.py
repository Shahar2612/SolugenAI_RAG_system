import os
import csv
import json
from typing import List, Dict, Optional
from pathlib import Path


def read_text_file(file_path: str) -> List[str]:
    """Read a plain text file and return lines as list of texts"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        # Split by paragraphs (double newlines) or lines
        if '\n\n' in content:
            texts = [para.strip() for para in content.split('\n\n') if para.strip()]
        else:
            texts = [line.strip() for line in content.split('\n') if line.strip()]
    return texts


def read_csv_file(file_path: str, text_column: Optional[str] = None) -> List[str]:
    """Read a CSV file and extract text from specified column or all columns"""
    texts = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        if text_column:
            # Extract from specific column
            for row in reader:
                if text_column in row and row[text_column]:
                    texts.append(row[text_column])
        else:
            # Combine all columns into text
            for row in reader:
                # Combine all non-empty values
                combined = ' '.join([str(v) for k, v in row.items() if v])
                if combined:
                    texts.append(combined)
    
    return texts


def read_json_file(file_path: str, text_field: Optional[str] = None) -> List[str]:
    """Read a JSON file and extract text"""
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    texts = []
    
    if isinstance(data, list):
        # Array of objects
        for item in data:
            if isinstance(item, dict):
                if text_field and text_field in item:
                    texts.append(str(item[text_field]))
                else:
                    # Combine all string values
                    combined = ' '.join([str(v) for v in item.values() if isinstance(v, str)])
                    if combined:
                        texts.append(combined)
            elif isinstance(item, str):
                texts.append(item)
    elif isinstance(data, dict):
        # Single object or nested structure
        if text_field and text_field in data:
            texts.append(str(data[text_field]))
        else:
            # Try to find text-like fields
            for key, value in data.items():
                if isinstance(value, str) and len(value) > 10:
                    texts.append(value)
    
    return texts


def ingest_file(file_path: str, text_column: Optional[str] = None) -> tuple[List[str], int]:
    """
    Ingest a file and return list of texts and total character count.
    
    Supports: .txt, .csv, .json
    """
    path = Path(file_path)
    
    # If relative path, try multiple locations
    if not path.is_absolute():
        # Get project root (parent of backend directory)
        project_root = Path(__file__).parent.parent.parent
        
        # Try 1: data/ directory relative to project root
        project_data_path = project_root / "data" / Path(file_path).name
        if project_data_path.exists():
            path = project_data_path
        else:
            # Try 2: data/ directory relative to current working directory
            cwd_data_path = Path("data") / Path(file_path).name
            if cwd_data_path.exists():
                path = cwd_data_path
            else:
                # Try 3: exact path as provided (relative to current working directory)
                if Path(file_path).exists():
                    path = Path(file_path)
                else:
                    # Try 4: data/ with full relative path
                    data_path = project_root / "data" / file_path
                    if data_path.exists():
                        path = data_path
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}. Tried: {path}")
    
    file_ext = path.suffix.lower()
    
    # Use the resolved path (convert to string for the read functions)
    resolved_path = str(path)
    
    if file_ext == '.txt':
        texts = read_text_file(resolved_path)
    elif file_ext == '.csv':
        texts = read_csv_file(resolved_path, text_column)
    elif file_ext == '.json':
        texts = read_json_file(resolved_path, text_column)
    else:
        raise ValueError(f"Unsupported file type: {file_ext}. Supported: .txt, .csv, .json")
    
    # Calculate total characters
    total_chars = sum(len(text) for text in texts)
    
    return texts, total_chars

