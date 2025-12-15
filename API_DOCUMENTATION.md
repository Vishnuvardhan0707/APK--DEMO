# APK Guard - API Documentation

Complete REST API reference for APK Guard backend.

**Base URL**: `http://localhost:8000/api`

---

## 📋 Table of Contents

1. [Authentication](#authentication)
2. [Upload & Analysis](#upload--analysis)
3. [Retrieve Results](#retrieve-results)
4. [Health Check](#health-check)
5. [Error Handling](#error-handling)
6. [Response Models](#response-models)

---

## 🔐 Authentication

**Current Version**: No authentication required (educational version)

**Future Versions**: May include JWT-based authentication

---

## 📤 Upload & Analysis

### POST /api/apk/analyze

Upload an APK file and perform complete static analysis.

**Endpoint**: `POST /api/apk/analyze`

**Content-Type**: `multipart/form-data`

**Request Body**:
```
file: <APK file> (required)
```

**Example Request** (cURL):
```bash
curl -X POST "http://localhost:8000/api/apk/analyze" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@/path/to/app.apk"
```

**Example Request** (JavaScript):
```javascript
const formData = new FormData();
formData.append('file', apkFile);

const response = await fetch('http://localhost:8000/api/apk/analyze', {
  method: 'POST',
  body: formData
});

const data = await response.json();
console.log(data.analysis_id);
```

**Success Response** (200 OK):
```json
{
  "analysis_id": "550e8400-e29b-41d4-a716-446655440000",
  "status": "completed",
  "message": "APK analysis completed successfully",
  "summary": {
    "app_name": "Example App",
    "package_name": "com.example.app",
    "version": "1.0.0",
    "total_permissions": 15,
    "dangerous_permissions": 3,
    "total_classes": 1250,
    "total_methods": 8500,
    "file_hash": "a1b2c3d4..."
  }
}
```

**Error Responses**:

- **400 Bad Request** - Invalid file type
```json
{
  "detail": "Invalid file type. Only .apk files are allowed."
}
```

- **500 Internal Server Error** - Analysis failed
```json
{
  "detail": "Analysis failed: <error message>"
}
```

---

## 📥 Retrieve Results

All GET endpoints require the `analysis_id` obtained from the upload endpoint.

### GET /api/apk/{analysis_id}/info

Get basic application information.

**Endpoint**: `GET /api/apk/{analysis_id}/info`

**Path Parameters**:
- `analysis_id` (string, required) - Unique analysis identifier

**Example Request**:
```bash
curl -X GET "http://localhost:8000/api/apk/550e8400-e29b-41d4-a716-446655440000/info"
```

**Success Response** (200 OK):
```json
{
  "app_name": "Example App",
  "package_name": "com.example.app",
  "version_name": "1.0.0",
  "version_code": "1",
  "min_sdk_version": "21",
  "target_sdk_version": "33",
  "file_size": "15.42 MB"
}
```

---

### GET /api/apk/{analysis_id}/permissions

Get requested permissions with dangerous permission detection.

**Endpoint**: `GET /api/apk/{analysis_id}/permissions`

**Example Response**:
```json
{
  "total_permissions": 15,
  "permissions": [
    "android.permission.INTERNET",
    "android.permission.ACCESS_NETWORK_STATE",
    "android.permission.CAMERA",
    "android.permission.READ_EXTERNAL_STORAGE",
    "android.permission.WRITE_EXTERNAL_STORAGE"
  ],
  "dangerous_permissions": [
    "android.permission.CAMERA",
    "android.permission.READ_EXTERNAL_STORAGE",
    "android.permission.WRITE_EXTERNAL_STORAGE"
  ]
}
```

---

### GET /api/apk/{analysis_id}/code

Get code analysis summary including classes, methods, and components.

**Endpoint**: `GET /api/apk/{analysis_id}/code`

**Example Response**:
```json
{
  "total_classes": 1250,
  "total_methods": 8500,
  "activities": [
    "com.example.app.MainActivity",
    "com.example.app.SettingsActivity"
  ],
  "services": [
    "com.example.app.BackgroundService"
  ],
  "receivers": [
    "com.example.app.BootReceiver"
  ],
  "providers": [
    "com.example.app.DataProvider"
  ]
}
```

---

### GET /api/apk/{analysis_id}/strings

Get extracted strings including URLs, emails, and phone numbers.

**Endpoint**: `GET /api/apk/{analysis_id}/strings`

**Example Response**:
```json
{
  "urls": [
    "https://api.example.com/v1",
    "https://www.example.com",
    "http://analytics.example.com"
  ],
  "emails": [
    "support@example.com",
    "info@example.com"
  ],
  "phone_numbers": [
    "+1-555-123-4567",
    "1-800-EXAMPLE"
  ]
}
```

---

### GET /api/apk/{analysis_id}/keys

Get detected API keys and configuration values.

**Endpoint**: `GET /api/apk/{analysis_id}/keys`

**Example Response**:
```json
{
  "api_keys": [
    {
      "type": "Google API Key",
      "value": "AIzaSyD..."
    },
    {
      "type": "AWS Access Key",
      "value": "AKIA..."
    }
  ],
  "config_values": [
    {
      "type": "Base URL",
      "value": "https://api.example.com"
    },
    {
      "type": "Server URL",
      "value": "https://server.example.com"
    }
  ]
}
```

---

### GET /api/apk/{analysis_id}/resources

Get resource summary including counts of images, layouts, and other resources.

**Endpoint**: `GET /api/apk/{analysis_id}/resources`

**Example Response**:
```json
{
  "total_resources": 450,
  "images": 125,
  "layouts": 35,
  "strings": 200,
  "drawables": 90
}
```

---

### GET /api/apk/{analysis_id}/certificate

Get certificate and signing information.

**Endpoint**: `GET /api/apk/{analysis_id}/certificate`

**Example Response**:
```json
{
  "subject": "CN=Example Developer,O=Example Inc,C=US",
  "issuer": "CN=Example Developer,O=Example Inc,C=US",
  "serial_number": "1234567890",
  "valid_from": "2023-01-01 00:00:00",
  "valid_to": "2048-01-01 00:00:00",
  "fingerprint_md5": "A1:B2:C3:D4:E5:F6:G7:H8:I9:J0:K1:L2:M3:N4:O5:P6",
  "fingerprint_sha1": "A1:B2:C3:D4:E5:F6:G7:H8:I9:J0:K1:L2:M3:N4:O5:P6:Q7:R8:S9:T0",
  "fingerprint_sha256": "A1:B2:C3:D4:E5:F6:G7:H8:I9:J0:K1:L2:M3:N4:O5:P6:Q7:R8:S9:T0:U1:V2:W3:X4:Y5:Z6:A7:B8:C9:D0:E1:F2"
}
```

---

## 🏥 Health Check

### GET /api/health

Check if the API is running and healthy.

**Endpoint**: `GET /api/health`

**Example Request**:
```bash
curl -X GET "http://localhost:8000/api/health"
```

**Success Response** (200 OK):
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "message": "APK Guard is running"
}
```

---

## ⚠️ Error Handling

### Standard Error Response

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### HTTP Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 400 | Bad Request | Invalid request (wrong file type, missing parameters) |
| 404 | Not Found | Analysis ID not found |
| 500 | Internal Server Error | Server error during processing |

### Common Errors

**Invalid File Type**:
```json
{
  "detail": "Invalid file type. Only .apk files are allowed."
}
```

**Analysis Not Found**:
```json
{
  "detail": "Analysis ID 'xxx' not found"
}
```

**Analysis Failed**:
```json
{
  "detail": "Analysis failed: <specific error>"
}
```

---

## 📊 Response Models

### AnalysisResponse

```typescript
{
  analysis_id: string;
  status: string;
  message: string;
  summary: {
    app_name: string;
    package_name: string;
    version: string;
    total_permissions: number;
    dangerous_permissions: number;
    total_classes: number;
    total_methods: number;
    file_hash: string;
  };
}
```

### AppInfoResponse

```typescript
{
  app_name: string;
  package_name: string;
  version_name: string;
  version_code: string;
  min_sdk_version: string;
  target_sdk_version: string;
  file_size: string;
}
```

### PermissionsResponse

```typescript
{
  total_permissions: number;
  permissions: string[];
  dangerous_permissions: string[];
}
```

### CodeAnalysisResponse

```typescript
{
  total_classes: number;
  total_methods: number;
  activities: string[];
  services: string[];
  receivers: string[];
  providers: string[];
}
```

### StringsResponse

```typescript
{
  urls: string[];
  emails: string[];
  phone_numbers: string[];
}
```

### KeysResponse

```typescript
{
  api_keys: Array<{
    type: string;
    value: string;
  }>;
  config_values: Array<{
    type: string;
    value: string;
  }>;
}
```

### ResourcesResponse

```typescript
{
  total_resources: number;
  images: number;
  layouts: number;
  strings: number;
  drawables: number;
}
```

### CertificateResponse

```typescript
{
  subject: string;
  issuer: string;
  serial_number: string;
  valid_from: string;
  valid_to: string;
  fingerprint_md5: string;
  fingerprint_sha1: string;
  fingerprint_sha256: string;
}
```

### HealthResponse

```typescript
{
  status: string;
  version: string;
  message: string;
}
```

---

## 🔄 API Workflow

### Complete Analysis Workflow

```
1. Upload APK
   POST /api/apk/analyze
   ↓
   Receive analysis_id

2. Retrieve Specific Data (as needed)
   GET /api/apk/{analysis_id}/info
   GET /api/apk/{analysis_id}/permissions
   GET /api/apk/{analysis_id}/code
   GET /api/apk/{analysis_id}/strings
   GET /api/apk/{analysis_id}/keys
   GET /api/apk/{analysis_id}/resources
   GET /api/apk/{analysis_id}/certificate

3. Repeat for New APK
   POST /api/apk/analyze (new file)
```

---

## 🧪 Testing the API

### Using Swagger UI

Visit: `http://localhost:8000/docs`

1. Click on any endpoint
2. Click "Try it out"
3. Fill in parameters
4. Click "Execute"
5. View response

### Using cURL

**Upload APK**:
```bash
curl -X POST "http://localhost:8000/api/apk/analyze" \
  -F "file=@app.apk" \
  -o response.json

# Extract analysis_id
ANALYSIS_ID=$(cat response.json | jq -r '.analysis_id')
```

**Get Info**:
```bash
curl -X GET "http://localhost:8000/api/apk/$ANALYSIS_ID/info"
```

### Using Python

```python
import requests

# Upload APK
with open('app.apk', 'rb') as f:
    files = {'file': f}
    response = requests.post('http://localhost:8000/api/apk/analyze', files=files)
    data = response.json()
    analysis_id = data['analysis_id']

# Get permissions
response = requests.get(f'http://localhost:8000/api/apk/{analysis_id}/permissions')
permissions = response.json()
print(permissions)
```

### Using JavaScript

```javascript
// Upload APK
const formData = new FormData();
formData.append('file', apkFile);

const uploadResponse = await fetch('http://localhost:8000/api/apk/analyze', {
  method: 'POST',
  body: formData
});

const { analysis_id } = await uploadResponse.json();

// Get code analysis
const codeResponse = await fetch(`http://localhost:8000/api/apk/${analysis_id}/code`);
const codeData = await codeResponse.json();
console.log(codeData);
```

---

## 📝 Rate Limiting

**Current Version**: No rate limiting

**Recommended for Production**:
- 10 uploads per hour per IP
- 100 GET requests per minute per IP

---

## 🔒 Security Considerations

### File Upload
- ✅ Only `.apk` files accepted
- ✅ Max file size: 100MB
- ✅ File validation before processing

### Data Storage
- ✅ In-memory storage (temporary)
- ✅ No persistent database
- ✅ Analysis data expires after 1 hour

### API Security
- ✅ CORS enabled for specified origins
- ✅ Input validation on all endpoints
- ✅ Error messages don't expose internals

---

## 📚 Additional Resources

- **Interactive API Docs**: http://localhost:8000/docs
- **ReDoc Documentation**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

---

**APK Guard API v1.0.0** | Educational & Research Use Only
