"""
API routes for APK Guard
"""
import logging
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.schemas.response_models import (
    AnalysisResponse,
    AppInfoResponse,
    PermissionsResponse,
    CodeAnalysisResponse,
    StringsResponse,
    KeysResponse,
    ResourcesResponse,
    CertificateResponse,
    HealthResponse
)
from app.services.apk_upload import (
    process_apk_upload,
    store_analysis_result,
    get_analysis_result
)
from app.services.manifest_parser import parse_manifest
from app.services.permission_extractor import extract_permissions
from app.services.code_analyzer import analyze_code
from app.services.url_email_extractor import extract_strings_data, extract_keys_data
from app.services.resource_extractor import extract_resources
from app.services.certificate_info import extract_certificate_info
from app.core.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter()


@router.post("/apk/analyze", response_model=AnalysisResponse)
async def analyze_apk(file: UploadFile = File(...)):
    """
    Upload and analyze APK file
    
    PERFORMS FULL ANALYSIS ONCE AND STORES RESULTS.
    """
    try:
        logger.info(f"Starting analysis for file: {file.filename}")
        
        # 1. Upload and Initialize
        analysis_id, file_path, file_hash = await process_apk_upload(file)
        
        # 2. Perform ALL Analysis Steps
        logger.info("Parsing manifest...")
        manifest_data = parse_manifest(file_path)
        store_analysis_result(analysis_id, "manifest", manifest_data)
        
        logger.info("Extracting permissions...")
        permissions_data = extract_permissions(file_path)
        store_analysis_result(analysis_id, "permissions", permissions_data)
        
        logger.info("Analyzing code structure...")
        code_data = analyze_code(file_path)
        store_analysis_result(analysis_id, "code", code_data)
        
        logger.info("Extracting strings (emails, URLs, phones)...")
        strings_data = extract_strings_data(file_path)
        store_analysis_result(analysis_id, "strings", strings_data)
        
        logger.info("Detecting API keys...")
        keys_data = extract_keys_data(file_path)
        store_analysis_result(analysis_id, "keys", keys_data)
        
        logger.info("Analyzing resources...")
        resources_data = extract_resources(file_path)
        store_analysis_result(analysis_id, "resources", resources_data)
        
        logger.info("Extracting certificate info...")
        cert_data = extract_certificate_info(file_path)
        store_analysis_result(analysis_id, "certificate", cert_data)
        
        # 3. Create Summary
        summary = {
            "app_name": manifest_data.get("app_name", "Unknown"),
            "package_name": manifest_data.get("package_name", "Unknown"),
            "version": manifest_data.get("version_name", "Unknown"),
            "total_permissions": permissions_data.get("total_permissions", 0),
            "dangerous_permissions": permissions_data.get("dangerous_count", 0),
            "total_classes": code_data.get("total_classes", 0),
            "total_methods": code_data.get("total_methods", 0),
            "file_hash": file_hash
        }
        
        logger.info(f"Analysis completed for {analysis_id}")
        
        return AnalysisResponse(
            analysis_id=analysis_id,
            status="completed",
            message="APK analysis completed successfully",
            summary=summary
        )
        
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@router.get("/apk/{analysis_id}/info", response_model=AppInfoResponse)
async def get_app_info(analysis_id: str):
    """Get basic app information from STORAGE"""
    logger.info(f"Fetching info for {analysis_id}")
    
    # Retrieve from storage
    manifest = get_analysis_result(analysis_id, "manifest")
    metadata = get_analysis_result(analysis_id, "metadata")
    
    return AppInfoResponse(
        app_name=manifest.get("app_name", "Unknown"),
        package_name=manifest.get("package_name", "Unknown"),
        version_name=manifest.get("version_name", "Unknown"),
        version_code=str(manifest.get("version_code", "Unknown")),
        min_sdk_version=str(manifest.get("min_sdk_version", "Unknown")),
        target_sdk_version=str(manifest.get("target_sdk_version", "Unknown")),
        file_size=metadata.get("file_size", "Unknown")
    )


@router.get("/apk/{analysis_id}/permissions", response_model=PermissionsResponse)
async def get_permissions(analysis_id: str):
    """Get permissions from STORAGE"""
    permissions = get_analysis_result(analysis_id, "permissions")
    
    return PermissionsResponse(
        total_permissions=permissions.get("total_permissions", 0),
        permissions=permissions.get("permissions", []),
        dangerous_permissions=permissions.get("dangerous_permissions", [])
    )


@router.get("/apk/{analysis_id}/code", response_model=CodeAnalysisResponse)
async def get_code_analysis(analysis_id: str):
    """Get code analysis from STORAGE"""
    code = get_analysis_result(analysis_id, "code")
    
    return CodeAnalysisResponse(
        total_classes=code.get("total_classes", 0),
        total_methods=code.get("total_methods", 0),
        activities=code.get("activities", []),
        services=code.get("services", []),
        receivers=code.get("receivers", []),
        providers=code.get("providers", [])
    )


@router.get("/apk/{analysis_id}/strings", response_model=StringsResponse)
async def get_strings(analysis_id: str):
    """Get extracted strings from STORAGE"""
    strings = get_analysis_result(analysis_id, "strings")
    
    return StringsResponse(
        urls=strings.get("urls", []),
        emails=strings.get("emails", []),
        phone_numbers=strings.get("phone_numbers", [])
    )


@router.get("/apk/{analysis_id}/keys", response_model=KeysResponse)
async def get_keys(analysis_id: str):
    """Get API keys from STORAGE"""
    keys = get_analysis_result(analysis_id, "keys")
    
    return KeysResponse(
        api_keys=keys.get("api_keys", []),
        config_values=keys.get("config_values", [])
    )


@router.get("/apk/{analysis_id}/resources", response_model=ResourcesResponse)
async def get_resources(analysis_id: str):
    """Get resource summary from STORAGE"""
    resources = get_analysis_result(analysis_id, "resources")
    
    return ResourcesResponse(
        total_resources=resources.get("total_resources", 0),
        images=resources.get("images", 0),
        layouts=resources.get("layouts", 0),
        strings=resources.get("strings", 0),
        drawables=resources.get("drawables", 0)
    )


@router.get("/apk/{analysis_id}/certificate", response_model=CertificateResponse)
async def get_certificate(analysis_id: str):
    """Get certificate info from STORAGE"""
    cert = get_analysis_result(analysis_id, "certificate")
    
    return CertificateResponse(
        subject=cert.get("subject", "Unknown"),
        issuer=cert.get("issuer", "Unknown"),
        serial_number=cert.get("serial_number", "Unknown"),
        valid_from=cert.get("valid_from", "Unknown"),
        valid_to=cert.get("valid_to", "Unknown"),
        fingerprint_md5=cert.get("fingerprint_md5", "Unknown"),
        fingerprint_sha1=cert.get("fingerprint_sha1", "Unknown"),
        fingerprint_sha256=cert.get("fingerprint_sha256", "Unknown")
    )


@router.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(
        status="healthy",
        version=settings.app_version,
        message=f"{settings.app_name} is running"
    )
