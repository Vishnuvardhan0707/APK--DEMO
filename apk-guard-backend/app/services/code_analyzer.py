"""
Code analysis service
"""
from typing import Dict, Any, List
from androguard.core.bytecodes.apk import APK
from androguard.core.bytecodes.dvm import DalvikVMFormat


def analyze_code(apk_path: str) -> Dict[str, Any]:
    """
    Analyze APK code structure
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing code analysis data
    """
    try:
        apk = APK(apk_path)
        
        # Get component information
        activities = apk.get_activities() or []
        services = apk.get_services() or []
        receivers = apk.get_receivers() or []
        providers = apk.get_providers() or []
        
        # Get DEX files for class/method counting
        dex_files = apk.get_all_dex()
        
        total_classes = 0
        total_methods = 0
        
        # Analyze each DEX file
        for dex_bytes in dex_files:
            try:
                dvm = DalvikVMFormat(dex_bytes)
                total_classes += len(dvm.get_classes())
                
                # Count methods
                for cls in dvm.get_classes():
                    total_methods += len(cls.get_methods())
                    
            except Exception:
                # Skip if DEX parsing fails
                continue
        
        code_data = {
            "total_classes": total_classes,
            "total_methods": total_methods,
            "activities": activities,
            "services": services,
            "receivers": receivers,
            "providers": providers,
            "activity_count": len(activities),
            "service_count": len(services),
            "receiver_count": len(receivers),
            "provider_count": len(providers)
        }
        
        return code_data
        
    except Exception as e:
        return {
            "error": f"Failed to analyze code: {str(e)}",
            "total_classes": 0,
            "total_methods": 0,
            "activities": [],
            "services": [],
            "receivers": [],
            "providers": [],
            "activity_count": 0,
            "service_count": 0,
            "receiver_count": 0,
            "provider_count": 0
        }
