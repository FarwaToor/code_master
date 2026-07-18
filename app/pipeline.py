#pipeline.py
import json
from datetime import datetime

from app.downloader import download_youtube_audio
from app.audio_extractor import convert_to_wav
from app.transcriber import transcribe_audio
from app.chunker import chunk_transcript
from app.embed_store import store_chunks_in_chroma
from app.config import METADATA_DIR


def save_metadata(video_id: str, metadata: dict) -> str:
    output_file = METADATA_DIR / f"{video_id}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    return str(output_file)


def process_video(url: str) -> dict:
    download_info = download_youtube_audio(url)
    video_id = download_info["video_id"]

    audio_path = convert_to_wav(video_id, download_info["downloaded_path"])
    transcript_data = transcribe_audio(video_id, audio_path)
    chunks = chunk_transcript(video_id, transcript_data)
    chunk_count = store_chunks_in_chroma(chunks)

    metadata = {
        "video_id": video_id,
        "title": download_info["title"],
        "source_url": download_info["source_url"],
        "downloaded_path": download_info["downloaded_path"],
        "audio_path": audio_path,
        "language": transcript_data["language"],
        "language_probability": transcript_data["language_probability"],
        "chunk_count": chunk_count,
        "processed_at": datetime.now().isoformat(),
    }

    metadata_path = save_metadata(video_id, metadata)
    metadata["metadata_path"] = metadata_path

    return metadata