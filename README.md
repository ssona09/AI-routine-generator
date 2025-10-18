
## 🚀 Quickstart
```bash
cd ai-routine-generator
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Start Ollama in another terminal
ollama pull llama3
ollama serve

# Add your knowledge
mkdir -p data
# (add .txt files as you wish)

# Build vector store
python utils/ingest_data.py

# Run
python app.py
