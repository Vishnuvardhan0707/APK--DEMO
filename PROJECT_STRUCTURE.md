# APK Guard - Project Structure

```
apk-guard/
│
├── 📄 README.md                    # Main project documentation
├── 📄 QUICKSTART.md                # Quick start guide
├── 🔧 setup.bat                    # Automated setup script (Windows)
├── ▶️ start-backend.bat            # Backend startup script
├── ▶️ start-frontend.bat           # Frontend startup script
│
├── 🐍 apk-guard-backend/           # FastAPI Backend
│   ├── 📄 README.md                # Backend documentation
│   ├── 📄 requirements.txt         # Python dependencies
│   │
│   └── app/                        # Application code
│       ├── 📄 main.py              # FastAPI app entry point
│       │
│       ├── core/                   # Core configuration
│       │   └── 📄 config.py        # Settings and config
│       │
│       ├── api/                    # API layer
│       │   └── 📄 routes.py        # All API endpoints
│       │
│       ├── services/               # Business logic
│       │   ├── 📄 apk_upload.py           # Upload handling
│       │   ├── 📄 manifest_parser.py      # Manifest extraction
│       │   ├── 📄 permission_extractor.py # Permission analysis
│       │   ├── 📄 code_analyzer.py        # Code analysis
│       │   ├── 📄 url_email_extractor.py  # String extraction
│       │   ├── 📄 resource_extractor.py   # Resource analysis
│       │   ├── 📄 certificate_info.py     # Certificate extraction
│       │   └── 📄 library_detector.py     # Library detection
│       │
│       ├── utils/                  # Utilities
│       │   ├── 📄 file_handler.py  # File operations
│       │   └── 📄 string_search.py # Pattern matching
│       │
│       └── schemas/                # Data models
│           └── 📄 response_models.py # Pydantic models
│
└── 🌐 apk-guard-frontend/          # Vite Frontend
    ├── 📄 README.md                # Frontend documentation
    ├── 📄 package.json             # Node dependencies
    ├── 📄 index.html               # Main HTML structure
    ├── 🎨 style.css                # Complete styling
    └── 📄 main.js                  # Application logic
```

---

## File Descriptions

### Root Level

| File | Purpose |
|------|---------|
| `README.md` | Complete project overview and documentation |
| `QUICKSTART.md` | Step-by-step setup and usage guide |
| `setup.bat` | Automated setup for both backend and frontend |
| `start-backend.bat` | Quick backend server startup |
| `start-frontend.bat` | Quick frontend server startup |

### Backend (`apk-guard-backend/`)

#### Core Files
| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies |
| `app/main.py` | FastAPI application entry point |
| `app/core/config.py` | Application configuration and settings |

#### API Layer
| File | Purpose |
|------|---------|
| `app/api/routes.py` | All API endpoints (POST /analyze, GET endpoints) |

#### Services (Business Logic)
| File | Purpose |
|------|---------|
| `apk_upload.py` | APK file upload and storage management |
| `manifest_parser.py` | AndroidManifest.xml parsing |
| `permission_extractor.py` | Permission extraction and categorization |
| `code_analyzer.py` | Code structure analysis (classes, methods) |
| `url_email_extractor.py` | String extraction (URLs, emails, phones) |
| `resource_extractor.py` | Resource analysis (images, layouts) |
| `certificate_info.py` | Certificate and signing information |
| `library_detector.py` | Third-party library detection |

#### Utilities
| File | Purpose |
|------|---------|
| `file_handler.py` | File operations (save, hash, cleanup) |
| `string_search.py` | Pattern matching (regex for URLs, keys, etc.) |

#### Schemas
| File | Purpose |
|------|---------|
| `response_models.py` | Pydantic models for API responses |

### Frontend (`apk-guard-frontend/`)

| File | Purpose |
|------|---------|
| `package.json` | Node.js dependencies and scripts |
| `index.html` | Main HTML structure and layout |
| `style.css` | Complete styling (dark theme, gradients) |
| `main.js` | Application logic (upload, API calls, rendering) |

---

## Architecture Flow

