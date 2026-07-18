# Smart Tutor — YouTube Video RAG Assistant

Turn any YouTube video into an interactive study companion. Paste a URL, let Smart
Tutor download and transcribe the audio, then ask questions and get answers grounded
in what was actually said. Fully local and private — no data leaves your machine.

## How it works

```
YouTube URL → download audio → convert to WAV (FFmpeg) → Whisper transcription
→ chunk transcript → embed (BGE) → store in ChromaDB
→ ask question → retrieve + rerank chunks → answer with local LLM
```

## Features

- Download YouTube audio with `yt-dlp`
- Transcribe with faster-whisper
- Semantic chunking + BGE embeddings stored in ChromaDB
- CrossEncoder reranking for higher-quality retrieval
- Local answering via Ollama (no API keys, fully private)
- Streamlit chat UI

## Tech stack

| Layer | Technology |
|-------|-----------|
| Language | Python |
| UI | Streamlit |
| Download | yt-dlp + FFmpeg |
| Transcription | faster-whisper |
| Embeddings | sentence-transformers (`BAAI/bge-base-en-v1.5`) |
| Vector DB | ChromaDB |
| Reranking | CrossEncoder |
| LLM | Ollama (`qwen2.5:3b` by default) |

## Setup

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

pip install -r requirements.txt
```

**Prerequisites**

- [FFmpeg](https://ffmpeg.org/) on your `PATH` (or set `FFMPEG_PATH` to its location).
- [Ollama](https://ollama.com) running locally: `ollama pull qwen2.5:3b`

## Run

```bash
streamlit run app.py
```

## Project structure

```
code_master/
├── app/
│   ├── audio_extractor.py   # media → WAV via FFmpeg
│   ├── chunker.py           # transcript chunking
│   ├── config.py            # paths, model names, FFmpeg/Ollama config
│   ├── downloader.py        # yt-dlp wrapper
│   ├── embed_store.py       # embeddings + ChromaDB
│   ├── pipeline.py          # end-to-end ingestion pipeline
│   ├── rag.py               # answer generation
│   ├── retriever.py         # retrieval + reranking
│   ├── session.py           # per-video session state
│   └── transcriber.py       # faster-whisper wrapper
├── app.py                   # Streamlit entry point
├── test/                    # component test scripts
├── data/                    # generated at runtime (git-ignored)
└── requirements.txt
```
