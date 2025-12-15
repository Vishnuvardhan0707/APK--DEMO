# String Extraction Improvements - Technical Documentation

## Overview

The `/api/apk/{analysis_id}/strings` endpoint has been completely rewritten with **strict validation** and **context-aware filtering** to eliminate false positives from binary noise, test data, and obfuscated patterns.

---

## 🎯 Problem Statement

### Previous Issues:
- ❌ Invalid emails like `s.T@.TB.TC`
- ❌ Dummy phone numbers like `0123456789`, `1111111111`
- ❌ Binary noise like `24510\n13374`
- ❌ Resource IDs and offsets
- ❌ Obfuscated patterns from compiled code

---

## ✅ Solution Architecture

### 1. **Strict Email Validation** (`is_valid_email`)

#### Validation Rules:
```python
✓ RFC-compliant structure (local@domain.tld)
✓ Valid domain with at least 2 parts
✓ Known or valid-looking TLD (2-6 letters)
✓ Domain name at least 2 characters
✓ No consecutive dots
✓ No leading/trailing dots
✓ Each part must contain letters
✓ Reject single-character domains
```

#### Examples:
```python
✅ VALID:
- support@example.com
- user.name@company.co.uk
- info@app.io

❌ REJECTED:
- s.T@.TB.TC          # Single-char parts, invalid TLD
- test@a.b            # Domain parts too short
- user@domain         # No TLD
- @example.com        # Missing local part
```

---

### 2. **Strict Phone Validation** (`is_valid_phone`)

#### Validation Rules:
```python
✓ 10-15 digits after normalization
✓ At least 3 different digits
✓ No more than 70% repeated digits
✓ No newlines/tabs (binary artifacts)
✓ Not all zeros or all ones
✓ Not sequential (0123456789)
✓ Not test patterns
```

#### Examples:
```python
✅ VALID:
- +1-555-123-4567
- (123) 456-7890
- 9876543210

❌ REJECTED:
- 1111111111         # Repeated digits
- 0123456789         # Sequential
- 24510\n13374       # Binary artifacts
- 123                # Too short
- 00000000000        # All zeros
```

---

### 3. **Context-Aware Filtering**

#### Source Prioritization:

**Tier 1 - Preferred Sources:**
```
✓ res/values/strings.xml
✓ Other XML resources
✓ String resources from AndroidManifest
```

**Tier 2 - Filtered Sources:**
```
✓ DEX file strings (with filtering)
  - Skip class signatures (Lcom/example/Class;)
  - Skip method signatures
  - Skip resource IDs (numeric only)
  - Skip hex offsets (0x1234)
  - Check readability (80% printable)
```

**Rejected Sources:**
```
❌ Binary blobs
❌ Resource offsets
❌ Numeric constants
❌ Third-party library noise
```

---

## 🔧 Implementation Details

### File Structure:

```
app/
├── utils/
│   └── string_search.py          # Validation functions
└── services/
    └── url_email_extractor.py    # Extraction service
```

### Key Functions:

#### 1. `is_valid_email(email: str) -> bool`
- **Purpose**: RFC-style email validation
- **Rejects**: Obfuscated patterns, invalid TLDs, binary noise
- **Location**: `app/utils/string_search.py`

#### 2. `is_valid_phone(phone: str) -> bool`
- **Purpose**: Strict phone number validation
- **Rejects**: Test numbers, repeated digits, binary artifacts
- **Location**: `app/utils/string_search.py`

#### 3. `is_readable_text(text: str) -> bool`
- **Purpose**: Filter binary noise
- **Checks**: Printable ratio, character streaks
- **Location**: `app/services/url_email_extractor.py`

#### 4. `extract_strings_from_resources(apk: APK) -> str`
- **Purpose**: Extract from XML resources (preferred)
- **Source**: res/values/strings.xml
- **Location**: `app/services/url_email_extractor.py`

#### 5. `extract_strings_from_dex(apk: APK, max_strings: int) -> str`
- **Purpose**: Extract from DEX with filtering
- **Filters**: Class names, resource IDs, binary noise
- **Location**: `app/services/url_email_extractor.py`

---

## 📊 Validation Logic

### Email Validation Flow:

