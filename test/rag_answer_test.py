from sentence_transformers import SentenceTransformer
import chromadb
import requests

CHROMA_DIR = "chroma_db"
COLLECTION_NAME = "smart_tutor_chunks"
EMBED_MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "qwen2.5:3b"


def retrieve_context(query: str, n_results: int = 3):
    model = SentenceTransformer(EMBED_MODEL_NAME)
    client = chromadb.PersistentClient(path=CHROMA_DIR)
    collection = client.get_collection(COLLECTION_NAME)

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=query_embedding,
        n_results=n_results
    )

    docs = results.get("documents", [[]])[0]
    metas = results.get("metadatas", [[]])[0]

    context_blocks = []
    for doc, meta in zip(docs, metas):
        block = f"[{meta['start']} - {meta['end']}] {doc}"
        context_blocks.append(block)

    return context_blocks


def build_prompt(question: str, context_blocks: list[str]) -> str:
    context_text = "\n\n".join(context_blocks)

    return f"""
You are Smart Tutor, an AI study assistant.

Answer the user's question using ONLY the transcript context below.

IMPORTANT RULES:
- Do NOT say "not available" if partial answer exists.
- Use the context to give the best possible answer.
- Only say "The answer is not available in the transcript" if absolutely NOTHING is relevant.
- Always include timestamps from the context.

Transcript Context:
{context_text}

User Question:
{question}

Answer:
""".strip()


def ask_ollama(prompt: str) -> str:
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()["response"]


if __name__ == "__main__":
    question = input("Ask something about the video: ").strip()

    context_blocks = retrieve_context(question, n_results=3)

    print("\nRetrieved Context:\n")
    for block in context_blocks:
        print(block)
        print("-" * 80)

    prompt = build_prompt(question, context_blocks)
    answer = ask_ollama(prompt)

    print("\nFinal Answer:\n")
    print(answer)