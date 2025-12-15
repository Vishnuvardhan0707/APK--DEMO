"""
Certificate and signing information service
"""
from typing import Dict, Any
from androguard.core.bytecodes.apk import APK
import hashlib
from datetime import datetime


def extract_certificate_info(apk_path: str) -> Dict[str, Any]:
    """
    Extract certificate and signing information from APK
    
    Args:
        apk_path: Path to APK file
        
    Returns:
        Dictionary containing certificate information
    """
    try:
        apk = APK(apk_path)
        
        # Get certificate
        cert = apk.get_certificate_der(apk.get_signature_names()[0])
        
        if not cert:
            return {
                "error": "No certificate found",
                "subject": "Unknown",
                "issuer": "Unknown",
                "serial_number": "Unknown",
                "valid_from": "Unknown",
                "valid_to": "Unknown",
                "fingerprint_md5": "Unknown",
                "fingerprint_sha1": "Unknown",
                "fingerprint_sha256": "Unknown"
            }
        
        # Calculate fingerprints
        cert_bytes = cert
        
        md5_fingerprint = hashlib.md5(cert_bytes).hexdigest()
        sha1_fingerprint = hashlib.sha1(cert_bytes).hexdigest()
        sha256_fingerprint = hashlib.sha256(cert_bytes).hexdigest()
        
        # Format fingerprints
        md5_formatted = ':'.join([md5_fingerprint[i:i+2] for i in range(0, len(md5_fingerprint), 2)])
        sha1_formatted = ':'.join([sha1_fingerprint[i:i+2] for i in range(0, len(sha1_fingerprint), 2)])
        sha256_formatted = ':'.join([sha256_fingerprint[i:i+2] for i in range(0, len(sha256_fingerprint), 2)])
        
        # Try to get certificate details using cryptography
        try:
            from cryptography import x509
            from cryptography.hazmat.backends import default_backend
            
            cert_obj = x509.load_der_x509_certificate(cert_bytes, default_backend())
            
            subject = cert_obj.subject.rfc4514_string()
            issuer = cert_obj.issuer.rfc4514_string()
            serial_number = str(cert_obj.serial_number)
            valid_from = cert_obj.not_valid_before.strftime("%Y-%m-%d %H:%M:%S")
            valid_to = cert_obj.not_valid_after.strftime("%Y-%m-%d %H:%M:%S")
            
        except Exception:
            # Fallback if cryptography parsing fails
            subject = "Unable to parse"
            issuer = "Unable to parse"
            serial_number = "Unknown"
            valid_from = "Unknown"
            valid_to = "Unknown"
        
        cert_data = {
            "subject": subject,
            "issuer": issuer,
            "serial_number": serial_number,
            "valid_from": valid_from,
            "valid_to": valid_to,
            "fingerprint_md5": md5_formatted.upper(),
            "fingerprint_sha1": sha1_formatted.upper(),
            "fingerprint_sha256": sha256_formatted.upper()
        }
        
        return cert_data
        
    except Exception as e:
        return {
            "error": f"Failed to extract certificate: {str(e)}",
            "subject": "Unknown",
            "issuer": "Unknown",
            "serial_number": "Unknown",
            "valid_from": "Unknown",
            "valid_to": "Unknown",
            "fingerprint_md5": "Unknown",
            "fingerprint_sha1": "Unknown",
            "fingerprint_sha256": "Unknown"
        }
