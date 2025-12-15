"""
AndroidManifest.xml parser service
"""
from typing import Dict, Any
from androguard.core.bytecodes.apk import APK


def parse_manifest(apk_path: str) -> Dict[str, Any]:
    """
    Parse AndroidManifest.xml from APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing manifest information
    """
    try:
        apk = APK(apk_path)
        
        manifest_data = {
            "package_name": apk.get_package() or "Unknown",
            "app_name": apk.get_app_name() or "Unknown",
            "version_name": apk.get_androidversion_name() or "Unknown",
            "version_code": apk.get_androidversion_code() or "Unknown",
            "min_sdk_version": apk.get_min_sdk_version() or "Unknown",
            "target_sdk_version": apk.get_target_sdk_version() or "Unknown",
            "max_sdk_version": apk.get_max_sdk_version() or "Unknown",
            "activities": apk.get_activities() or [],
            "services": apk.get_services() or [],
            "receivers": apk.get_receivers() or [],
            "providers": apk.get_providers() or [],
        }
        
        return manifest_data
        
    except Exception as e:
        return {
            "error": f"Failed to parse manifest: {str(e)}",
            "package_name": "Unknown",
            "app_name": "Unknown",
            "version_name": "Unknown",
            "version_code": "Unknown",
            "min_sdk_version": "Unknown",
            "target_sdk_version": "Unknown",
            "max_sdk_version": "Unknown",
            "activities": [],
            "services": [],
            "receivers": [],
            "providers": [],
        }
