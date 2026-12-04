@echo off
setlocal
set "PORT=9000"
set "FOUND="

echo Looking for a server listening on port %PORT%...

for /f "tokens=5" %%P in ('netstat -ano ^| findstr ":%PORT%" ^| findstr "LISTENING"') do (
    set "FOUND=1"
    echo Stopping process ID %%P...
    taskkill /PID %%P /T /F
)

if not defined FOUND (
    echo No process is listening on port %PORT%.
) else (
    echo Stop command sent for the process using port %PORT%.
)

pause
endlocal
