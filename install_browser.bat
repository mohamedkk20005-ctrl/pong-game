@echo off
setlocal
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo Python 3 is required for the browser version.
  pause
  exit /b 1
)

start "Pong server" cmd /c python serve.py
timeout /t 2 /nobreak >nul
start "Pong announcer" cmd /c python announce.py
start "" http://127.0.0.1:8765/
echo Browser version is running: http://127.0.0.1:8765/
pause
