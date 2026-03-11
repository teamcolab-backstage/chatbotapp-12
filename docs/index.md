# chatbotapp-12

> **Owner:** group:default/owner | **System:** app | **Status:** Experimental

An LLM-powered chatbot application

## What It Does

An LLM-powered conversational chatbot built with Python and Streamlit. Send natural-language messages and receive AI-generated responses in a chat interface.

**Model Backend:** `llama.cpp` — `TheBloke/Mistral-7B-Instruct-v0.1-GGUF`

## Architecture

```
User Browser
    │ HTTP :8501
    ▼
Streamlit App (app.py)
    │ OpenAI-compatible REST API
    ▼
Model Server (llama.cpp)
    │ loads
    ▼
LLM Model (TheBloke/Mistral-7B-Instruct-v0.1-GGUF)
```

## Running Locally

```bash
pip install -r requirements.txt
export MODEL_SERVER_URL=http://localhost:8080/v1
export MODEL_NAME=TheBloke/Mistral-7B-Instruct-v0.1-GGUF
streamlit run app.py
# → http://localhost:8501
```

## Configuration Reference

| Env Variable | Description | Default |
|---|---|---|
| `MODEL_SERVER_URL` | LLM server endpoint | `http://localhost:8080/v1` |
| `MODEL_NAME` | Model identifier | `TheBloke/Mistral-7B-Instruct-v0.1-GGUF` |
| `MAX_TOKENS` | Max tokens per response | `512` |
| `TEMPERATURE` | Sampling temperature | `0.7` |

## Deployment

Container registry: `jfrog.company.com/ai-apps/chatbotapp-12`
Kubernetes namespace: `development`
