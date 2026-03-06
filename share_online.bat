@echo off
echo ==========================================
echo Starting Fitbuddy on Local Server...
echo ==========================================
start cmd /k "call .venv\Scripts\activate.bat && uvicorn app.main:app --host 0.0.0.0 --reload"

echo.
echo ==========================================
echo Generating Public Link for Other Devices...
echo ==========================================
start cmd /k "npx localtunnel --port 8000"

echo.
echo 2 new windows have been opened!
echo 1. One window is running your Python backend.
echo 2. The other window will give you a "your url is: https://..." link.
echo.
echo Send that URL to your friends or open it on your phone!
echo (Keep both windows open while you want the website to stay live)
pause
