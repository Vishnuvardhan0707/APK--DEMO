"""
String search and pattern matching utilities with strict validation
Eliminates false positives from binary noise, test data, and obfuscated patterns
"""
import re
from typing import List, Set


# Common TLDs for email validation
VALID_TLDS = {
    'com', 'org', 'net', 'edu', 'gov', 'mil', 'int',
    'io', 'co', 'uk', 'us', 'ca', 'au', 'de', 'fr', 'jp', 'cn', 'in',
    'info', 'biz', 'name', 'mobi', 'asia', 'tel', 'travel',
    'app', 'dev', 'tech', 'online', 'site', 'website', 'store',
}

# Test/dummy phone patterns to reject
INVALID_PHONE_PATTERNS = [
    r'^0+$',           # All zeros
    r'^1+$',           # All ones
    r'^(\d)\1+$',      # Repeated single digit
    r'^0123456789',    # Sequential test number
    r'^1234567890',    # Sequential test number
    r'^\d{1,3}$',      # Too short (resource IDs)
]


def is_valid_email(email: str) -> bool:
    """
    Strict RFC-style email validation
    
    Rejects:
    - Missing or invalid domain parts
    - Invalid TLDs
    - Obfuscated patterns (e.g., "s.T@.TB.TC")
    - Binary noise
    - Single-character domains
    
    Args:
        email: Email address to validate
        
    Returns:
        True if valid, False otherwise
    """
    # Basic structure check
    if not email or '@' not in email:
        return False
    
    # Split into local and domain parts
    parts = email.split('@')
    if len(parts) != 2:
        return False
    
    local, domain = parts
    
    # Validate local part (before @)
    if not local or len(local) < 1:
        return False
    
    # Reject if local part has suspicious patterns
    if local.startswith('.') or local.endswith('.'):
        return False
    
    # Check for consecutive dots
    if '..' in local or '..' in domain:
        return False
    
    # Validate domain part
    if not domain or '.' not in domain:
        return False
    
    # Split domain into parts
    domain_parts = domain.split('.')
    
    # Must have at least 2 parts (domain + TLD)
    if len(domain_parts) < 2:
        return False
    
    # Check each domain part
    for part in domain_parts:
        if not part or len(part) < 1:
            return False
        
        # Reject single-character parts (except valid TLDs)
        if len(part) == 1 and part.lower() not in VALID_TLDS:
            return False
        
        # Must contain at least one letter
        if not re.search(r'[a-zA-Z]', part):
            return False
    
    # Validate TLD (last part)
    tld = domain_parts[-1].lower()
    
    # TLD must be at least 2 characters
    if len(tld) < 2:
        return False
    
    # Check if TLD is in known list or looks valid (all letters, 2-6 chars)
    if tld not in VALID_TLDS:
        if not re.match(r'^[a-z]{2,6}$', tld):
            return False
    
    # Reject if domain name (before TLD) is too short
    domain_name = domain_parts[-2] if len(domain_parts) >= 2 else ''
    if len(domain_name) < 2:
        return False
    
    # Final regex validation for overall structure
    email_regex = r'^[a-zA-Z0-9][a-zA-Z0-9._%+-]*@[a-zA-Z0-9][a-zA-Z0-9.-]*\.[a-zA-Z]{2,}$'
    if not re.match(email_regex, email):
        return False
    
    return True


def is_valid_phone(phone: str) -> bool:
    """
    Strict phone number validation
    
    Rejects:
    - Repeated digits (1111111111)
    - Test numbers (0123456789)
    - Resource IDs and offsets
    - Binary artifacts
    - Numbers with newlines
    
    Args:
        phone: Phone number to validate
        
    Returns:
        True if valid, False otherwise
    """
    # Remove whitespace and check for newlines (binary artifacts)
    if '\n' in phone or '\r' in phone or '\t' in phone:
        return False
    
    # Normalize: keep only digits
    digits_only = re.sub(r'\D', '', phone)
    
    # Must be 10-15 digits
    if len(digits_only) < 10 or len(digits_only) > 15:
        return False
    
    # Check against invalid patterns
    for pattern in INVALID_PHONE_PATTERNS:
        if re.match(pattern, digits_only):
            return False
    
    # Reject if more than 70% of digits are the same
    digit_counts = {}
    for digit in digits_only:
        digit_counts[digit] = digit_counts.get(digit, 0) + 1
    
    max_count = max(digit_counts.values())
    if max_count / len(digits_only) > 0.7:
        return False
    
    # Must have at least 3 different digits
    if len(set(digits_only)) < 3:
        return False
    
    # Reject pure sequential numbers
    is_sequential = all(
        int(digits_only[i]) == int(digits_only[i-1]) + 1 
        for i in range(1, len(digits_only))
    )
    if is_sequential:
        return False
    
    return True


