# #chunker.py
# import json
# from pathlib import Path

# from app.config import CHUNKS_DIR


# def chunk_transcript(video_id: str, transcript_data: dict, max_words: int = 100, overlap_segments: int = 1) -> list:
#     segments = transcript_data["segments"]
#     chunks = []

#     i = 0
#     chunk_num = 1

#     while i < len(segments):
#         current_texts = []
#         current_words = 0
#         start_time = segments[i]["start"]
#         end_time = segments[i]["end"]
#         j = i

#         while j < len(segments):
#             seg_text = segments[j]["text"]
#             seg_words = len(seg_text.split())

#             if current_words + seg_words > max_words and current_texts:
#                 break

#             current_texts.append(seg_text)
#             current_words += seg_words
#             end_time = segments[j]["end"]
#             j += 1

#         chunks.append({
#             "chunk_id": f"{video_id}_chunk_{chunk_num}",
#             "video_id": video_id,
#             "text": " ".join(current_texts),
#             "start": start_time,
#             "end": end_time,
#         })

#         chunk_num += 1
#         i = max(i + 1, j - overlap_segments)

#         if j <= i:
#             i = j

#     output_file = CHUNKS_DIR / f"{video_id}.json"
#     with open(output_file, "w", encoding="utf-8") as f:
#         json.dump(chunks, f, ensure_ascii=False, indent=2)

#     return chunks

import json
from pathlib import Path

from app.config import CHUNKS_DIR

def is_good_break(text: str) -> bool:
    """Checks if a segment ends in a good break point (i.e., sentence-ending punctuation)."""
    text = text.strip()
    return text.endswith((".", "?", "!", ":"))

def chunk_transcript(video_id: str, transcript_data: dict, target_words: int = 150, max_words: int = 200, overlap_segments: int = 1) -> list:
    """Create semantic chunks based on pauses and sentence boundaries."""
    segments = transcript_data["segments"]
    chunks = []
    i = 0
    chunk_num = 1

    while i < len(segments):
        current_texts = []
        current_words = 0
        start_time = segments[i]["start"]
        end_time = segments[i]["end"]
        last_end = None
        j = i

        while j < len(segments):
            seg = segments[j]
            seg_text = seg["text"].strip()
            seg_words = len(seg_text.split())

            # Pause-aware break: Stop if the gap between segments is too long
            if last_end is not None:
                gap = seg["start"] - last_end
                if current_words >= target_words and gap > 1.5:  # Adjust the pause gap threshold here
                    break

            # Stop if chunk exceeds max words and current chunk is not empty
            if current_words + seg_words > max_words and current_words >= target_words:
                break

            current_texts.append(seg_text)
            current_words += seg_words
            end_time = seg["end"]
            last_end = seg["end"]

            # Stop at good sentence breaks (semantic chunk boundaries)
            if current_words >= target_words and is_good_break(seg_text):
                j += 1
                break

            j += 1

        chunk_text = " ".join(current_texts).strip()
        if chunk_text:
            chunks.append({
                "chunk_id": f"{video_id}_chunk_{chunk_num}",
                "video_id": video_id,
                "text": chunk_text,
                "start": start_time,
                "end": end_time,
            })
            chunk_num += 1

        next_i = max(i + 1, j - overlap_segments)
        i = next_i if next_i > i else j

    output_file = CHUNKS_DIR / f"{video_id}.json"
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

    return chunks