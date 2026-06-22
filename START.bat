@echo off
title SmartPark - Launcher
color 0A

echo.
echo  =====================================================
echo   SmartPark - Smart Parking ^& Tracking System
echo  =====================================================
echo.

REM ── Step 1: Check Python ──────────────────────────────
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo  [ERROR] Python is NOT installed on this computer.
    echo.
    echo  Please install Python from: https://www.python.org/downloads/
    echo  Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)
echo  [OK] Python found.

REM ── Move to project root ──────────────────────────────
cd /d "%~dp0"

REM ── Step 2: Create virtual environment if needed ──────
IF NOT EXIST "venv\Scripts\activate.bat" (
    echo.
    echo  [SETUP] Creating virtual environment for the first time...
    python -m venv venv
    IF %ERRORLEVEL% NEQ 0 (
        echo  [ERROR] Could not create virtual environment.
        pause
        exit /b 1
    )
    echo  [OK] Virtual environment created.
)

REM ── Step 3: Activate virtual environment ─────────────
call venv\Scripts\activate.bat
echo  [OK] Virtual environment activated.

REM ── Step 4: Install required packages ─────────────────
echo.
echo  [SETUP] Installing/verifying required packages...
echo  (This may take a minute on first run, please wait...)
pip install -r backend\requirements.txt -q
IF %ERRORLEVEL% NEQ 0 (
    echo  [ERROR] Failed to install packages. Check your internet connection.
    pause
    exit /b 1
)
echo  [OK] All packages are ready.

REM ── Step 5: Launch the server ────────────────────────
echo.
echo  =====================================================
echo   SERVER STARTING...
echo  =====================================================
echo.
echo   Open your browser and go to:
echo.
echo         http://localhost:5001
echo.
echo   LOGIN CREDENTIALS:
echo     User  Email    : user@smartpark.com
echo     User  Password : user123
echo.
echo     Admin Email    : admin@smartpark.com
echo     Admin Password : admin123
echo.
echo   Press Ctrl+C in this window to stop the server.
echo  =====================================================
echo.

REM Open browser automatically after a short delay
start "" cmd /c "timeout /t 2 >nul && start http://localhost:5001"

REM Run server from the backend folder
cd backend
python app.py

echo.
echo  Server stopped. Press any key to close.
pause >nul
