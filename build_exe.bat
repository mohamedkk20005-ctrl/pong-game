@echo off
cd /d "%~dp0"

where pyinstaller >nul 2>nul
if errorlevel 1 (
  echo pyinstaller is not installed. Install it with:
  echo   python -m pip install pyinstaller pywebview
  pause
  exit /b 1
)

pyinstaller --noconfirm --onefile --windowed --name Pong --icon "app.ico" --add-data "index.html;." --add-data "logo.png;." pong_app.py
echo.
echo Done: dist\Pong.exe
pause