```
┌─────────────────────────────────────────────────────────────┐
│                        USER                                  │
│                          ↓                                   │
│                   Web Browser                                │
│                  (localhost:5173)                            │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                    FRONTEND (Vite)                           │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ index.html │  │ style.css  │  │  main.js   │            │
│  └────────────┘  └────────────┘  └────────────┘            │
│         Upload APK → Fetch API → Display Results            │
└─────────────────────────────────────────────────────────────┘
                           ↓ HTTP/JSON
┌─────────────────────────────────────────────────────────────┐
│                   BACKEND (FastAPI)                          │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                  API Routes                          │   │
│  │  POST /api/apk/analyze                              │   │
│  │  GET  /api/apk/{id}/info                            │   │
│  │  GET  /api/apk/{id}/permissions                     │   │
│  │  GET  /api/apk/{id}/code                            │   │
│  │  GET  /api/apk/{id}/strings                         │   │
│  │  GET  /api/apk/{id}/keys                            │   │
│  │  GET  /api/apk/{id}/resources                       │   │
│  │  GET  /api/apk/{id}/certificate                     │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                   Services                           │   │
│  │  • APK Upload      • Manifest Parser                │   │
│  │  • Permissions     • Code Analyzer                  │   │
│  │  • Strings         • Resources                      │   │
│  │  • Certificate     • Libraries                      │   │
│  └──────────────────────────────────────────────────────┘   │
│                           ↓                                  │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                 Androguard                           │   │
│  │           (APK Analysis Engine)                      │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                           ↓
┌─────────────────────────────────────────────────────────────┐
│                   APK File Analysis                          │
│  • Manifest  • Permissions  • Code  • Resources             │
│  • Strings   • Keys         • Certificate                   │
└─────────────────────────────────────────────────────────────┘
```

---

## Data Flow

### 1. Upload Flow
```
User selects APK
    ↓
Frontend validates file
    ↓
POST /api/apk/analyze
    ↓
Backend saves file
    ↓
All services analyze APK
    ↓
Results stored in memory
    ↓
analysis_id + summary returned
    ↓
Frontend displays dashboard
```

### 2. Retrieve Flow
```
User clicks section button
    ↓
GET /api/apk/{id}/{section}
    ↓
Backend retrieves stored data
    ↓
JSON response returned
    ↓
Frontend renders section
```

---

## Technology Stack

### Backend
- **Language**: Python 3.8+
- **Framework**: FastAPI
- **Analysis**: Androguard
- **Server**: Uvicorn
- **Validation**: Pydantic

### Frontend
- **Build Tool**: Vite
- **Languages**: HTML5, CSS3, JavaScript ES6+
- **HTTP**: Fetch API
- **Styling**: Vanilla CSS (no frameworks)

---

## Key Features by Module

### Backend Services

| Service | Features |
|---------|----------|
| **APK Upload** | File validation, storage, hash calculation |
| **Manifest Parser** | Package info, versions, components |
| **Permission Extractor** | All permissions, dangerous detection |
| **Code Analyzer** | Classes, methods, activities, services |
| **String Extractor** | URLs, emails, phone numbers |
| **Key Detector** | API keys, config values, secrets |
| **Resource Extractor** | Images, layouts, drawables count |
| **Certificate Info** | Subject, issuer, fingerprints |
| **Library Detector** | Third-party SDK detection |

### Frontend Components

| Component | Features |
|-----------|----------|
| **Upload Section** | File input, validation, progress |
| **Dashboard** | Summary card, section buttons |
| **Results Display** | Dynamic rendering per section |
| **UI/UX** | Dark theme, animations, responsive |

---

## Security Layers

```
┌─────────────────────────────────────┐
│   File Validation (.apk only)      │
├─────────────────────────────────────┤
│   Size Limit (100MB)                │
├─────────────────────────────────────┤
│   Static Analysis Only              │
├─────────────────────────────────────┤
│   No Code Execution                 │
├─────────────────────────────────────┤
│   Read-Only Operations              │
├─────────────────────────────────────┤
│   In-Memory Storage (No DB)         │
└─────────────────────────────────────┘
```

---

## Deployment Architecture

### Development
```
Backend: localhost:8000 (Uvicorn --reload)
Frontend: localhost:5173 (Vite dev server)
```

### Production (Future)
```
Backend: Gunicorn + Uvicorn workers
Frontend: Static build (npm run build)
Reverse Proxy: Nginx
HTTPS: Let's Encrypt
```

---

**APK Guard v1.0.0** | Modular • Secure • Educational
