@echo off
echo ========================================
echo Astrological Insight Generator
echo Complete Setup and Run
echo ========================================
echo.

REM Step 1: Create virtual environment if it doesn't exist
if not exist "venv\" (
    echo [1/4] Creating virtual environment...
    python -m venv venv
    echo Virtual environment created!
) else (
    echo [1/4] Virtual environment already exists.
)
echo.

REM Step 2: Upgrade pip
echo [2/4] Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip --quiet
echo.

REM Step 3: Install all dependencies
echo [3/4] Installing dependencies (this may take a minute)...
venv\Scripts\python.exe -m pip install fastapi uvicorn[standard] pydantic langchain langchain-groq pytz python-dotenv --quiet
echo Dependencies installed!
echo.

REM Step 4: Verify installation
echo [4/4] Verifying installation...
venv\Scripts\python.exe -c "import fastapi, langchain, pydantic; print('✓ All packages verified!')" 2>nul
if errorlevel 1 (
    echo Warning: Some packages may not be installed correctly.
    echo Please run install_packages.bat manually.
    pause
    exit /b 1
)
echo.

echo ========================================
echo Setup Complete! Starting Application...
echo ========================================
echo.

REM Check if .env file exists
if not exist ".env" (
    echo Note: No .env file found. Creating template...
    echo GROQ_API_KEY=your-groq-api-key-here > .env
    echo Please edit .env file and add your Groq API key.
    echo.
)

REM Ask user what they want to run
echo What would you like to do?
echo   1. Run CLI example (default)
echo   2. Start API server
echo   3. Exit
echo.
set /p choice="Enter choice (1-3): "

if "%choice%"=="2" goto start_api
if "%choice%"=="3" goto end
goto run_cli

:run_cli
echo.
echo Running CLI example with default values (Mourdhwaj Kumar, 2000-07-01)...
echo.
venv\Scripts\python.exe main.py --name "Mourdhwaj Kumar" --birth-date "2000-07-01" --language en --format text
goto end

:start_api
echo.
echo Starting API server on http://localhost:8000
echo Press Ctrl+C to stop the server
echo.
venv\Scripts\python.exe api.py
goto end

:end
echo.
pause

