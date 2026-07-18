import subprocess
import os
import uuid

AUDIO_DIR = "audio"
os.makedirs(AUDIO_DIR, exist_ok=True)

FFMPEG_PATH = r"C:\Users\BOP\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1-full_build\bin\ffmpeg.exe"

def convert_to_wav(input_path: str) -> str:
    input_path = input_path.strip().strip('"').strip("'")

    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    output_path = os.path.join(AUDIO_DIR, f"{uuid.uuid4()}.wav")

    command = [
        FFMPEG_PATH,
        "-y",
        "-i", input_path,
        "-vn",
        "-acodec", "pcm_s16le",
        "-ar", "16000",
        "-ac", "1",
        output_path
    ]

    result = subprocess.run(command, capture_output=True, text=True)

    if result.returncode != 0:
        raise RuntimeError(f"FFmpeg conversion failed:\n{result.stderr}")

    return output_path


if __name__ == "__main__":
    input_file = input("Enter downloaded file path: ").strip()
    wav_file = convert_to_wav(input_file)
    print("WAV created:", wav_file)