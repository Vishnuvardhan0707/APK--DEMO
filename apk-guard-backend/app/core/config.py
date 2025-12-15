"""
Core configuration for APK Guard backend
"""
from pydantic_settings import BaseSettings
from typing import Optional
import os


class Settings(BaseSettings):
    """Application settings and configuration"""
    
    # Application metadata
    app_name: str = "APK Guard"
    app_version: str = "1.0.0"
    app_description: str = "Educational APK Static Analysis Platform"
    
    # API settings
    api_prefix: str = "/api"
    
    # File upload settings
    upload_dir: str = "uploads"
    max_upload_size: int = 100 * 1024 * 1024  # 100 MB
    allowed_extensions: list = [".apk"]
    
    # Analysis storage (in-memory for now)
    analysis_ttl: int = 3600  # 1 hour in seconds
    
    # CORS settings
    cors_origins: list = [
        "http://localhost:5173",
        "http://localhost:3000",
        "http://127.0.0.1:5173",
        "http://127.0.0.1:3000"
    ]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()

# Ensure upload directory exists
os.makedirs(settings.upload_dir, exist_ok=True)
