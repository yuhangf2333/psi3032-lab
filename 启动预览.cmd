@echo off
setlocal
cd /d "%~dp0"
echo Preview: http://127.0.0.1:8032/   (close this window to stop)
start "" /b cmd /c "timeout /t 4 >nul & start "" http://127.0.0.1:8032/exp7-555.html"
python -m mkdocs serve -a 127.0.0.1:8032
if errorlevel 1 pause
