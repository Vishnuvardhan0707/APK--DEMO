"""
File handling utilities
"""
import os
import shutil
from typing import Optional
from fastapi import UploadFile
import hashlib


def save_uploaded_file(upload_file: UploadFile, destination: str) -> str:
    """
    Save uploaded file to destination
    
    Args:
        upload_file: FastAPI UploadFile object
        destination: Destination directory path
        
    Returns:
        Full path to saved file
    """
    os.makedirs(destination, exist_ok=True)
    
    file_path = os.path.join(destination, upload_file.filename)
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(upload_file.file, buffer)
    
    return file_path


def get_file_hash(file_path: str) -> str:
    """
    Calculate SHA256 hash of file
    
    Args:
        file_path: Path to file
        
    Returns:
        SHA256 hash as hex string
    """
    sha256_hash = hashlib.sha256()
    
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    
    return sha256_hash.hexdigest()


def get_file_size(file_path: str) -> str:
    """
    Get human-readable file size
    
    Args:
        file_path: Path to file
        
    Returns:
        File size as formatted string
    """
    size_bytes = os.path.getsize(file_path)
    
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    
    return f"{size_bytes:.2f} TB"


def cleanup_file(file_path: str) -> None:
    """
    Remove file if it exists
    
    Args:
        file_path: Path to file to remove
    """
    if os.path.exists(file_path):
        os.remove(file_path)


def cleanup_directory(directory: str) -> None:
    """
    Remove directory and all contents
    
    Args:
        directory: Path to directory to remove
    """
    if os.path.exists(directory):
        shutil.rmtree(directory)
