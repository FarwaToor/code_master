#config.py
import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

DOWNLOAD_DIR = DATA_DIR / "downloads"
AUDIO_DIR = DATA_DIR / "audio"
TRANSCRIPT_DIR = DATA_DIR / "transcripts"
CHUNKS_DIR = DATA_DIR / "chunks"
METADATA_DIR = DATA_DIR / "metadata"
CHROMA_DIR = DATA_DIR / "chroma_db"

for folder in [
    DOWNLOAD_DIR,
    AUDIO_DIR,
    TRANSCRIPT_DIR,
    CHUNKS_DIR,
    METADATA_DIR,
    CHROMA_DIR,
]:
    folder.mkdir(parents=True, exist_ok=True)

# Path to the ffmpeg binary. Defaults to "ffmpeg" (found on PATH); override with
# the FFMPEG_PATH environment variable if it lives somewhere else.
FFMPEG_PATH = os.getenv("FFMPEG_PATH", "ffmpeg")

WHISPER_MODEL_SIZE = "base"
#EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
EMBED_MODEL_NAME = "BAAI/bge-base-en-v1.5"
COLLECTION_NAME = "smart_tutor_chunks"

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:3b"