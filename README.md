# YouTube Subtitle Downloader — Instalado y Listo

## Estado de Instalación

✅ **Python 3.14.2** instalado
✅ **youtube-transcript-api** instalado
✅ **yt-dlp** instalado
✅ **tkinter** disponible
✅ **Directorio output** creado
✅ **Script** verificado sin errores

**Todo listo para usar.**

---

## Cómo Usar

### Método 1: Doble-click (Recomendado)
```
Doble-click en: youtube_downloader.bat
```

### Método 2: Terminal
```bash
python youtube_subtitle_downloader.py
```

---

## Interfaz GUI

1. **Se abre ventana GUI**
2. Pega URL de YouTube en el campo
3. Selecciona idioma:
   - Español (por defecto)
   - English
   - Auto (primer idioma disponible)
4. Click en "📥 Descargar Subtítulos"
5. Preview del texto aparece en la ventana
6. Archivo guardado automáticamente

---

## Output

**Ubicación:**
```
D:\Users\cra\Desktop\geopolitica economica\
```

**Formato archivo:**
```
Título-del-video_20260316_153045.txt
```

**Contenido:**
```
Video: [título completo]
URL: [URL original]
Idioma: [es/en/etc]
Descargado: [timestamp]

========================================

[Transcripción completa en texto plano]
```

---

## Ejemplos de URLs soportadas

✅ `https://www.youtube.com/watch?v=dQw4w9WgXcQ`
✅ `https://youtu.be/dQw4w9WgXcQ`
✅ `https://youtube.com/embed/dQw4w9WgXcQ`
✅ `https://m.youtube.com/watch?v=dQw4w9WgXcQ`

---

## Solución de Problemas

### "Los subtítulos están deshabilitados"
→ El video no tiene subtítulos (ni automáticos ni manuales)
→ Prueba con otro video

### "No hay subtítulos en idioma X"
→ Cambia a "Auto" para obtener primer idioma disponible

### "URL inválida"
→ Verifica que sea URL de YouTube válida
→ Copia la URL directamente desde el navegador

---

## Archivos del Sistema

```
scripts25/
├── youtube_subtitle_downloader.py  → Script principal
├── youtube_downloader.bat          → Launcher
├── install_dependencies.bat        → Instalador (ya ejecutado)
├── test_installation.py            → Verificador
├── INSTALL_YOUTUBE_DOWNLOADER.txt  → Guía detallada
└── README_YOUTUBE_DOWNLOADER.md    → Este archivo
```

---

## Verificar Instalación

Si quieres verificar que todo sigue funcionando:

```bash
python test_installation.py
```

Debería mostrar:
```
✅ INSTALACION COMPLETA Y VERIFICADA
```

---

## Casos de Uso — AI Security Research

### Videos recomendados para descargar:

**OWASP LLM Top 10:**
- Busca: "OWASP Top 10 for LLMs"
- Busca: "Prompt injection attacks explained"
- Busca: "LLM security vulnerabilities"

**MITRE ATLAS:**
- Busca: "MITRE ATLAS framework"
- Busca: "Adversarial machine learning"
- Busca: "Model extraction attacks"

**Conferencias:**
- DEF CON: "DEF CON AI Village"
- Black Hat: "Breaking LLMs"
- RSA: "AI Security"

**EU AI Act:**
- Busca: "EU AI Act technical requirements"
- Busca: "AI compliance and risk assessment"

---

## Próximos Pasos

### Cuando descargues varios transcripts:

1. **Organizar por tema:**
   ```
   transcripts/
   ├── owasp-llm-top10/
   ├── mitre-atlas/
   ├── conferences/
   └── eu-ai-act/
   ```

2. **Crear índice:**
   ```python
   # index_transcripts.py
   # Genera índice de todos los transcripts
   # Buscar por keyword
   ```

3. **Integrar con LLM (futuro):**
   ```python
   # Cuando montes Ollama:
   # ingest_transcripts.py
   # → Embeddings → Qdrant
   # → Q&A sobre todo el contenido
   ```

---

## Estadísticas

**Instalación verificada:** 2026-03-16 15:30
**Python:** 3.14.2
**Dependencias:** 2/2 instaladas
**Tests pasados:** 5/5

---

**Última actualización:** 2026-03-16
