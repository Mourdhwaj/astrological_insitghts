@echo off
echo ========================================
echo Astrological Insight Generator - CLI
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Error: Virtual environment not found!
    echo Please run setup.bat or run_all.bat first.
    pause
    exit /b 1
)

REM Run the CLI with default values (Mourdhwaj Kumar, 2000-07-01)
echo Running with Groq LLM (this may take a few seconds)...
echo.
cmd /c "venv\Scripts\python.exe main.py --name \"Mourdhwaj Kumar\" --birth-date 2000-07-01 --language en --format text"

echo.
pause

