# 🛡️ APK Guard

**Educational APK Static Analysis Platform**

A secure, modular, and production-ready system for performing comprehensive static analysis on Android APK files using free and open-source tools.

---

## 📋 Overview

APK Guard is designed for educational and research purposes to safely extract publicly embedded information from Android APK files. The platform performs **read-only static analysis only** - no exploitation, no dynamic attacks, and no access to private user data.

### Key Features

✅ **Complete Static Analysis**
- Manifest parsing and component extraction
- Permission analysis with dangerous permission detection
- Code structure analysis (classes, methods, components)
- String extraction (URLs, emails, phone numbers)
- API key and configuration detection
- Resource analysis (images, layouts, strings)
- Certificate and signing information
- Third-party library detection

✅ **Modern Architecture**
- Clean separation of concerns
- Modular backend services
- RESTful API design
- Interactive web dashboard

✅ **Security-First**
- Static analysis only
- No code execution
- No private data access
- Educational use only

---

## 🏗️ Architecture

### Backend (FastAPI + Python)
- **Framework**: FastAPI
- **Analysis Engine**: Androguard
- **API Design**: REST with JSON responses
- **Storage**: In-memory (expandable)

### Frontend (Vite + Vanilla JS)
- **Build Tool**: Vite
- **UI**: HTML5 + CSS3 + JavaScript
- **Design**: Modern dark theme with gradients
- **Responsive**: Mobile-friendly layout

---

## 📁 Project Structure

```
apk-guard/
├── apk-guard-backend/          # FastAPI Backend
│   ├── requirements.txt
│   ├── README.md
│   └── app/
│       ├── main.py            # Application entry point
│       ├── core/              # Configuration
│       ├── api/               # API routes
│       ├── services/          # Business logic
│       ├── utils/             # Utilities
│       └── schemas/           # Response models
│
└── apk-guard-frontend/         # Vite Frontend
    ├── package.json
    ├── README.md
    ├── index.html             # Main HTML
    ├── style.css              # Styling
    └── main.js                # Application logic
```

---

## 🚀 Quick Start

### Prerequisites

- **Python 3.8+** (for backend)
- **Node.js 16+** (for frontend)
- **pip** (Python package manager)
- **npm** (Node package manager)

### Backend Setup

```bash
# Navigate to backend directory
cd apk-guard-backend

# Create virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend will be available at: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

### Frontend Setup

```bash
# Navigate to frontend directory
cd apk-guard-frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at: **http://localhost:5173**

---

## 🔌 API Endpoints

### Upload & Analysis

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/apk/analyze` | Upload APK and perform full analysis |

### Retrieve Results

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/apk/{id}/info` | Basic app information |
| GET | `/api/apk/{id}/permissions` | Requested permissions |
| GET | `/api/apk/{id}/code` | Code analysis summary |
| GET | `/api/apk/{id}/strings` | URLs, emails, phone numbers |
| GET | `/api/apk/{id}/keys` | API keys and config values |
| GET | `/api/apk/{id}/resources` | Resource summary |
| GET | `/api/apk/{id}/certificate` | Certificate information |
| GET | `/api/health` | Health check |

---

## 💻 Usage Workflow

### 1. Upload APK
- Open the web interface
- Click "Choose APK File"
- Select an `.apk` file
- Click "Analyze APK"

### 2. View Summary
- Analysis completes automatically
- Summary card shows key metrics
- Dashboard buttons appear

### 3. Explore Sections
Click any button to view specific analysis:
- **Information**: App details and versions
- **Permissions**: All permissions (dangerous highlighted)
- **Code Info**: Classes, methods, components
- **Strings**: Extracted URLs, emails, phones
- **API Keys**: Detected keys and configs
- **Resources**: Resource counts
- **Certificate**: Signing information

### 4. New Analysis
- Click "🔄 New Analysis" to start over

---

## 🎨 Design Highlights

### Modern UI/UX
- **Dark Theme**: Easy on the eyes
- **Gradients**: Premium visual appeal
- **Animations**: Smooth transitions
- **Responsive**: Works on all devices