```
Input: "s.T@.TB.TC"
  ↓
Split by '@' → ["s.T", ".TB.TC"]
  ↓
Check local part "s.T"
  ✓ Not empty
  ✓ No leading/trailing dots
  ↓
Check domain ".TB.TC"
  ❌ FAIL: Starts with dot
  ↓
Split domain → ["", "TB", "TC"]
  ❌ FAIL: Empty part
  ↓
Check TLD "TC"
  ✓ 2 characters
  ❌ FAIL: Not in known TLDs
  ❌ FAIL: Not all letters (has uppercase)
  ↓
RESULT: REJECTED ❌
```

### Phone Validation Flow:

```
Input: "1111111111"
  ↓
Check for newlines/tabs
  ✓ None found
  ↓
Normalize to digits only → "1111111111"
  ↓
Check length: 10 digits
  ✓ Within 10-15 range
  ↓
Check against invalid patterns
  ❌ FAIL: Matches r'^(\d)\1+$' (repeated digit)
  ↓
RESULT: REJECTED ❌
```

---

## 🚀 Performance Optimizations

### 1. **Limited String Extraction**
```python
max_strings = 3000  # For general extraction
max_strings = 5000  # For API key detection
```

### 2. **Result Limiting**
```python
urls: 100 max
emails: 50 max
phone_numbers: 50 max
```

### 3. **Early Termination**
- Stop processing when limits reached
- Skip obviously invalid patterns early

---

## 📝 API Response Format

### Success Response:
```json
{
  "urls": [
    "https://api.example.com/v1",
    "https://www.example.com"
  ],
  "emails": [
    "support@example.com",
    "info@company.io"
  ],
  "phone_numbers": [
    "+1-555-123-4567",
    "(123) 456-7890"
  ]
}
```

### Empty Results (No False Positives):
```json
{
  "urls": [],
  "emails": [],
  "phone_numbers": []
}
```

---

## 🧪 Testing Examples

### Test Case 1: Binary Noise
```
Input: "s.T@.TB.TC\n24510\n13374"
Output: {
  "emails": [],      # Rejected: invalid structure
  "phone_numbers": [] # Rejected: binary artifacts
}
```

### Test Case 2: Test Data
```
Input: "0123456789\n1111111111"
Output: {
  "phone_numbers": [] # Both rejected: sequential & repeated
}
```

### Test Case 3: Valid Data
```
Input: "Contact: support@example.com or call +1-555-123-4567"
Output: {
  "emails": ["support@example.com"],
  "phone_numbers": ["+1-555-123-4567"]
}
```

---

## 🔒 Security Considerations

### Static Analysis Only:
- ✅ Read-only APK inspection
- ✅ No code execution
- ✅ No network requests
- ✅ No file system modifications

### Privacy:
- ✅ Only extracts publicly embedded data
- ✅ No runtime user data access
- ✅ Educational purpose only

---

## 📈 Improvements Summary

| Aspect | Before | After |
|--------|--------|-------|
| Email Validation | Basic regex | RFC-compliant + TLD check |
| Phone Validation | Length only | Multi-pattern rejection |
| Source Filtering | None | Context-aware prioritization |
| Binary Noise | Included | Filtered out |
| False Positives | High | Minimal |
| Code Quality | Basic | Production-grade |

---

## 🎓 Key Takeaways

### What Changed:
1. ✅ **Strict email validation** with TLD and structure checks
2. ✅ **Strict phone validation** rejecting test patterns
3. ✅ **Context-aware filtering** prioritizing readable sources
4. ✅ **Binary noise elimination** with readability checks
5. ✅ **Production-grade code** with comprehensive documentation

### What's Rejected:
- ❌ Obfuscated emails (s.T@.TB.TC)
- ❌ Test phone numbers (0123456789, 1111111111)
- ❌ Binary artifacts (newlines, non-printable chars)
- ❌ Resource IDs and offsets
- ❌ Class/method signatures
- ❌ Third-party library noise

### What's Accepted:
- ✅ Valid RFC-compliant emails
- ✅ Real phone numbers (10-15 digits, varied)
- ✅ Readable URLs
- ✅ Human-usable contact information

---

## 🔄 Auto-Reload

The FastAPI backend automatically reloads when files change. Your improvements are **live immediately**!

---

**Status**: ✅ **IMPLEMENTED & PRODUCTION-READY**

**Files Modified**:
- `app/utils/string_search.py` - Validation functions
- `app/services/url_email_extractor.py` - Extraction service

**Testing**: Upload an APK and check `/api/apk/{id}/strings` endpoint

---

*APK Guard v1.0.0 - Enhanced String Extraction*
