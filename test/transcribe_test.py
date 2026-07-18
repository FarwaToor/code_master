from faster_whisper import WhisperModel
import os
import json

MODEL_SIZE = "base"   # you can later use small / medium
AUDIO_PATH = r"audio\f27eb16c-3630-420d-b73c-d400ef9a30e3.wav"
OUTPUT_DIR = "transcripts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def transcribe_audio(audio_path: str):
    model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")

    segments, info = model.transcribe(audio_path, beam_size=5)

    results = []
    for segment in segments:
        results.append({
            "start": round(segment.start, 2),
            "end": round(segment.end, 2),
            "text": segment.text.strip()
        })

    return {
        "language": info.language,
        "language_probability": info.language_probability,
        "segments": results
    }

if __name__ == "__main__":
    transcript = transcribe_audio(AUDIO_PATH)

    output_file = os.path.join(OUTPUT_DIR, "transcript.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(transcript, f, ensure_ascii=False, indent=2)

    print("Detected language:", transcript["language"])
    print("Transcript saved to:", output_file)

    for seg in transcript["segments"][:5]:
        print(f"[{seg['start']} - {seg['end']}] {seg['text']}")