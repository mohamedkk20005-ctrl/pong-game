@echo off
setlocal
cd /d "%~dp0"

if exist "dist\Pong.exe" (
  start "" "dist\Pong.exe"
  exit /b 0
)

echo Pong.exe not found in dist\. Use the browser version or rebuild the exe.
pause
