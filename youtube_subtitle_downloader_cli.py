# -*- coding: utf-8 -*-
"""
YouTube Subtitle Downloader - CLI Version (Termux compatible)
Descarga subtítulos de videos de YouTube y los guarda como TXT

Uso: python youtube_subtitle_downloader_cli.py
"""

import re
import os
from datetime import datetime
from pathlib import Path

# Intentar importar youtube-transcript-api
try:
    from youtube_transcript_api import YouTubeTranscriptApi
    try:
        from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
    except ImportError:
        TranscriptsDisabled = Exception
        NoTranscriptFound = Exception
    TRANSCRIPT_API_AVAILABLE = True
except ImportError:
    TRANSCRIPT_API_AVAILABLE = False
    print("⚠️  ERROR: youtube-transcript-api no instalado")
    print("📦 Instala con: pip install youtube-transcript-api")
    exit(1)

# Intentar importar yt-dlp como fallback (opcional)
try:
    import yt_dlp
    YT_DLP_AVAILABLE = True
except ImportError:
    YT_DLP_AVAILABLE = False


class YouTubeSubtitleDownloaderCLI:
    def __init__(self):
        # Detectar si estamos en Termux (Android)
        termux_storage_symlink = Path.home() / "storage" / "shared"
        termux_storage_direct = Path("/storage/emulated/0")

        is_termux = termux_storage_symlink.exists() or termux_storage_direct.exists()

        # Carpetas de destino por defecto
        if is_termux:
            # Preferir symlink de Termux si existe, sino ruta directa
            base_path = str(termux_storage_symlink) if termux_storage_symlink.exists() else "/storage/emulated/0"

            self.output_options = {
                "1": ("Descargas", f"{base_path}/Download"),
                "2": ("Documentos", f"{base_path}/Documents"),
                "3": ("Directorio actual", str(Path.cwd())),
                "4": ("Personalizado", None)
            }
        else:
            # Rutas para Windows/Linux/Mac
            self.output_options = {
                "1": ("Descargas", str(Path.home() / "Download")),
                "2": ("Documentos", str(Path.home() / "Documents")),
                "3": ("Directorio actual", str(Path.cwd())),
                "4": ("Personalizado", None)
            }

    def extract_video_id(self, url):
        """Extract video ID from YouTube URL"""
        patterns = [
            r'(?:youtube\.com\/watch\?v=|youtu\.be\/|youtube\.com\/embed\/)([^&\n?#]+)',
            r'youtube\.com\/.*[?&]v=([^&\n?#]+)'
        ]

        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1)
        return None

    def sanitize_filename(self, filename):
        """Remove invalid characters from filename"""
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        return filename[:100]

    def format_subtitle(self, subtitle_data):
        """Format subtitle data as plain text"""
        lines = []
        for entry in subtitle_data:
            text = entry['text'].strip() if isinstance(entry, dict) else entry.text.strip()
            if text:
                lines.append(text)

        full_text = ' '.join(lines)
        full_text = re.sub(r'\s+', ' ', full_text)
        return full_text

    def get_output_directory(self):
        """Prompt user for output directory"""
        print("\n📂 Selecciona carpeta de destino:")
        for key, (name, path) in self.output_options.items():
            print(f"  {key}) {name}" + (f" ({path})" if path else ""))

        while True:
            choice = input("\nOpción [1-4] (default: 1): ").strip() or "1"

            if choice in self.output_options:
                name, path = self.output_options[choice]

                if choice == "4":
                    path = input("Ruta personalizada: ").strip()

                output_path = Path(path)

                try:
                    output_path.mkdir(parents=True, exist_ok=True)
                    print(f"✅ Guardar en: {output_path}")
                    return output_path
                except Exception as e:
                    print(f"❌ Error al crear carpeta: {e}")
                    continue
            else:
                print("❌ Opción inválida")

    def download_subtitle(self, url, language="auto", output_dir=None):
        """Download subtitle from YouTube URL"""

        # Extract video ID
        video_id = self.extract_video_id(url)
        if not video_id:
            print("❌ URL inválida. No se pudo extraer ID del video")
            return False

        print(f"\n{'='*60}")
        print(f"📹 Video ID: {video_id}")

        try:
            # Get video title using yt-dlp if available
            video_title = video_id
            if YT_DLP_AVAILABLE:
                try:
                    print("📥 Obteniendo información del video...")
                    ydl_opts = {'quiet': True, 'no_warnings': True}
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(url, download=False)
                        video_title = info.get('title', video_id)
                        print(f"📺 Título: {video_title}")
                except Exception as e:
                    print(f"⚠️  No se pudo obtener título: {e}")

            # Get transcript
            print("📝 Descargando subtítulos...")
            api = YouTubeTranscriptApi()
            transcript_list = api.list(video_id)

            if language == "auto":
                try:
                    transcript = transcript_list.find_generated_transcript(['es', 'en'])
                except:
                    try:
                        transcript = transcript_list.find_manually_created_transcript(['es', 'en'])
                    except:
                        transcript = transcript_list.find_transcript(['es', 'en'])

                subtitle_data = transcript.fetch()
                actual_language = transcript.language_code
                print(f"🌐 Idioma detectado: {actual_language}")
            else:
                transcript = transcript_list.find_transcript([language])
                subtitle_data = transcript.fetch()
                actual_language = language
                print(f"🌐 Idioma: {actual_language}")

            # Format subtitle
            subtitle_text = self.format_subtitle(subtitle_data)

            # Ensure output directory exists
            if output_dir is None:
                output_dir = Path.cwd()
            output_dir.mkdir(parents=True, exist_ok=True)

            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_title = self.sanitize_filename(video_title)
            filename = f"{safe_title}_{timestamp}.txt"
            filepath = output_dir / filename

            # Save file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Video: {video_title}\n")
                f.write(f"URL: {url}\n")
                f.write(f"Idioma: {actual_language}\n")
                f.write(f"Descargado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"\n{'='*60}\n\n")
                f.write(subtitle_text)

            print(f"\n✅ Archivo guardado: {filepath}")
            print(f"📊 Líneas: {len(subtitle_data)}")
            print(f"💾 Tamaño: {filepath.stat().st_size / 1024:.1f} KB")

            # Preview
            print(f"\n{'='*60}")
            print("PREVIEW (primeros 500 caracteres):")
            print(f"{'='*60}")
            preview = subtitle_text[:500]
            print(preview + ("..." if len(subtitle_text) > 500 else ""))
            print(f"{'='*60}\n")

            return True

        except TranscriptsDisabled:
            print("❌ ERROR: Los subtítulos están deshabilitados para este video")
            return False

        except NoTranscriptFound:
            print(f"❌ ERROR: No se encontraron subtítulos en idioma '{language}'")
            return False

        except Exception as e:
            print(f"❌ ERROR: {str(e)}")
            return False

    def run(self):
        """Main interactive loop"""
        print("=" * 60)
        print("  📝 YouTube Subtitle Downloader - CLI")
        print("=" * 60)

        if not TRANSCRIPT_API_AVAILABLE:
            print("\n⚠️  DEPENDENCIA FALTANTE")
            print("Instala: pip install youtube-transcript-api")
            return

        if YT_DLP_AVAILABLE:
            print("✅ yt-dlp disponible (obtener títulos)")
        else:
            print("⚠️  yt-dlp no instalado (opcional)")
            print("   Instala con: pip install yt-dlp")

        # Get output directory once
        output_dir = self.get_output_directory()

        while True:
            print(f"\n{'='*60}")
            url = input("📎 URL del video (o 'q' para salir): ").strip()

            if url.lower() in ['q', 'quit', 'exit', 'salir']:
                print("👋 Hasta luego!")
                break

            if not url:
                print("❌ URL vacía")
                continue

            # Language selection
            print("\n🌐 Idioma:")
            print("  1) Español (es)")
            print("  2) English (en)")
            print("  3) Auto (primero disponible)")

            lang_choice = input("\nOpción [1-3] (default: 3): ").strip() or "3"

            lang_map = {"1": "es", "2": "en", "3": "auto"}
            language = lang_map.get(lang_choice, "auto")

            # Download
            success = self.download_subtitle(url, language, output_dir)

            if success:
                cont = input("\n¿Descargar otro? (S/n): ").strip().lower()
                if cont in ['n', 'no']:
                    print("👋 Hasta luego!")
                    break
            else:
                retry = input("\n¿Intentar con otra URL? (S/n): ").strip().lower()
                if retry in ['n', 'no']:
                    print("👋 Hasta luego!")
                    break


def main():
    """Entry point"""
    downloader = YouTubeSubtitleDownloaderCLI()
    try:
        downloader.run()
    except KeyboardInterrupt:
        print("\n\n👋 Interrumpido por usuario. Hasta luego!")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")


if __name__ == "__main__":
    main()
