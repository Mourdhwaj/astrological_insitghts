@echo off
echo ========================================
echo Starting Astrological Insight API
echo ========================================
echo.

REM Check if venv exists
if not exist "venv\" (
    echo Error: Virtual environment not found!
    echo Please run setup.bat or run_all.bat first.
    pause
    exit /b 1
)

REM Start the API server using venv's Python
echo.
echo ========================================
echo API Server Starting...
echo ========================================
echo.
echo Access the API at:
echo   - http://localhost:8000
echo   - http://127.0.0.1:8000
echo.
echo API Documentation:
echo   - http://localhost:8000/docs
echo   - http://127.0.0.1:8000/docs
echo.
echo Press Ctrl+C to stop the server
echo.
cmd /c "venv\Scripts\python.exe api.py"

pause

