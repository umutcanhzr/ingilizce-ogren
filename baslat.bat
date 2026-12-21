@echo off
cd /d "%~dp0"
where pythonw >nul 2>nul
if %errorlevel%==0 (
    start "" pythonw main.py
    exit /b
)
where python >nul 2>nul
if %errorlevel%==0 (
    python main.py
    if errorlevel 1 pause
    exit /b
)
echo.
echo  Python bulunamadi!
echo  Lutfen https://www.python.org/downloads/ adresinden Python kurun
echo  ve kurulumda "Add Python to PATH" kutusunu isaretleyin.
echo.
pause
