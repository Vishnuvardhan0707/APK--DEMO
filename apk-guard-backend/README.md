# APK Guard Backend

Educational APK Static Analysis Platform - Backend API

## Overview

APK Guard is a secure, modular, and production-ready backend system for performing read-only static analysis on Android APK files using open-source tools.

## Features

- ✅ Single upload endpoint for complete APK analysis
- ✅ Multiple GET endpoints for retrieving specific analysis results
- ✅ Manifest parsing (package info, versions, components)
- ✅ Permission extraction with dangerous permission detection
- ✅ Code analysis (classes, methods, activities, services)
- ✅ String extraction (URLs, emails, phone numbers)
- ✅ API key and configuration detection
- ✅ Resource analysis (images, layouts, strings)
- ✅ Certificate and signing information
- ✅ Third-party library detection

## Tech Stack

- **Python 3.8+**
- **FastAPI** - Modern web framework
- **Androguard** - APK analysis library
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

## Project Structure

```
apk-guard-backend/
├── requirements.txt
└── app/
    ├── main.py                 # FastAPI application entry point
    ├── core/
    │   └── config.py          # Configuration and settings
    ├── api/
    │   └── routes.py          # API endpoints
    ├── services/
    │   ├── apk_upload.py      # Upload and storage handling
    │   ├── manifest_parser.py # Manifest extraction
    │   ├── permission_extractor.py # Permission analysis
    │   ├── code_analyzer.py   # Code structure analysis
    │   ├── url_email_extractor.py # String extraction
    │   ├── resource_extractor.py # Resource analysis
    │   ├── certificate_info.py # Certificate extraction
    │   └── library_detector.py # Library detection
    ├── utils/
    │   ├── file_handler.py    # File operations
    │   └── string_search.py   # Pattern matching
    └── schemas/
        └── response_models.py # Pydantic models
```

## Installation

### 1. Create Virtual Environment (Recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 2. Install Dependencies

```bash
cd apk-guard-backend
pip install -r requirements.txt
```

## Running the Server

### Development Mode

```bash
# From the apk-guard-backend directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Mode

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 4
```

The server will start at: `http://localhost:8000`

## API Endpoints

### Upload and Analysis

**POST** `/api/apk/analyze`
- Upload APK file and perform complete analysis
- Returns `analysis_id` and summary

### Retrieve Results

**GET** `/api/apk/{analysis_id}/info`
- Basic app information

**GET** `/api/apk/{analysis_id}/permissions`
- Requested permissions

**GET** `/api/apk/{analysis_id}/code`
- Code analysis summary

**GET** `/api/apk/{analysis_id}/strings`
- Extracted URLs, emails, phone numbers

**GET** `/api/apk/{analysis_id}/keys`
- Detected API keys and config values

**GET** `/api/apk/{analysis_id}/resources`
- Resource summary

**GET** `/api/apk/{analysis_id}/certificate`
- Certificate and signing information

**GET** `/api/health`
- Health check

## API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Configuration

Edit `app/core/config.py` to customize:
- Upload directory
- Max file size
- CORS origins
- Analysis TTL

## Security & Ethics

⚠️ **Important**: This tool is for educational and research purposes only.

- ✅ Static analysis only
- ✅ Extracts publicly embedded data
- ❌ No exploitation or hacking
- ❌ No private user data access
- ❌ No dynamic analysis or execution

## Troubleshooting

### Import Errors

If you encounter import errors, ensure you're running from the correct directory:

```bash
# Should be in apk-guard-backend directory
python -m uvicorn app.main:app --reload
```

### Port Already in Use

Change the port number:

```bash
uvicorn app.main:app --reload --port 8001
```

## License

Educational and research use only.

## Author

APK Guard Development Team