### Color Palette
- Primary: Indigo gradient (#6366f1 → #764ba2)
- Success: Green (#10b981)
- Danger: Red (#ef4444)
- Warning: Amber (#f59e0b)

---

## 🔒 Security & Ethics

### ⚠️ Important Guidelines

**This tool is for educational and research purposes ONLY.**

✅ **Allowed:**
- Static analysis of APK files
- Extracting publicly embedded data
- Educational research
- Security awareness training

❌ **NOT Allowed:**
- Exploitation or hacking
- Accessing private user data
- Malicious use
- Unauthorized analysis

### Ethical Constraints
- Read-only analysis
- No code execution
- No server attacks
- No privacy violations

---

## 🛠️ Technology Stack

### Backend
| Technology | Purpose |
|------------|---------|
| FastAPI | Web framework |
| Androguard | APK analysis |
| Uvicorn | ASGI server |
| Pydantic | Data validation |
| Python 3.8+ | Runtime |

### Frontend
| Technology | Purpose |
|------------|---------|
| Vite | Build tool |
| HTML5 | Structure |
| CSS3 | Styling |
| JavaScript ES6+ | Logic |
| Fetch API | HTTP requests |

---

## 📊 Analysis Capabilities

### Manifest Analysis
- Package name and app name
- Version information
- SDK versions (min, target, max)
- Activities, services, receivers, providers

### Permission Analysis
- All requested permissions
- Dangerous permission detection
- Permission categorization

### Code Analysis
- Total classes and methods
- Android components
- Package structure

### String Extraction
- URLs (HTTP/HTTPS)
- Email addresses
- Phone numbers

### Security Analysis
- API key detection (AWS, Google, Firebase, etc.)
- Configuration values
- Hardcoded secrets

### Resource Analysis
- Images (PNG, JPG, WebP)
- Layouts (XML)
- Drawables
- String resources

### Certificate Analysis
- Subject and issuer
- Validity period
- Serial number
- Fingerprints (MD5, SHA-1, SHA-256)

### Library Detection
- Google Play Services
- Firebase
- Facebook SDK
- Common third-party libraries

---

## 🧪 Testing

### Test with Sample APK

1. Download any legitimate APK file
2. Upload through the web interface
3. Verify all analysis sections work
4. Check data accuracy

### API Testing

Use the interactive API docs at `/docs`:
1. Upload APK via POST endpoint
2. Copy the `analysis_id`
3. Test each GET endpoint
4. Verify JSON responses

---

## 🐛 Troubleshooting

### Backend Issues

**Import Errors:**
```bash
# Ensure you're in the correct directory
cd apk-guard-backend
python -m uvicorn app.main:app --reload
```

**Port Already in Use:**
```bash
uvicorn app.main:app --reload --port 8001
```

**Module Not Found:**
```bash
pip install -r requirements.txt
```

### Frontend Issues

**Backend Connection Error:**
- Verify backend is running on port 8000
- Check CORS configuration
- Ensure no firewall blocking

**Build Errors:**
```bash
rm -rf node_modules package-lock.json
npm install
```

**Port Conflict:**
```bash
npm run dev -- --port 3000
```

---

## 📈 Future Enhancements

Potential improvements (not included in current version):

- [ ] Database integration for persistent storage
- [ ] User authentication and authorization
- [ ] Analysis history and comparison
- [ ] Export reports (PDF, JSON)
- [ ] Batch APK analysis
- [ ] Advanced malware detection
- [ ] Decompiled code viewer
- [ ] Network traffic analysis
- [ ] Docker containerization
- [ ] CI/CD pipeline

---

## 📝 License

**Educational and Research Use Only**

This software is provided for educational purposes. Users are responsible for ensuring their use complies with applicable laws and regulations.

---

## 👥 Contributing

This is an educational project. Contributions should maintain:
- Clean, readable code
- Modular architecture
- Security-first approach
- Comprehensive documentation

---

## 📧 Support

For issues or questions:
1. Check the README files in each directory
2. Review API documentation at `/docs`
3. Verify all dependencies are installed
4. Ensure both backend and frontend are running

---

## 🙏 Acknowledgments

Built with:
- **FastAPI** - Modern Python web framework
- **Androguard** - Android app analysis framework
- **Vite** - Next generation frontend tooling
- **Inter Font** - Beautiful typography

---

## ⚡ Version

**APK Guard v1.0.0**

Initial release with complete static analysis capabilities.

---

**Made with 🛡️ for Educational Purposes**

*Remember: Use responsibly and ethically!*
