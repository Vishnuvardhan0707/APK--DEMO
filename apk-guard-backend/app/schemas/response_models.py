"""
Response models for API endpoints
"""
from pydantic import BaseModel
from typing import List, Dict, Any, Optional


class AnalysisResponse(BaseModel):
    """Response after APK upload and analysis"""
    analysis_id: str
    status: str
    message: str
    summary: Dict[str, Any]


class AppInfoResponse(BaseModel):
    """Basic app information"""
    app_name: str
    package_name: str
    version_name: str
    version_code: str
    min_sdk_version: str
    target_sdk_version: str
    file_size: str


class PermissionsResponse(BaseModel):
    """Permissions extracted from manifest"""
    total_permissions: int
    permissions: List[str]
    dangerous_permissions: List[str]


class CodeAnalysisResponse(BaseModel):
    """Code analysis summary"""
    total_classes: int
    total_methods: int
    activities: List[str]
    services: List[str]
    receivers: List[str]
    providers: List[str]


class StringsResponse(BaseModel):
    """Extracted strings (URLs, emails, phones)"""
    urls: List[str]
    emails: List[str]
    phone_numbers: List[str]


class KeysResponse(BaseModel):
    """Detected API keys and configuration values"""
    api_keys: List[Dict[str, str]]
    config_values: List[Dict[str, str]]


class ResourcesResponse(BaseModel):
    """Resource summary"""
    total_resources: int
    images: int
    layouts: int
    strings: int
    drawables: int


class CertificateResponse(BaseModel):
    """Certificate and signing information"""
    subject: str
    issuer: str
    serial_number: str
    valid_from: str
    valid_to: str
    fingerprint_md5: str
    fingerprint_sha1: str
    fingerprint_sha256: str


class HealthResponse(BaseModel):
    """Health check response"""
    status: str
    version: str
    message: str
