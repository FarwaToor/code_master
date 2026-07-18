# #rag.py


import requests
from sentence_transformers import CrossEncoder
from app.config import OLLAMA_URL, OLLAMA_MODEL
from app.retriever import retrieve_chunks

# Reranker for reranking the retrieved chunks
reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def rerank_chunks(question: str, chunks: list[dict], top_k: int = 3) -> list[dict]:
    """Rerank the retrieved chunks using a CrossEncoder for better precision."""
    if not chunks:
        return []

    # Create pairs of (question, chunk_text) for reranking
    pairs = [(question, chunk["text"]) for chunk in chunks]

    # Get scores for each pair (question, chunk_text)
    scores = reranker.predict(pairs)

    # Combine scores with chunks and sort by rerank_score
    rescored = []
    for chunk, score in zip(chunks, scores):
        item = dict(chunk)
        item["rerank_score"] = float(score)
        rescored.append(item)

    # Sort by rerank score, descending
    rescored.sort(key=lambda x: x["rerank_score"], reverse=True)
    return rescored[:top_k]

# def build_prompt(question: str, context_chunks: list[dict]) -> str:
#     if not context_chunks:
#         return f"""
# You are Smart Tutor.

# You must answer ONLY from the transcript of the selected video.

# No relevant transcript context was found for this question.

# User Question:
# {question}

# Answer exactly:
# The answer is not available in the transcript of this video.
# """.strip()

#     context_text = "\n\n".join(
#         f"[{c['start']} - {c['end']}] {c['text']}"
#         for c in context_chunks
#     )

#     return f"""
# You are Smart Tutor, an AI study assistant.

# You must answer ONLY from the transcript context below.

# STRICT RULES:
# - Do not use outside knowledge.
# - Do not answer from general knowledge.
# - Do not mention previous conversations.
# - Do not apologize unnecessarily.
# - If the transcript contains the answer, answer from it directly.
# - If the transcript contains only partial information, give the best partial answer.
# - If the transcript does not contain the answer, say exactly:
#   The answer is not available in the transcript of this video.
# - Mention relevant timestamps naturally when relevant.
# - Never say you do not have access to the video if transcript context is provided.
# - Never ask the user to provide the video content again.

# Transcript Context:
# {context_text}

# User Question:
# {question}

# Answer:
# """.strip()

