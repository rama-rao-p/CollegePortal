@echo off
setlocal
cd /d "%~dp0"

if not exist "main.py" (
    echo ERROR: main.py was not found in this folder.
    echo Keep this script in the same folder as main.py.
    pause
    exit /b 1
)

set "PYTHON=python"
if exist ".venv\Scripts\python.exe" set "PYTHON=%~dp0.venv\Scripts\python.exe"

echo Starting Uvicorn on http://127.0.0.1:9000
start "Uvicorn Server - Port 9000" cmd /k ""%PYTHON%" -m uvicorn main:app --reload --port 9000"

endlocal
