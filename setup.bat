@echo off
echo ========================================
echo APK Guard - Quick Start Script
echo ========================================
echo.

echo [1/4] Setting up Backend...
cd apk-guard-backend

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing backend dependencies...
pip install -r requirements.txt

echo.
echo [2/4] Backend setup complete!
echo.
echo To start the backend server, run:
echo   cd apk-guard-backend
echo   venv\Scripts\activate
echo   uvicorn app.main:app --reload
echo.

cd ..

echo [3/4] Setting up Frontend...
cd apk-guard-frontend

echo Installing frontend dependencies...
call npm install

echo.
echo [4/4] Frontend setup complete!
echo.
echo To start the frontend server, run:
echo   cd apk-guard-frontend
echo   npm run dev
echo.

cd ..

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next Steps:
echo.
echo 1. Start Backend (in one terminal):
echo    cd apk-guard-backend
echo    venv\Scripts\activate
echo    uvicorn app.main:app --reload
echo.
echo 2. Start Frontend (in another terminal):
echo    cd apk-guard-frontend
echo    npm run dev
echo.
echo 3. Open browser to http://localhost:5173
echo.
echo ========================================

pause
