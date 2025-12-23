@echo off
echo ===================================================
echo EnterpriseQA-MasterFramework Setup (Windows)
echo ===================================================

cd /d "%~dp0"

echo [1/4] Checking Python...
python --version
if %errorlevel% neq 0 (
    echo Python is not installed or not in PATH. Please install Python 3.10+.
    pause
    exit /b 1
)

echo [2/4] Creating Virtual Environment (.venv)...
if not exist .venv (
    python -m venv .venv
    echo .venv created.
) else (
    echo .venv already exists.
)

echo [3/4] Activating .venv and installing dependencies...
call .venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt

echo [4/4] Setup Complete!
echo.
echo To run tests, verify you are in the project root: C:\Users\deves\.gemini\antigravity\scratch\ats\EnterpriseQA-MasterFramework
echo Then run:
echo    .venv\Scripts\activate
echo    pytest tests/ui/test_saucedemo.py
echo ===================================================
pause
