# chatbotapp-12

An LLM-powered chatbot application

## Overview

This is an LLM-powered chatbot application built with Python and Streamlit.
It uses **llama.cpp** as the model server backend.

| Property | Value |
|---|---|
| Owner | `group:default/owner` |
| System | `app` |
| Model Server | `llama.cpp` |
| Model | `TheBloke/Mistral-7B-Instruct-v0.1-GGUF` |
| Namespace | `development` |

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Set environment variables
export MODEL_SERVER_URL="http://localhost:8080/v1"
export MODEL_NAME="TheBloke/Mistral-7B-Instruct-v0.1-GGUF"

# Run the application
streamlit run app.py
```

The app will be available at `http://localhost:8501`.

## Environment Variables

| Variable | Description | Default |
|---|---|---|
| `MODEL_SERVER_URL` | URL of the LLM inference endpoint | `http://localhost:8080/v1` |
| `MODEL_NAME` | Model identifier for API calls | `TheBloke/Mistral-7B-Instruct-v0.1-GGUF` |
| `MAX_TOKENS` | Maximum tokens per response | `512` |
| `TEMPERATURE` | Sampling temperature | `0.7` |

## Docker

```bash
docker build -t chatbotapp-12:latest .
docker run -p 8501:8501 \
  -e MODEL_SERVER_URL=http://your-model-server:8080/v1 \
  -e MODEL_NAME=TheBloke/Mistral-7B-Instruct-v0.1-GGUF \
  chatbotapp-12:latest
```

## Project Structure

```
├── app.py              ← Streamlit chatbot UI
├── llm_client.py       ← OpenAI-compatible LLM client
├── requirements.txt    ← Python dependencies
├── Dockerfile          ← Multi-stage container build
├── catalog-info.yaml   ← Backstage entity registration
└── docs/index.md       ← TechDocs landing page
```

## Customising

1. **Change the system prompt:** Edit `SYSTEM_PROMPT` in `app.py`
2. **Add memory/history:** The `st.session_state.messages` list already maintains chat history per session
3. **Swap the model:** Update `MODEL_NAME` environment variable — any OpenAI-API-compatible model works
4. **Add document upload:** Extend with a RAG pipeline using the `ai-rag` template as reference

## CI/CD

GitHub Actions pipeline (`.github/workflows/ci.yml`) runs on every push:
- **Lint:** `ruff` + `black`
- **Tests:** `pytest` with coverage
- **Security:** Snyk + Trivy
- **Build:** Docker image → push to `jfrog.company.com/ai-apps/chatbotapp-12`
- **Deploy:** Kubernetes manifest apply to `development`
