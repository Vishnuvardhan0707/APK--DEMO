"""
Permission extraction and analysis service
"""
from typing import List, Dict, Any
from androguard.core.bytecodes.apk import APK


# Common dangerous Android permissions
DANGEROUS_PERMISSIONS = {
    "android.permission.READ_CALENDAR",
    "android.permission.WRITE_CALENDAR",
    "android.permission.CAMERA",
    "android.permission.READ_CONTACTS",
    "android.permission.WRITE_CONTACTS",
    "android.permission.GET_ACCOUNTS",
    "android.permission.ACCESS_FINE_LOCATION",
    "android.permission.ACCESS_COARSE_LOCATION",
    "android.permission.RECORD_AUDIO",
    "android.permission.READ_PHONE_STATE",
    "android.permission.READ_PHONE_NUMBERS",
    "android.permission.CALL_PHONE",
    "android.permission.READ_CALL_LOG",
    "android.permission.WRITE_CALL_LOG",
    "android.permission.ADD_VOICEMAIL",
    "android.permission.USE_SIP",
    "android.permission.PROCESS_OUTGOING_CALLS",
    "android.permission.BODY_SENSORS",
    "android.permission.SEND_SMS",
    "android.permission.RECEIVE_SMS",
    "android.permission.READ_SMS",
    "android.permission.RECEIVE_WAP_PUSH",
    "android.permission.RECEIVE_MMS",
    "android.permission.READ_EXTERNAL_STORAGE",
    "android.permission.WRITE_EXTERNAL_STORAGE",
    "android.permission.ACCESS_MEDIA_LOCATION",
}


def extract_permissions(apk_path: str) -> Dict[str, Any]:
    """
    Extract permissions from APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing permissions data
    """
    try:
        apk = APK(apk_path)
        
        # Get all requested permissions
        permissions = apk.get_permissions() or []
        
        # Identify dangerous permissions
        dangerous = [p for p in permissions if p in DANGEROUS_PERMISSIONS]
        
        permissions_data = {
            "total_permissions": len(permissions),
            "permissions": sorted(permissions),
            "dangerous_permissions": sorted(dangerous),
            "dangerous_count": len(dangerous)
        }
        
        return permissions_data
        
    except Exception as e:
        return {
            "error": f"Failed to extract permissions: {str(e)}",
            "total_permissions": 0,
            "permissions": [],
            "dangerous_permissions": [],
            "dangerous_count": 0
        }
