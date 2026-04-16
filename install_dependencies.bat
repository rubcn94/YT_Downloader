@echo off
REM Install dependencies for YouTube Subtitle Downloader
REM Run this ONCE before first use

echo ================================================
echo   Installing YouTube Downloader Dependencies
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python no esta instalado
    echo.
    echo Descarga e instala Python desde:
    echo https://www.python.org/downloads/
    echo.
    echo IMPORTANTE: Durante la instalacion, marca:
    echo [X] Add Python to PATH
    echo.
    pause
    exit /b 1
)

echo [OK] Python detectado:
python --version
echo.

REM Upgrade pip
echo [1/3] Actualizando pip...
python -m pip install --upgrade pip
echo.

REM Install youtube-transcript-api
echo [2/3] Instalando youtube-transcript-api...
pip install youtube-transcript-api
echo.

REM Install yt-dlp (for video metadata)
echo [3/3] Instalando yt-dlp (metadata)...
pip install yt-dlp
echo.

echo ================================================
echo   INSTALACION COMPLETA
echo ================================================
echo.
echo Ahora puedes ejecutar: youtube_downloader.bat
echo.
pause
