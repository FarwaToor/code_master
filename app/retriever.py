# #retriever.py
# from sentence_transformers import SentenceTransformer
# import chromadb

# from app.config import EMBED_MODEL_NAME, CHROMA_DIR, COLLECTION_NAME

# embedding_model = SentenceTransformer(EMBED_MODEL_NAME)
# client = chromadb.PersistentClient(path=str(CHROMA_DIR))


# def retrieve_chunks(
#     video_id: str,
#     question: str,
#     n_results: int = 5,
#     max_distance: float = 0.85
# ) -> list[dict]:
#     try:
#         collection = client.get_collection(COLLECTION_NAME)
#     except Exception:
#         raise RuntimeError(
#             "Chroma collection does not exist yet. Process a video first before asking questions."
#         )

#     query_embedding = embedding_model.encode(
#         [question],
#         convert_to_numpy=True,
#         normalize_embeddings=True
#     ).tolist()

#     results = collection.query(
#         query_embeddings=query_embedding,
#         n_results=n_results,
#         where={"video_id": video_id}
#     )

#     docs = results.get("documents", [[]])[0]
#     metas = results.get("metadatas", [[]])[0]
#     distances = results.get("distances", [[]])[0]
#     ids = results.get("ids", [[]])[0]

#     all_results = []
#     for doc, meta, dist, chunk_id in zip(docs, metas, distances, ids):
#         all_results.append({
#             "chunk_id": chunk_id,
#             "text": doc,
#             "start": meta["start"],
#             "end": meta["end"],
#             "video_id": meta["video_id"],
#             "distance": dist,
#         })

#     filtered = [r for r in all_results if r["distance"] <= max_distance]

#     if not filtered:
#         filtered = all_results

#     return filtered

from sentence_transformers import SentenceTransformer
import chromadb

from app.config import EMBED_MODEL_NAME, CHROMA_DIR, COLLECTION_NAME

embedding_model = SentenceTransformer(EMBED_MODEL_NAME)
client = chromadb.PersistentClient(path=str(CHROMA_DIR))

def retrieve_chunks(video_id: str, question: str, n_results: int = 8, max_distance: float = 0.85) -> list:
    """Retrieve semantically relevant chunks based on the question."""
    try:
        collection = client.get_collection(COLLECTION_NAME)
    except Exception:
        raise RuntimeError("Chroma collection does not exist yet. Process a video first.")

    query_embedding = embedding_model.encode([question], convert_to_numpy=True, normalize_embeddings=True).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results,
        where={"video_id": video_id}
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]
    distances = results.get("distances", [[]])[0]
    ids = results.get("ids", [[]])[0]

    filtered = []
    for doc, meta, dist, chunk_id in zip(docs, metas, distances, ids):
        if dist <= max_distance:
            filtered.append({
                "chunk_id": chunk_id,
                "text": doc,
                "start": meta["start"],
                "end": meta["end"],
                "video_id": meta["video_id"],
                "distance": dist,
            })

    return filtered