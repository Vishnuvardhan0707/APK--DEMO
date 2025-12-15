"""
APK upload and analysis storage service
"""
import os
import uuid
import logging
from typing import Dict, Any, Optional
from fastapi import UploadFile, HTTPException
from app.utils.file_handler import save_uploaded_file, get_file_hash, get_file_size
from app.core.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global in-memory storage for analysis results
# Structure: { "analysis_id": { "manifest": {...}, "permissions": {...}, ... } }
ANALYSIS_STORE: Dict[str, Dict[str, Any]] = {}


async def process_apk_upload(file: UploadFile) -> tuple[str, str, str]:
    """
    Process uploaded APK file
    
    Args:
        file: Uploaded APK file
        
    Returns:
        Tuple of (analysis_id, file_path, file_hash)
    """
    try:
        # Validate file extension
        if not file.filename.lower().endswith('.apk'):
            raise HTTPException(
                status_code=400,
                detail="Invalid file type. Only .apk files are allowed."
            )
        
        # Generate unique analysis ID
        analysis_id = str(uuid.uuid4())
        
        # Create analysis-specific directory
        analysis_dir = os.path.join(settings.upload_dir, analysis_id)
        os.makedirs(analysis_dir, exist_ok=True)
        
        # Save uploaded file
        file_path = save_uploaded_file(file, analysis_dir)
        
        # Calculate file hash and size
        file_hash = get_file_hash(file_path)
        file_size = get_file_size(file_path)
        
        # Initialize storage for this analysis
        ANALYSIS_STORE[analysis_id] = {
            "metadata": {
                "analysis_id": analysis_id,
                "file_path": file_path,
                "file_hash": file_hash,
                "file_size": file_size,
                "original_filename": file.filename,
                "timestamp": str(os.path.getctime(file_path))
            },
            "status": "processing"
        }
        
        logger.info(f"Initialized analysis {analysis_id} for file {file.filename}")
        return analysis_id, file_path, file_hash

    except Exception as e:
        logger.error(f"Error processing upload: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload processing failed: {str(e)}")


def store_analysis_result(analysis_id: str, section: str, data: Any) -> None:
    """
    Store analysis result for a specific section
    
    Args:
        analysis_id: Unique analysis identifier
        section: Data section (e.g., 'manifest', 'permissions')
        data: Data to store
    """
    if analysis_id in ANALYSIS_STORE:
        ANALYSIS_STORE[analysis_id][section] = data
        # Debug log to verify storage
        logger.info(f"Stored {section} data for {analysis_id}: {str(data)[:100]}...")
    else:
        logger.error(f"Attempted to store data for unknown analysis ID: {analysis_id}")


def get_analysis_result(analysis_id: str, section: str = None) -> Dict[str, Any]:
    """
    Retrieve analysis data
    
    Args:
        analysis_id: Unique analysis identifier
        section: Optional specific section to retrieve
        
    Returns:
        Analysis data dictionary or specific section
        
    Raises:
        HTTPException: If analysis ID not found
    """
    if analysis_id not in ANALYSIS_STORE:
        raise HTTPException(
            status_code=404,
            detail=f"Analysis ID '{analysis_id}' not found. Please upload the APK first."
        )
    
    if section:
        return ANALYSIS_STORE[analysis_id].get(section, {})
    
    return ANALYSIS_STORE[analysis_id]
