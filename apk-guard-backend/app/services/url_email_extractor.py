"""
URL, email, and phone number extraction service with context-aware filtering
Prioritizes readable sources and eliminates binary noise
"""
from typing import Dict, Any, List
from androguard.core.bytecodes.apk import APK
from app.utils.string_search import extract_urls, extract_emails, extract_phone_numbers, extract_api_keys, extract_config_values


def is_readable_text(text: str) -> bool:
    """
    Check if text is likely human-readable (not binary noise)
    
    Rejects:
    - Text with too many non-printable characters
    - Binary artifacts
    - Resource offsets
    
    Args:
        text: Text to check
        
    Returns:
        True if readable, False otherwise
    """
    if not text or len(text) < 3:
        return False
    
    # Count printable vs non-printable characters
    printable_count = sum(1 for c in text if c.isprintable() or c.isspace())
    
    # Must be at least 80% printable
    if printable_count / len(text) < 0.8:
        return False
    
    # Reject if too many consecutive non-alphanumeric characters
    non_alnum_streak = 0
    max_streak = 0
    for char in text:
        if not char.isalnum() and char not in ' .,@-_:/()?':
            non_alnum_streak += 1
            max_streak = max(max_streak, non_alnum_streak)
        else:
            non_alnum_streak = 0
    
    # Reject if more than 5 consecutive non-alphanumeric chars
    if max_streak > 5:
        return False
    
    return True


def extract_strings_from_resources(apk: APK) -> str:
    """
    Extract strings from APK resources (preferred source)
    
    Prioritizes:
    - res/values/strings.xml
    - Other XML resources
    
    Args:
        apk: APK object
        
    Returns:
        Combined string content
    """
    combined_text = []
    
    try:
        # Try to get string resources (most reliable)
        android_resources = apk.get_android_resources()
        if android_resources:
            try:
                string_resources = android_resources.get_strings_resources()
                if string_resources:
                    for package_name in string_resources:
                        for locale in string_resources[package_name]:
                            for string_name, string_value in string_resources[package_name][locale].items():
                                if string_value and is_readable_text(str(string_value)):
                                    combined_text.append(str(string_value))
            except Exception:
                pass
    except Exception:
        pass
    
    return " ".join(combined_text)


def extract_strings_from_dex(apk: APK, max_strings: int = 5000) -> str:
    """
    Extract strings from DEX files (secondary source)
    
    Filters out:
    - Binary noise
    - Resource IDs
    - Class names
    - Method signatures
    
    Args:
        apk: APK object
        max_strings: Maximum number of strings to extract
        
    Returns:
        Combined string content
    """
    combined_text = []
    string_count = 0
    
    try:
        dex_files = apk.get_all_dex()
        
        for dex_bytes in dex_files:
            if string_count >= max_strings:
                break
            
            try:
                # Decode DEX to string
                dex_str = dex_bytes.decode('utf-8', errors='ignore')
                
                # Split into lines and filter
                lines = dex_str.split('\n')
                
                for line in lines:
                    if string_count >= max_strings:
                        break
                    
                    # Skip empty or very short lines
                    if not line or len(line) < 5:
                        continue
                    
                    # Skip class/method signatures
                    if line.startswith('L') and '/' in line and ';' in line:
                        continue
                    
                    # Skip if looks like a resource ID or offset
                    if line.isdigit() or (line.startswith('0x') and all(c in '0123456789abcdefABCDEF' for c in line[2:])):
                        continue
                    
                    # Check if readable
                    if is_readable_text(line):
                        combined_text.append(line)
                        string_count += 1
                        
            except Exception:
                continue
                
    except Exception:
        pass
    
    return " ".join(combined_text)


def extract_strings_data(apk_path: str) -> Dict[str, Any]:
    """
    Extract URLs, emails, and phone numbers from APK with strict validation
    
    Strategy:
    1. Prioritize strings from res/values/strings.xml (most reliable)
    2. Extract from DEX files with filtering
    3. Apply strict validation to eliminate false positives
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing validated extracted strings
    """
    try:
        apk = APK(apk_path)
        
        # Extract from resources (preferred)
        resource_text = extract_strings_from_resources(apk)
        
        # Extract from DEX files (filtered)
        dex_text = extract_strings_from_dex(apk, max_strings=3000)
        
        # Combine sources
        combined_text = resource_text + " " + dex_text
        
        # Extract with strict validation
        urls = extract_urls(combined_text)
        emails = extract_emails(combined_text)
        phones = extract_phone_numbers(combined_text)
        
        # Limit results to prevent overwhelming output
        strings_data = {
            "urls": sorted(list(set(urls)))[:100],
            "emails": sorted(list(set(emails)))[:50],
            "phone_numbers": sorted(list(set(phones)))[:50],
            "url_count": len(urls),
            "email_count": len(emails),
            "phone_count": len(phones)
        }
        
        return strings_data
        
    except Exception as e:
        return {
            "error": f"Failed to extract strings: {str(e)}",
            "urls": [],
            "emails": [],
            "phone_numbers": [],
            "url_count": 0,
            "email_count": 0,
            "phone_count": 0
        }


def extract_keys_data(apk_path: str) -> Dict[str, Any]:
    """
    Extract API keys and configuration values from APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing API keys and config values
    """
    try:
        apk = APK(apk_path)
        
        # Extract from resources first
        resource_text = extract_strings_from_resources(apk)
        
        # Extract from DEX files
        dex_text = extract_strings_from_dex(apk, max_strings=5000)
        
        combined_text = resource_text + " " + dex_text
        
        # Extract API keys and config values
        api_keys = extract_api_keys(combined_text)
        config_values = extract_config_values(combined_text)
        
        keys_data = {
            "api_keys": api_keys[:50],
            "config_values": config_values[:50],
            "api_key_count": len(api_keys),
            "config_value_count": len(config_values)
        }
        
        return keys_data
        
    except Exception as e:
        return {
            "error": f"Failed to extract keys: {str(e)}",
            "api_keys": [],
            "config_values": [],
            "api_key_count": 0,
            "config_value_count": 0
        }
