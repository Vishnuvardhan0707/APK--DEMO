# 🚀 APK Guard - Quick Start Guide

Get APK Guard up and running in minutes!

---

## ⚡ Automated Setup (Recommended)

### Windows Users

Simply double-click: **`setup.bat`**

This will automatically:
1. ✅ Create Python virtual environment
2. ✅ Install backend dependencies
3. ✅ Install frontend dependencies

---

## 🎯 Manual Setup

### Step 1: Backend Setup

```bash
# Navigate to backend directory
cd apk-guard-backend

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Frontend Setup

```bash
# Navigate to frontend directory
cd apk-guard-frontend

# Install dependencies
npm install
```

---

## ▶️ Running the Application

### Option 1: Using Startup Scripts (Windows)

**Terminal 1 - Backend:**
```bash
# Double-click or run:
start-backend.bat
```

**Terminal 2 - Frontend:**
```bash
# Double-click or run:
start-frontend.bat
```

### Option 2: Manual Start

**Terminal 1 - Backend:**
```bash
cd apk-guard-backend
venv\Scripts\activate
uvicorn app.main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd apk-guard-frontend
npm run dev
```

---

## 🌐 Access the Application

Once both servers are running:

- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

---

## 📱 Using APK Guard

### 1. Upload APK
1. Open http://localhost:5173 in your browser
2. Click **"Choose APK File"**
3. Select an `.apk` file
4. Click **"Analyze APK"**
5. Wait for analysis to complete (usually 5-30 seconds)

### 2. View Results
After analysis, click any section button:
- **Information** - App details
- **Permissions** - Permission analysis
- **Code Info** - Code structure
- **Strings** - URLs, emails, phones
- **API Keys** - Detected keys
- **Resources** - Resource summary
- **Certificate** - Signing info

### 3. New Analysis
Click **"🔄 New Analysis"** to analyze another APK

---

## ✅ Verification Checklist

Before uploading an APK, verify:

- [ ] Backend server is running (http://localhost:8000)
- [ ] Frontend server is running (http://localhost:5173)
- [ ] Both terminals show no errors
- [ ] You can access the web interface

---

## 🐛 Common Issues

### Backend Won't Start

**Problem**: `ModuleNotFoundError`
```bash
# Solution: Reinstall dependencies
cd apk-guard-backend
venv\Scripts\activate
pip install -r requirements.txt
```

**Problem**: `Port 8000 already in use`
```bash
# Solution: Use different port
uvicorn app.main:app --reload --port 8001

# Update frontend main.js:
const API_BASE_URL = 'http://localhost:8001/api';
```

### Frontend Won't Start

**Problem**: `npm: command not found`
```bash
# Solution: Install Node.js from https://nodejs.org
```

**Problem**: Dependencies not installed
```bash
# Solution:
cd apk-guard-frontend
npm install
```

### Connection Error

**Problem**: Frontend can't connect to backend

**Solution**:
1. Verify backend is running on port 8000
2. Check browser console for CORS errors
3. Ensure both servers are running

---

## 📊 Test with Sample APK

Don't have an APK? Download any legitimate app:
1. Visit APKMirror or APKPure
2. Download any free app APK
3. Upload to APK Guard
4. Explore the analysis results

---

## 🎓 Learning Path

### Beginner
1. Upload a simple APK
2. Explore the Information section
3. Check Permissions
4. View Resources

### Intermediate
1. Analyze Code structure
2. Extract Strings
3. Check Certificate info

### Advanced
1. Detect API keys
2. Identify third-party libraries
3. Compare multiple APKs
4. Understand security implications

---

## 🔧 Development Tips

### Backend Development
```bash
# Run with auto-reload
uvicorn app.main:app --reload

# View logs in terminal
# Edit files in app/ directory
# API auto-updates on save
```

### Frontend Development
```bash
# Run dev server
npm run dev

# Edit HTML/CSS/JS
# Browser auto-refreshes on save
```

### API Testing
Visit http://localhost:8000/docs for interactive API testing

---

## 📚 Next Steps

1. ✅ Read the main [README.md](README.md)
2. ✅ Explore [Backend README](apk-guard-backend/README.md)
3. ✅ Explore [Frontend README](apk-guard-frontend/README.md)
4. ✅ Check API documentation at `/docs`
5. ✅ Customize the configuration
6. ✅ Experiment with different APKs

---

## 🎯 Quick Commands Reference

### Backend
```bash
# Setup
cd apk-guard-backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Run
uvicorn app.main:app --reload

# Test
curl http://localhost:8000/api/health
```

### Frontend
```bash
# Setup
cd apk-guard-frontend
npm install

# Run
npm run dev

# Build
npm run build
```

---

## 💡 Pro Tips

1. **Keep terminals open** - Don't close the terminal windows while using the app
2. **Check logs** - Watch terminal output for errors
3. **Use API docs** - Test endpoints at http://localhost:8000/docs
4. **Browser DevTools** - Press F12 to see network requests
5. **Start backend first** - Always start backend before frontend

---

## 🆘 Getting Help

If you encounter issues:

1. Check terminal output for error messages
2. Verify all dependencies are installed
3. Ensure correct Python/Node.js versions
4. Review the troubleshooting sections in READMEs
5. Check that ports 8000 and 5173 are available

---

## ⚠️ Important Reminders

- **Educational Use Only** - This tool is for learning and research
- **Static Analysis** - No code execution or exploitation
- **Ethical Use** - Only analyze APKs you have permission to analyze
- **No Private Data** - Tool only extracts publicly embedded information

---

## 🎉 You're Ready!

You now have everything you need to start analyzing APK files with APK Guard.

**Happy Analyzing! 🛡️**

---

**APK Guard v1.0.0** | Educational & Research Use Only
