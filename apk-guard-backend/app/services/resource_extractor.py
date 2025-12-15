"""
Resource extraction service
"""
from typing import Dict, Any
from androguard.core.bytecodes.apk import APK
import os


def extract_resources(apk_path: str) -> Dict[str, Any]:
    """
    Extract resource information from APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing resource summary
    """
    try:
        apk = APK(apk_path)
        
        # Get all files in APK
        files = apk.get_files()
        
        # Count different resource types
        images = 0
        layouts = 0
        drawables = 0
        raw_resources = 0
        
        for file_path in files:
            file_lower = file_path.lower()
            
            # Count images
            if any(ext in file_lower for ext in ['.png', '.jpg', '.jpeg', '.gif', '.webp']):
                images += 1
            
            # Count layouts
            if 'res/layout' in file_lower and file_lower.endswith('.xml'):
                layouts += 1
            
            # Count drawables
            if 'res/drawable' in file_lower:
                drawables += 1
            
            # Count raw resources
            if 'res/raw' in file_lower:
                raw_resources += 1
        
        # Get string resources count
        string_resources = 0
        try:
            # Try to get string resources
            strings = apk.get_android_resources()
            if strings:
                string_resources = len(strings.get_strings_resources() or {})
        except Exception:
            pass
        
        resources_data = {
            "total_resources": len(files),
            "images": images,
            "layouts": layouts,
            "drawables": drawables,
            "strings": string_resources,
            "raw_resources": raw_resources,
            "total_files": len(files)
        }
        
        return resources_data
        
    except Exception as e:
        return {
            "error": f"Failed to extract resources: {str(e)}",
            "total_resources": 0,
            "images": 0,
            "layouts": 0,
            "drawables": 0,
            "strings": 0,
            "raw_resources": 0,
            "total_files": 0
        }
