@echo off
REM Employee Management API Startup Script
REM This batch file starts the FastAPI server

echo.
echo ============================================================
echo Employee Management API - Startup Script
echo ============================================================
echo.

REM Navigate to the app directory
cd /d F:\Python-Learning\employee-app

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python and add it to your PATH
    pause
    exit /b 1
)

echo Current directory: %cd%
echo.
echo Starting FastAPI server...
echo.
echo ============================================================
echo API will be available at:
echo   - Main URL: http://localhost:8000
echo   - API Docs: http://localhost:8000/docs
echo   - ReDoc: http://localhost:8000/redoc
echo.
echo Press CTRL+C to stop the server
echo ============================================================
echo.

REM Run the application
python run.py

pause
