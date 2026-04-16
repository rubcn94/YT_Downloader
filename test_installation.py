# -*- coding: utf-8 -*-
"""
Test Installation - YouTube Subtitle Downloader
Verifica que todo esta instalado correctamente
"""

import sys

print("=" * 60)
print("  YouTube Subtitle Downloader - Test de Instalacion")
print("=" * 60)
print()

# Test 1: Python version
print("[1/5] Verificando version de Python...")
python_version = sys.version.split()[0]
print(f"      Python {python_version}")
if sys.version_info >= (3, 7):
    print("      OK - Version compatible")
else:
    print("      ERROR - Se requiere Python 3.7+")
    sys.exit(1)
print()

# Test 2: youtube-transcript-api
print("[2/5] Verificando youtube-transcript-api...")
try:
    from youtube_transcript_api import YouTubeTranscriptApi
    print("      OK - Modulo importado correctamente")
except ImportError as e:
    print(f"      ERROR - {e}")
    print("      Instala con: pip install youtube-transcript-api")
    sys.exit(1)
print()

# Test 3: yt-dlp
print("[3/5] Verificando yt-dlp...")
try:
    import yt_dlp
    print("      OK - Modulo importado correctamente")
except ImportError as e:
    print(f"      ERROR - {e}")
    print("      Instala con: pip install yt-dlp")
    sys.exit(1)
print()

# Test 4: tkinter (GUI)
print("[4/5] Verificando tkinter (GUI)...")
try:
    import tkinter as tk
    print("      OK - Tkinter disponible")
except ImportError as e:
    print(f"      ERROR - {e}")
    print("      Tkinter deberia venir con Python por defecto")
    sys.exit(1)
print()

# Test 5: Output directory
print("[5/5] Verificando directorio de salida...")
from pathlib import Path
output_dir = Path(r"D:\Users\cra\Desktop\geopolitica economica")
if output_dir.exists():
    print(f"      OK - {output_dir}")
else:
    print(f"      Creando directorio: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    print("      OK - Directorio creado")
print()

print("=" * 60)
print("  INSTALACION COMPLETA Y VERIFICADA")
print("=" * 60)
print()
print("Ejecuta el downloader con:")
print("  - Doble-click en: youtube_downloader.bat")
print("  - O desde terminal: python youtube_subtitle_downloader.py")
print()
