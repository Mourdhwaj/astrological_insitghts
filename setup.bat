@echo off
echo ========================================
echo Astrological Insight Generator Setup
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
    echo.
) else (
    echo Virtual environment already exists.
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip

REM Install dependencies
echo.
echo Installing dependencies from requirements.txt...
venv\Scripts\python.exe -m pip install -r requirements.txt

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To use the application:
echo   1. Activate the virtual environment: venv\Scripts\activate.bat
echo   2. Run CLI: python main.py (uses default: Mourdhwaj Kumar, 2000-07-01)
echo   3. Or start API server: python api.py
echo   4. Or use the batch files: run.bat or start_api.bat
echo.
pause

