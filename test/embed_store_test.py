import json
import os
from sentence_transformers import SentenceTransformer
import chromadb

CHUNKS_FILE = "transcripts/chunks.json"
CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "smart_tutor_chunks"

EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


def load_chunks(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def main():
    if not os.path.exists(CHUNKS_FILE):
        raise FileNotFoundError(f"Chunks file not found: {CHUNKS_FILE}")

    chunks = load_chunks(CHUNKS_FILE)
    if not chunks:
        raise ValueError("No chunks found in chunks.json")

    print("Loading embedding model...")
    model = SentenceTransformer(EMBED_MODEL_NAME)

    print("Preparing texts and metadata...")
    ids = [chunk["chunk_id"] for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [
        {
            "start": float(chunk["start"]),
            "end": float(chunk["end"]),
            "source": "youtube_video"
        }
        for chunk in chunks
    ]

    print(f"Encoding {len(documents)} chunks...")
    embeddings = model.encode(
        documents,
        convert_to_numpy=True,
        normalize_embeddings=True
    ).tolist()

    print("Opening Chroma database...")
    client = chromadb.PersistentClient(path=CHROMA_DIR)

    # Fresh collection for testing
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(name=COLLECTION_NAME)

    print("Adding chunks to Chroma...")
    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings
    )

    print("Stored successfully.")
    print("Total records in collection:", collection.count())


if __name__ == "__main__":
    main()