def extract_urls(text: str) -> List[str]:
    """
    Extract valid URLs from text
    
    Args:
        text: Input text to search
        
    Returns:
        List of unique valid URLs
    """
    # More strict URL pattern
    url_pattern = r'https?://[a-zA-Z0-9][-a-zA-Z0-9.]*[a-zA-Z0-9][^\s<>"{}|\\^`\[\]]*'
    urls = re.findall(url_pattern, text, re.IGNORECASE)
    
    # Filter out invalid URLs
    valid_urls = []
    for url in urls:
        # Must have a domain
        if '.' not in url.split('/')[2] if len(url.split('/')) > 2 else url:
            continue
        
        # Remove trailing punctuation
        url = url.rstrip('.,;:!?)')
        
        valid_urls.append(url)
    
    return list(set(valid_urls))


def extract_emails(text: str) -> List[str]:
    """
    Extract VALID email addresses with strict validation
    
    Filters out:
    - Binary noise (s.T@.TB.TC)
    - Obfuscated patterns
    - Invalid domains
    - Test data
    
    Args:
        text: Input text to search
        
    Returns:
        List of unique VALID email addresses
    """
    # Initial broad pattern
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'
    potential_emails = re.findall(email_pattern, text)
    
    # Apply strict validation
    valid_emails = []
    for email in potential_emails:
        if is_valid_email(email):
            valid_emails.append(email.lower())
    
    return list(set(valid_emails))


def extract_phone_numbers(text: str) -> List[str]:
    """
    Extract VALID phone numbers with strict validation
    
    Filters out:
    - Repeated digits (1111111111)
    - Test numbers (0123456789)
    - Resource IDs
    - Binary artifacts
    
    Args:
        text: Input text to search
        
    Returns:
        List of unique VALID phone numbers
    """
    # Patterns for various phone formats
    phone_patterns = [
        r'\+\d{1,3}[-.\s]?\(?\d{1,4}\)?[-.\s]?\d{1,4}[-.\s]?\d{1,9}',  # International
        r'\(\d{3}\)\s*\d{3}[-.\s]?\d{4}',  # (123) 456-7890
        r'\d{3}[-.\s]\d{3}[-.\s]\d{4}',    # 123-456-7890
        r'\d{10,15}',                       # Plain digits
    ]
    
    potential_phones: Set[str] = set()
    for pattern in phone_patterns:
        found = re.findall(pattern, text)
        potential_phones.update(found)
    
    # Apply strict validation
    valid_phones = []
    for phone in potential_phones:
        if is_valid_phone(phone):
            valid_phones.append(phone)
    
    return list(set(valid_phones))


def extract_api_keys(text: str) -> List[dict]:
    """
    Extract potential API keys and tokens
    
    Args:
        text: Input text to search
        
    Returns:
        List of dictionaries with key type and value
    """
    patterns = {
        "Generic API Key": r'api[_-]?key["\s:=]+([A-Za-z0-9_\-]{20,})',
        "Generic Secret": r'secret["\s:=]+([A-Za-z0-9_\-]{20,})',
        "Generic Token": r'token["\s:=]+([A-Za-z0-9_\-]{20,})',
        "AWS Access Key": r'AKIA[0-9A-Z]{16}',
        "Google API Key": r'AIza[0-9A-Za-z\-_]{35}',
        "Firebase URL": r'https://[a-z0-9-]+\.firebaseio\.com',
    }
    
    found_keys = []
    for key_type, pattern in patterns.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            found_keys.append({
                "type": key_type,
                "value": match if isinstance(match, str) else match[0]
            })
    
    return found_keys


def extract_config_values(text: str) -> List[dict]:
    """
    Extract configuration values
    
    Args:
        text: Input text to search
        
    Returns:
        List of dictionaries with config key and value
    """
    patterns = {
        "Base URL": r'base[_-]?url["\s:=]+(["\'])(https?://[^"\']+)\1',
        "Server URL": r'server[_-]?url["\s:=]+(["\'])(https?://[^"\']+)\1',
        "Endpoint": r'endpoint["\s:=]+(["\'])([^"\']+)\1',
        "Host": r'host["\s:=]+(["\'])([^"\']+)\1',
    }
    
    config_values = []
    for config_type, pattern in patterns.items():
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            config_values.append({
                "type": config_type,
                "value": match[1] if len(match) > 1 else match
            })
    
    return config_values
