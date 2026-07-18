import json
import os
import uuid

INPUT_FILE = "transcripts/transcript.json"
OUTPUT_FILE = "transcripts/chunks.json"


def load_transcript(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def chunk_transcript(data, max_words=80):
    chunks = []
    current_chunk = []
    word_count = 0

    chunk_start = None
    chunk_end = None

    for segment in data["segments"]:
        words = segment["text"].split()

        if chunk_start is None:
            chunk_start = segment["start"]

        current_chunk.append(segment["text"])
        word_count += len(words)
        chunk_end = segment["end"]

        if word_count >= max_words:
            chunks.append({
                "chunk_id": str(uuid.uuid4()),
                "text": " ".join(current_chunk),
                "start": chunk_start,
                "end": chunk_end
            })

            # reset
            current_chunk = []
            word_count = 0
            chunk_start = None
            chunk_end = None

    # last chunk
    if current_chunk:
        chunks.append({
            "chunk_id": str(uuid.uuid4()),
            "text": " ".join(current_chunk),
            "start": chunk_start,
            "end": chunk_end
        })

    return chunks


if __name__ == "__main__":
    data = load_transcript(INPUT_FILE)
    chunks = chunk_transcript(data)

    os.makedirs("transcripts", exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(chunks, f, indent=2, ensure_ascii=False)

    print(f"Total chunks created: {len(chunks)}")

    for c in chunks[:3]:
        print("\n---")
        print(f"[{c['start']} - {c['end']}]")
        print(c["text"])