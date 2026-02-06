@echo off
echo ==========================================
echo Building Excel Automation Tool...
echo ==========================================

:: Ensure dependencies are installed
echo Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Failed to install dependencies.
    pause
    exit /b %errorlevel%
)

:: Install PyInstaller if missing
pip install pyinstaller

:: Clean previous build
if exist dist rmdir /s /q dist
if exist build rmdir /s /q build

:: Run PyInstaller
:: Using --onedir for speed and reliability
echo Running PyInstaller...
call pyinstaller --noconfirm --onedir --windowed --name "ExcelAutomationTool" --clean main.py

if %errorlevel% neq 0 (
    echo Build failed!
    pause
    exit /b %errorlevel%
)

echo ==========================================
echo Build SUCCESS!
echo The app is in: dist\ExcelAutomationTool\ExcelAutomationTool.exe
echo ==========================================
pause
