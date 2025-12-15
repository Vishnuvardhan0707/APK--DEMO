@echo off
echo Starting APK Guard Frontend...
echo.

cd apk-guard-frontend

if not exist node_modules (
    echo Error: Dependencies not installed!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

echo Frontend server starting on http://localhost:5173
echo.
echo Make sure the backend is running on http://localhost:8000
echo.
echo Press Ctrl+C to stop the server
echo.

npm run dev
