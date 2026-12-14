# GenAI practice

Small standalone experiments. Most use Gemini through its OpenAI-compatible endpoint
(`GEMINI_API_KEY` in a `.env` next to the script); several run fully local with Ollama.

| Folder | What it shows | Needs |
|---|---|---|
| `01_tokenization` | tiktoken encode/decode | – |
| `hello_world` | first calls with OpenAI / Gemini | API key |
| `prompts` | zero-shot, few-shot, chain-of-thought, persona prompting | `GEMINI_API_KEY` |
| `hf_basic` | local multimodal model (Gemma 3) with transformers | GPU/RAM, HF access |
| `ollama_fastapi` | FastAPI wrapper around a local Ollama model | Ollama |
| `rag` | PDF → chunks → Ollama embeddings → Qdrant → Gemini answer | Ollama, Qdrant (`docker compose up`), your own PDF: `python rag/index.py my.pdf` |
| `rag_queue` | the same RAG behind a Redis/Valkey job queue (RQ worker + FastAPI) | Valkey/Redis, Qdrant, Ollama |
| `langgraph-basics` | LangGraph basics, Mongo checkpointer, Ollama → Gemini fallback graph | Ollama, MongoDB |
| `weather_agent` | tool-calling agent loops (Gemini, Claude, Ollama variants) | matching API key / Ollama |
| `mem_agent` | long-term memory with mem0 + Qdrant + Neo4j | Ollama, Qdrant, Neo4j (`NEO_*` in `.env`) |
| `voice_agent` | speech-to-text → Gemini → text-to-speech loop | microphone |

Notes
- `weather_agent/agent.py` can run shell commands the model asks for; it asks for
  confirmation before running each one.
- Local services: `docker compose up -d` inside `rag/`, `rag_queue/` or `mem_agent/`.
