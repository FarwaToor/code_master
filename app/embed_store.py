#embed_store.py
from sentence_transformers import SentenceTransformer
import chromadb

from app.config import EMBED_MODEL_NAME, CHROMA_DIR, COLLECTION_NAME

model = SentenceTransformer(EMBED_MODEL_NAME)
client = chromadb.PersistentClient(path=str(CHROMA_DIR))


def store_chunks_in_chroma(chunks: list) -> int:
    try:
        collection = client.get_collection(COLLECTION_NAME)
    except Exception:
        collection = client.create_collection(name=COLLECTION_NAME)

    ids = [chunk["chunk_id"] for chunk in chunks]
    documents = [chunk["text"] for chunk in chunks]
    metadatas = [
        {
            "video_id": chunk["video_id"],
            "start": float(chunk["start"]),
            "end": float(chunk["end"]),
        }
        for chunk in chunks
    ]

    embeddings = model.encode(
        documents,
        convert_to_numpy=True,
        normalize_embeddings=True
    ).tolist()

    collection.add(
        ids=ids,
        documents=documents,
        metadatas=metadatas,
        embeddings=embeddings,
    )

    return len(ids)