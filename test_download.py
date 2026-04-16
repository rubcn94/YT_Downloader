# -*- coding: utf-8 -*-
"""
Test rapido de descarga de subtitulos
"""

from youtube_transcript_api import YouTubeTranscriptApi
import re
from pathlib import Path
from datetime import datetime

def extract_video_id(url):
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

def download_subtitle(url, language='auto'):
    """Download subtitle"""
    video_id = extract_video_id(url)
    if not video_id:
        print("ERROR: URL invalida")
        return

    print(f"Video ID: {video_id}")

    try:
        # Initialize API
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)

        print(f"Transcripts disponibles:")
        # Show available transcripts
        for i, t in enumerate(transcript_list):
            print(f"  {i+1}. {t.language}: {t.language_code} (generado: {t.is_generated})")

        # Get transcript
        if language == 'auto':
            try:
                transcript = transcript_list.find_generated_transcript(['es', 'en'])
            except:
                try:
                    transcript = transcript_list.find_manually_created_transcript(['es', 'en'])
                except:
                    transcript = transcript_list.find_transcript(['es', 'en'])
        else:
            transcript = transcript_list.find_transcript([language])

        print(f"\nUsando: {transcript.language_code}")

        # Fetch data
        data = transcript.fetch()
        print(f"Entradas: {len(data)}")

        # Format text
        lines = []
        for entry in data:
            text = entry.text.strip()
            if text:
                lines.append(text)

        full_text = ' '.join(lines)
        full_text = re.sub(r'\s+', ' ', full_text)

        # Save
        output_dir = Path(r"D:\Users\cra\Desktop\geopolitica economica")
        output_dir.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"test_{video_id}_{timestamp}.txt"
        filepath = output_dir / filename

        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(f"Video ID: {video_id}\n")
            f.write(f"URL: {url}\n")
            f.write(f"Idioma: {transcript.language_code}\n")
            f.write(f"Descargado: {datetime.now()}\n\n")
            f.write("=" * 60 + "\n\n")
            f.write(full_text)

        print(f"\nGuardado: {filepath}")
        print(f"Tamano: {len(full_text)} caracteres")
        print(f"\nPreview (primeros 300 caracteres):")
        print("-" * 60)
        print(full_text[:300] + "...")

    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

# Test con el video del usuario
test_url = "https://www.youtube.com/watch?v=543oO15p3HA"
print("=" * 60)
print("Test de descarga")
print("=" * 60)
print()
download_subtitle(test_url, language='auto')
