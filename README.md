# AI Routine Generator

A RAG (Retrieval-Augmented Generation) pipeline that builds personalised daily routines by pulling tips from a local knowledge base and using Llama 3 to synthesise a concise, context-aware routine.

## How It Works

1. **Ingest** — Drop `.txt` files containing tips, habits, or goals into the `data/` folder
2. **Embed** — `ingest_data.py` chunks the documents and builds a local vector store
3. **Retrieve** — At query time, the pipeline retrieves the most relevant chunks from the vector store
4. **Generate** — Llama 3 (via Ollama) synthesises the retrieved context into a personalised routine

## Architecture
```
User Input
    │
    ▼
Vector Store (local embeddings)
    │  retrieves relevant chunks
    ▼
Llama 3 via Ollama (LangChain)
    │  synthesises routine
    ▼
Personalised Daily Routine
```

## Tech Stack

- **LLM**: Llama 3 (local, via Ollama)
- **RAG Framework**: LangChain
- **Embeddings**: Local vector store
- **Language**: Python

## Quickstart
```bash
cd ai-routine-generator
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Start Ollama in another terminal
ollama pull llama3
ollama serve

# Add your knowledge base
mkdir -p data
# Add .txt files with tips, habits, goals etc.

# Build vector store
python utils/ingest_data.py

# Run
python app.py
```

## Example

**Input:** "I want a productive morning routine focused on focus and energy"

**Output:** A synthesised routine pulled from your personal knowledge base, tailored to your input — not a generic list.

## Why I Built This

Exploring how RAG pipelines work end-to-end outside of an enterprise context. This project covers the full lifecycle: document ingestion, chunking, embedding, retrieval, and LLM response generation using a fully local stack with no external API calls.
