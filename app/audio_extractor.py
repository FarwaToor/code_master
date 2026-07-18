#audio_extractor
import subprocess
from pathlib import Path

from app.config import AUDIO_DIR, FFMPEG_PATH


def convert_to_wav(video_id: str, input_path: str) -> str:
    input_file = Path(input_path)
    if not input_file.exists():
        raise FileNotFoundError(f"Input file not found: {input_path}")

    output_path = AUDIO_DIR / f"{video_id}.wav"

    command = [
        FFMPEG_PATH,
        "-y",
        "-i", str(input_file),
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        str(output_path)
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg conversion failed:\n{result.stderr}")

    return str(output_path)