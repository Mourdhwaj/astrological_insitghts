@echo off
echo ========================================
echo Installing/Reinstalling Packages
echo ========================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Upgrade pip first
echo Upgrading pip...
venv\Scripts\python.exe -m pip install --upgrade pip

REM Install all required packages
echo.
echo Installing FastAPI and dependencies...
venv\Scripts\python.exe -m pip install fastapi uvicorn[standard] pydantic

echo.
echo Installing LangChain and Groq...
venv\Scripts\python.exe -m pip install langchain langchain-groq

echo.
echo Installing other dependencies...
venv\Scripts\python.exe -m pip install pytz python-dotenv

echo.
echo Verifying installation...
venv\Scripts\python.exe -c "import fastapi, langchain, pydantic; print('✓ All packages installed successfully!')"

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
pause

