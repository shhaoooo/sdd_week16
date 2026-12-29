@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    python -m venv .venv
    if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto failed
".venv\Scripts\python.exe" app.py --demo
if errorlevel 1 goto failed
exit /b 0
:failed
echo Please check Python 3.12, pip and your network connection.
pause
exit /b 1
