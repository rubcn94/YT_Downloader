# -*- coding: utf-8 -*-
"""
YouTube Subtitle Downloader - GUI
Descarga subtitulos de videos de YouTube y los guarda como TXT

Uso: Ejecutar script -> Pegar URL -> Click "Descargar"
Output: D:/Users/cra/Desktop/AI-Security-Research/
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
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
        # Fallback for different package versions
        TranscriptsDisabled = Exception
        NoTranscriptFound = Exception
    TRANSCRIPT_API_AVAILABLE = True
except ImportError:
    TRANSCRIPT_API_AVAILABLE = False
    TranscriptsDisabled = Exception
    NoTranscriptFound = Exception

# Intentar importar yt-dlp como fallback
try:
    import yt_dlp
    YT_DLP_AVAILABLE = True
except ImportError:
    YT_DLP_AVAILABLE = False


class YouTubeSubtitleDownloader:
    def __init__(self, root):
        self.root = root
        self.root.title("YouTube Subtitle Downloader")
        self.root.geometry("700x600")
        self.root.resizable(True, True)

        # Output directory (will be set via combobox)
        self.output_dir = None

        self.setup_ui()

    def setup_ui(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(4, weight=1)

        # Title
        title_label = ttk.Label(
            main_frame,
            text="YouTube Subtitle Downloader",
            font=("Arial", 16, "bold")
        )
        title_label.grid(row=0, column=0, pady=(0, 10), sticky=tk.W)

        # URL input section
        url_frame = ttk.LabelFrame(main_frame, text="URL del Video", padding="5")
        url_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        url_frame.columnconfigure(0, weight=1)

        self.url_entry = ttk.Entry(url_frame, width=60)
        self.url_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=5, pady=5)
        self.url_entry.bind('<Return>', lambda e: self.download_subtitle())

        # Language selection
        lang_frame = ttk.Frame(url_frame)
        lang_frame.grid(row=1, column=0, sticky=tk.W, padx=5)

        ttk.Label(lang_frame, text="Idioma:").pack(side=tk.LEFT, padx=(0, 5))

        self.language_var = tk.StringVar(value="es")
        lang_options = [
            ("Español", "es"),
            ("English", "en"),
            ("Auto (primero disponible)", "auto")
        ]

        for text, value in lang_options:
            ttk.Radiobutton(
                lang_frame,
                text=text,
                variable=self.language_var,
                value=value
            ).pack(side=tk.LEFT, padx=5)

        # Output folder selection
        folder_frame = ttk.LabelFrame(main_frame, text="Carpeta de Destino", padding="5")
        folder_frame.grid(row=2, column=0, sticky=(tk.W, tk.E), pady=5)
        folder_frame.columnconfigure(0, weight=1)

        self.folder_options = {
            "Career Roadmap": r"D:\Users\cra\Desktop\Career-Roadmap",
            "Geopolítica Económica": r"D:\Users\cra\Desktop\geopolitica economica",
            "AI Security Research": r"D:\Users\cra\Desktop\AI-Security-Research",
            "Security+ (Sec+)": r"D:\Recursos\Sec+"
        }

        self.folder_var = tk.StringVar(value="AI Security Research")

        folder_combo_frame = ttk.Frame(folder_frame)
        folder_combo_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=5, pady=5)

        ttk.Label(folder_combo_frame, text="Guardar en:").pack(side=tk.LEFT, padx=(0, 5))

        self.folder_combo = ttk.Combobox(
            folder_combo_frame,
            textvariable=self.folder_var,
            values=list(self.folder_options.keys()),
            state="readonly",
            width=40
        )
        self.folder_combo.pack(side=tk.LEFT, fill=tk.X, expand=True)

        # Buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=3, column=0, pady=10)

        self.download_btn = ttk.Button(
            button_frame,
            text="📥 Descargar Subtítulos",
            command=self.download_subtitle,
            width=25
        )
        self.download_btn.pack(side=tk.LEFT, padx=5)

        self.clear_btn = ttk.Button(
            button_frame,
            text="🗑️ Limpiar",
            command=self.clear_all,
            width=15
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        # Output text area
        output_frame = ttk.LabelFrame(main_frame, text="Preview / Log", padding="5")
        output_frame.grid(row=4, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        output_frame.columnconfigure(0, weight=1)
        output_frame.rowconfigure(0, weight=1)

        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            width=80,
            height=20,
            wrap=tk.WORD,
            font=("Consolas", 9)
        )
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # Status bar
        self.status_var = tk.StringVar(value="Listo")
        status_bar = ttk.Label(
            main_frame,
            textvariable=self.status_var,
            relief=tk.SUNKEN,
            anchor=tk.W
        )
        status_bar.grid(row=5, column=0, sticky=(tk.W, tk.E), pady=(5, 0))

        # Check dependencies on startup
        self.check_dependencies()

    def check_dependencies(self):
        """Check if required libraries are installed"""
        missing = []

        if not TRANSCRIPT_API_AVAILABLE:
            missing.append("youtube-transcript-api")
        if not YT_DLP_AVAILABLE:
            missing.append("yt-dlp (opcional, fallback)")

        if missing:
            self.log("⚠️ ADVERTENCIA: Faltan dependencias", "warning")
            self.log(f"Instala con: pip install {' '.join(missing)}\n", "warning")
        else:
            self.log("✅ Todas las dependencias instaladas\n", "success")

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
        return filename[:100]  # Limit length

    def download_subtitle(self):
        """Download subtitle using youtube-transcript-api"""
        url = self.url_entry.get().strip()

        if not url:
            messagebox.showwarning("URL vacía", "Por favor, pega una URL de YouTube")
            return

        if not TRANSCRIPT_API_AVAILABLE:
            messagebox.showerror(
                "Dependencia faltante",
                "Instala youtube-transcript-api:\n\npip install youtube-transcript-api"
            )
            return

        # Extract video ID
        video_id = self.extract_video_id(url)
        if not video_id:
            messagebox.showerror("URL inválida", "No se pudo extraer el ID del video")
            return

        self.log(f"\n{'='*60}")
        self.log(f"📹 Video ID: {video_id}")
        self.status_var.set("Descargando subtítulos...")
        self.download_btn.config(state=tk.DISABLED)

        try:
            # Get video title using yt-dlp if available
            video_title = video_id
            if YT_DLP_AVAILABLE:
                try:
                    ydl_opts = {'quiet': True, 'no_warnings': True}
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(url, download=False)
                        video_title = info.get('title', video_id)
                        self.log(f"Titulo: {video_title}")
                except Exception as e:
                    self.log(f"No se pudo obtener titulo: {e}", "warning")

            # Get transcript using correct API
            language = self.language_var.get()

            # Initialize API
            api = YouTubeTranscriptApi()
            transcript_list = api.list(video_id)

            if language == "auto":
                # Get first available transcript
                try:
                    transcript = transcript_list.find_generated_transcript(['es', 'en'])
                except:
                    try:
                        transcript = transcript_list.find_manually_created_transcript(['es', 'en'])
                    except:
                        transcript = transcript_list.find_transcript(['es', 'en'])

                subtitle_data = transcript.fetch()
                actual_language = transcript.language_code
                self.log(f"Idioma detectado: {actual_language}")
            else:
                # Get specific language
                transcript = transcript_list.find_transcript([language])
                subtitle_data = transcript.fetch()
                actual_language = language
                self.log(f"Idioma: {actual_language}")

            # Format subtitle text
            subtitle_text = self.format_subtitle(subtitle_data)

            # Get selected output directory
            selected_folder = self.folder_var.get()
            output_path = Path(self.folder_options[selected_folder])
            output_path.mkdir(parents=True, exist_ok=True)

            # Generate filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            safe_title = self.sanitize_filename(video_title)
            filename = f"{safe_title}_{timestamp}.txt"
            filepath = output_path / filename

            # Save file
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(f"Video: {video_title}\n")
                f.write(f"URL: {url}\n")
                f.write(f"Idioma: {actual_language}\n")
                f.write(f"Descargado: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write(f"\n{'='*60}\n\n")
                f.write(subtitle_text)

            self.log(f"\n✅ Guardado en: {filepath}")
            self.log(f"📊 Tamaño: {len(subtitle_data)} líneas")

            # Preview first 1000 characters
            self.log(f"\n{'='*60}")
            self.log("PREVIEW (primeros 1000 caracteres):")
            self.log(f"{'='*60}\n")
            self.log(subtitle_text[:1000] + "..." if len(subtitle_text) > 1000 else subtitle_text)

            self.status_var.set(f"✅ Descargado: {filename}")
            messagebox.showinfo("Éxito", f"Subtítulos guardados en:\n{filepath}")

        except TranscriptsDisabled:
            self.log("❌ ERROR: Los subtítulos están deshabilitados para este video", "error")
            messagebox.showerror("Error", "Este video no tiene subtítulos disponibles")
            self.status_var.set("Error: Subtítulos deshabilitados")

        except NoTranscriptFound:
            self.log(f"❌ ERROR: No se encontraron subtítulos en idioma '{language}'", "error")
            messagebox.showerror("Error", f"No hay subtítulos disponibles en '{language}'")
            self.status_var.set("Error: Idioma no disponible")

        except Exception as e:
            self.log(f"❌ ERROR: {str(e)}", "error")
            messagebox.showerror("Error", f"Error al descargar:\n{str(e)}")
            self.status_var.set("Error")

        finally:
            self.download_btn.config(state=tk.NORMAL)

    def format_subtitle(self, subtitle_data):
        """Format subtitle data as plain text"""
        lines = []
        for entry in subtitle_data:
            # Entry is a FetchedTranscriptSnippet object with .text attribute
            text = entry.text.strip()
            if text:
                lines.append(text)

        # Join and clean up
        full_text = ' '.join(lines)
        # Remove duplicate spaces
        full_text = re.sub(r'\s+', ' ', full_text)

        return full_text

    def log(self, message, level="info"):
        """Add message to output text area"""
        self.output_text.insert(tk.END, message + "\n")
        self.output_text.see(tk.END)
        self.root.update_idletasks()

    def clear_all(self):
        """Clear all fields and output"""
        self.url_entry.delete(0, tk.END)
        self.output_text.delete(1.0, tk.END)
        self.status_var.set("Listo")
        self.log("🗑️ Limpiado\n")


def main():
    root = tk.Tk()
    app = YouTubeSubtitleDownloader(root)
    root.mainloop()


if __name__ == "__main__":
    main()
