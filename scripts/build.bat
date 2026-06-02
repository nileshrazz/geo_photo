@echo off
REM Build script for Windows
REM Run this from the project root

python scripts/build_all.py
if %ERRORLEVEL% NEQ 0 (
    echo Build failed!
    exit /b 1
)

echo.
echo Build successful!
echo Windows .exe is in dist\
echo.
pause