def build_prompt(question: str, context_chunks: list[dict]) -> str:
    # Check if context chunks are available
    if not context_chunks:
        if any(keyword in question.lower() for keyword in ["summarize", "summary", "overview"]):
            return f"""
You are Smart Tutor.

You must answer ONLY from the transcript of the selected video.

No relevant transcript context was found for this question.

User Question:
{question}

Answer exactly:
As no relevant information was found, I will provide a general summary of the video based on the transcript, if available. 
Please make sure to ask for specific sections or transcripts next time for more accurate information.
""".strip()

        # General fallback when no chunks are found
        return f"""
You are Smart Tutor.

You must answer ONLY from the transcript of the selected video.

No relevant transcript context was found for this question.

User Question:
{question}

Answer exactly:
The answer is not available in the transcript of this video.
""".strip()

    # If context chunks are found, create the context text
    context_text = "\n\n".join(
        f"[{c['start']} - {c['end']}] {c['text']}"
        for c in context_chunks
    )

    # Create the prompt for Smart Tutor with strict instructions
    return f"""
You are Smart Tutor, an AI study assistant.

You must answer ONLY from the transcript context below.

STRICT RULES:
- Do not use outside knowledge.
- Do not answer from general knowledge.
- Do not mention previous conversations.
- Do not apologize unnecessarily.
- If the transcript contains the answer, answer from it directly.
- If the transcript contains only partial information, give the best partial answer.
- If the transcript does not contain the answer, say exactly:
  The answer is not available in the transcript of this video.
- Mention relevant timestamps naturally when relevant.
- Never say you do not have access to the video if transcript context is provided.
- Never ask the user to provide the video content again.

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
        "stream": False,
    }

    response = requests.post(OLLAMA_URL, json=payload, timeout=120)
    response.raise_for_status()
    return response.json()["response"]

# def ask_question(video_id: str, question: str) -> dict:
#     summary_keywords = ["summary", "summarize", "one line summary", "what we learn", "overview"]
#     is_summary_query = any(k in question.lower() for k in summary_keywords)

#     # Retrieve chunks from the video
#     retrieved_chunks = retrieve_chunks(
#         video_id=video_id,
#         question=question,
#         n_results=12 if is_summary_query else 8,
#         max_distance=0.95 if is_summary_query else 0.90
#     )

#     # Rerank chunks based on relevance to the question
#     context_chunks = rerank_chunks(
#         question=question,
#         chunks=retrieved_chunks,
#         top_k=5 if is_summary_query else 3
#     )

#     # Build the prompt and ask Ollama
#     prompt = build_prompt(question, context_chunks)
#     answer = ask_ollama(prompt)

#     return {
#         "video_id": video_id,
#         "question": question,
#         "answer": answer,
#         "sources": context_chunks,
#     }


def summarize_chunks(chunks: list[dict], top_k: int = 3) -> list:
    """Summarize the retrieved chunks."""
    summarized_chunks = []

    for chunk in chunks[:top_k]:  # Select the top-k most relevant chunks
        text = chunk['text']
        # Apply summarization logic or use an LLM to summarize the chunk (optional)
        summarized_text = text[:min(300, len(text))]  # A simple approach, take the first 300 characters
        summarized_chunks.append({
            "chunk_id": chunk["chunk_id"],
            "text": summarized_text,
            "start": chunk["start"],
            "end": chunk["end"],
            "video_id": chunk["video_id"],
            "distance": chunk["distance"]
        })

    return summarized_chunks

# def ask_question(video_id: str, question: str) -> dict:
#     summary_keywords = ["summary", "summarize", "one line summary", "what we learn", "overview"]
#     is_summary_query = any(k in question.lower() for k in summary_keywords)

#     # Retrieve chunks from the video
#     retrieved_chunks = retrieve_chunks(
#         video_id=video_id,
#         question=question,
#         n_results=12 if is_summary_query else 8,
#         max_distance=0.95 if is_summary_query else 0.90
#     )

#     # Summarize the chunks
#     context_chunks = summarize_chunks(retrieved_chunks, top_k=3 if is_summary_query else 1)

#     # Build the prompt and ask Ollama
#     prompt = build_prompt(question, context_chunks)
#     answer = ask_ollama(prompt)

#     return {
#         "video_id": video_id,
#         "question": question,
#         "answer": answer,
#         "sources": context_chunks,
#     }


def ask_question(video_id: str, question: str) -> dict:
    # Check if it's a summary query
    summary_keywords = ["summary", "summarize", "what is this video about", "overview"]
    is_summary_query = any(k in question.lower() for k in summary_keywords)

    # Retrieve chunks based on the question
    retrieved_chunks = retrieve_chunks(
        video_id=video_id,
        question=question,
        n_results=12 if is_summary_query else 8,
        max_distance=0.95 if is_summary_query else 0.90
    )

    if is_summary_query:
        # Summarize the chunks if it's a summary-related query
        context_chunks = summarize_chunks(retrieved_chunks, top_k=3)
    else:
        # Otherwise, just use the top 3 most relevant chunks
        context_chunks = rerank_chunks(
            question=question,
            chunks=retrieved_chunks,
            top_k=3
        )

    # Build the prompt and get the answer from the LLM
    prompt = build_prompt(question, context_chunks)
    answer = ask_ollama(prompt)

    return {
        "video_id": video_id,
        "question": question,
        "answer": answer,
        "sources": context_chunks,
    }