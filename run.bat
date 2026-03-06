@echo off
echo Starting Fitbuddy Backend...
call .venv\Scripts\activate.bat
uvicorn app.main:app --host 0.0.0.0 --reload
pause
