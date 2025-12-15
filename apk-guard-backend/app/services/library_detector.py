"""
Third-party library detection service
"""
from typing import Dict, Any, List
from androguard.core.bytecodes.apk import APK


# Common third-party library package prefixes
KNOWN_LIBRARIES = {
    "com.google.android.gms": "Google Play Services",
    "com.google.firebase": "Firebase",
    "com.facebook": "Facebook SDK",
    "com.android.volley": "Volley",
    "com.squareup.okhttp": "OkHttp",
    "com.squareup.retrofit": "Retrofit",
    "com.squareup.picasso": "Picasso",
    "com.bumptech.glide": "Glide",
    "io.reactivex": "RxJava",
    "org.greenrobot.eventbus": "EventBus",
    "com.google.gson": "Gson",
    "com.google.dagger": "Dagger",
    "androidx": "AndroidX",
    "com.android.support": "Android Support Library",
    "org.jetbrains.kotlin": "Kotlin",
    "kotlinx": "Kotlin Extensions",
    "com.airbnb.lottie": "Lottie",
    "com.crashlytics": "Crashlytics",
    "io.fabric": "Fabric",
    "com.google.android.material": "Material Components",
}


def detect_libraries(apk_path: str) -> Dict[str, Any]:
    """
    Detect third-party libraries in APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing detected libraries
    """
    try:
        apk = APK(apk_path)
        
        # Get all files to detect libraries
        files = apk.get_files()
        
        detected_libraries = set()
        
        # Check for library packages in file paths
        for file_path in files:
            for lib_package, lib_name in KNOWN_LIBRARIES.items():
                # Convert package name to path format
                lib_path = lib_package.replace('.', '/')
                
                if lib_path in file_path:
                    detected_libraries.add(lib_name)
        
        library_data = {
            "detected_libraries": sorted(list(detected_libraries)),
            "library_count": len(detected_libraries)
        }
        
        return library_data
        
    except Exception as e:
        return {
            "error": f"Failed to detect libraries: {str(e)}",
            "detected_libraries": [],
            "library_count": 0
        }
