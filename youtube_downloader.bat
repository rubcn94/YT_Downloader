@echo off
REM YouTube Subtitle Downloader - Launcher
REM Quick launcher for Windows

echo ================================================
echo   YouTube Subtitle Downloader - Launcher
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado
    echo Instala Python desde: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [OK] Python detectado
echo.

REM Check if dependencies are installed
python -c "import youtube_transcript_api" >nul 2>&1
if errorlevel 1 (
    echo [!] Instalando dependencias...
    echo.
    pip install youtube-transcript-api yt-dlp
    echo.
)

echo [OK] Dependencias instaladas
echo.
echo Iniciando interfaz GUI...
echo.

REM Launch the script
python "%~dp0youtube_subtitle_downloader.py"

if errorlevel 1 (
    echo.
    echo ERROR: El script fallo
    pause
)
