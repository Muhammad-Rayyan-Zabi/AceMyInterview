@echo off
echo Activating Python 3.13 virtual environment...
call venv313\Scripts\activate.bat
echo.
echo Starting Streamlit app...
echo.
python -m streamlit run main.py
pause

