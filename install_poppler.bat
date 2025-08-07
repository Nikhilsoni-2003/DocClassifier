@echo off
echo Installing Poppler for Document Classifier...
echo.

REM Create poppler directory
if not exist "C:\poppler" (
    echo Creating C:\poppler directory...
    mkdir "C:\poppler"
)

echo.
echo Please follow these steps:
echo.
echo 1. Download Poppler from: https://github.com/oschwartz10612/poppler-windows/releases
echo 2. Extract the ZIP file to C:\poppler
echo 3. Add C:\poppler\bin to your PATH environment variable
echo.
echo After installation, restart your command prompt and run the app again.
echo.

pause 