@echo off
title AI Mock Interview Platform
echo ========================================
echo Starting AI Mock Interview Platform
echo ========================================
echo.
echo Activating Python 3.13 virtual environment...
call venv313\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment!
    pause
    exit /b 1
)
echo Virtual environment activated.
echo.
echo Starting Streamlit application...
echo The app will open in your browser automatically.
echo.
echo Press Ctrl+C to stop the server.
echo.
python -m streamlit run main.py
pause

