#transcriber.py
import json
from pathlib import Path
from faster_whisper import WhisperModel

from app.config import TRANSCRIPT_DIR, WHISPER_MODEL_SIZE


def transcribe_audio(video_id: str, audio_path: str) -> dict:
    model = WhisperModel(WHISPER_MODEL_SIZE, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio_path, beam_size=5)

    results = []
    for segment in segments:
        results.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip(),
        })

    transcript_data = {
        "video_id": video_id,
        "language": info.language,
        "language_probability": info.language_probability,
        "segments": results,
    }

    output_file = TRANSCRIPT_DIR / f"{video_id}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(transcript_data, f, ensure_ascii=False, indent=2)

    return transcript_data