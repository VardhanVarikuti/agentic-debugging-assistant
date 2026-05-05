# Agentic Debugging Assistant

An AI-powered debugging system that:
- Parses error logs using local LLM (LM Studio)
- Retrieves relevant knowledge using FAISS
- Generates fixes using Gemini

## Tech Stack
- FastAPI
- FAISS
- Sentence Transformers
- LM Studio (local LLM)
- Gemini API

## Run

```bash
uvicorn app.main:app --reload
```
API
POST /debug

```
{
  "log": "NullPointerException at line 42"
}
```