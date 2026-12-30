# Atlas Enterprise AI

### Enterprise Knowledge Assistant with RAG, Gemini, LangGraph and Pinecone

**Document Intelligence · Conversational Memory · Guardrails · Human Review · Observability**

## Overview

**Atlas Enterprise AI** is a full-stack knowledge assistant that answers natural-language questions using information from uploaded documents.

It uses Retrieval-Augmented Generation (RAG) to retrieve relevant document content and generate context-based answers with citations.

The application combines FastAPI, LangGraph, Google Gemini, Pinecone vector search, PostgreSQL and a browser-based interface.

This project demonstrates document ingestion, semantic search, conversational memory, safety checks, human-in-the-loop approvals and application monitoring.

> **Project status:** Educational and demonstration project. Core local functionality has been tested. The application is not production-secure as currently implemented.

## Key Features

| Feature | Description |
|---|---|
| Document Upload | Upload documents through the web interface. |
| RAG | Retrieve relevant information from uploaded documents. |
| AI Responses | Generate answers using Google Gemini. |
| Semantic Search | Store and search document embeddings using Pinecone. |
| Document Storage | Store uploaded documents locally. |
| Conversation Memory | Save chat history in PostgreSQL. |
| LangGraph | Coordinate the retrieval and response workflow. |
| Guardrails | Apply deterministic input and output checks. |
| Human Review | Create and review approval requests. |
| Audit Logs | Record application events in PostgreSQL. |
| Observability | Optional GlassFlow Rius instrumentation. |
| Dashboard | Access chat, documents, approvals and metrics through a web interface. |

## Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI, Uvicorn |
| Frontend | HTML, CSS, JavaScript |
| AI Model | Google Gemini |
| Embeddings | Gemini Embedding |
| Embedding Model | `gemini-embedding-001` |
| Vector Database | Pinecone |
| Embedding Dimensions | 1024 |
| Relational Database | PostgreSQL |
| Workflow Orchestration | LangGraph |
| Document Storage | Local filesystem |
| Observability | GlassFlow Rius |
| Deployment | Render (deployment configuration to be completed) |

## Architecture

```mermaid
flowchart TD
    U[User / Browser] --> API[FastAPI Backend]

    U -->|Upload document| API
    API --> STORAGE[Local Document Storage]
    API --> ING[Document Ingestion]

    ING --> STORAGE
    ING --> EMB[Gemini Embeddings]
    EMB --> PC[Pinecone Vector Database]
    ING --> DB[(PostgreSQL)]

    U -->|Ask question| API
    API --> GRAPH[LangGraph Workflow]
    GRAPH --> PC
    GRAPH --> DB
    GRAPH --> GEM[Gemini Chat Model]

    GEM --> GRAPH
    GRAPH --> API
    API --> U

    API --> DB
    API -.-> RIUS[Optional Rius Observability]
```

## Repository Structure

```text
Atlas-Enterprise-AI/
│
├── app/
│   ├── main.py
│   ├── graph.py
│   ├── rag.py
│   ├── vector.py
│   ├── aws.py
│   ├── db.py
│   ├── memory.py
│   ├── guardrails.py
│   ├── observability.py
│   ├── config.py
│   ├── templates/
│   └── static/
│
├── worker/
│   └── ingest.py
│
├── scripts/
│   └── init_db.py
│
├── storage/
│   └── uploads/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

**Note:** `app/aws.py` retains its original filename, but its AI client implementation has been adapted to use Google Gemini.

## Prerequisites

- Python 3.12
- Google Gemini API key
- Pinecone account and API key
- PostgreSQL database
- Git
- VS Code (recommended)

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Atlas-Enterprise-AI
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` as a template.

Add your own credentials to `.env`:

- Gemini API key
- Pinecone API key
- PostgreSQL database URL

The application configuration is defined in `app/config.py`.

**Never upload `.env` or real API keys to GitHub.**

### 5. Initialize the database

```bash
python scripts/init_db.py
```

This initializes the required PostgreSQL tables.

### 6. Start the application

```bash
python -m uvicorn app.main:app --reload
```

Open the application in your browser:

http://127.0.0.1:8000

Live Demo
Live Website: https://atlas-enterprise-ai-gemini.onrender.com

GitHub Repository:https://github.com/bhosle26/Atlas-Enterprise-AI

How It Works

## How It Works

1. A user uploads a document through the web interface.
2. The application saves the document in local storage.
3. The ingestion process extracts and processes the document text.
4. Gemini converts the text into numerical embeddings.
5. Pinecone stores the embeddings for semantic search.
6. A user asks a question through the chat interface.
7. LangGraph coordinates retrieval and response generation.
8. Pinecone retrieves relevant document passages.
9. Gemini generates an answer using the retrieved information.
10. The application displays the answer and supporting sources.

PostgreSQL stores document metadata, conversation history, approval records, feedback and audit events.

## Testing

The following functionality has been tested locally:

- Application startup and import.
- Python syntax compilation.
- Gemini embedding generation.
- Pinecone connection and vector indexing.
- PostgreSQL connection and database initialization.
- Document upload and ingestion.
- Retrieval-based question answering with citations.
- Conversation interface.
- Approval request creation and decision recording.
- Metrics dashboard.

## Important Limitations

- The current application uses a demonstration identity, not real user authentication.
- Production-grade authorization and tenant isolation require further implementation.
- Approval decisions record whether a request was approved or rejected; they do not execute the requested action.
- Local document storage is suitable for local demonstrations. Online deployment requires persistent shared storage to preserve uploaded documents.
- Observability is optional and disabled by default.
- The application requires additional security, testing, monitoring and deployment work before production use.

## Security

- Keep API keys and database credentials in `.env`.
- Never commit `.env` to GitHub.
- Use environment variables for deployment secrets.
- Restrict database and API access.
- Implement authentication and authorization before allowing real users.
- Configure persistent document storage for online deployment.

## Future Improvements

- Implement real user authentication.
- Add role-based access control.
- Add document deletion and management functionality.
- Implement persistent cloud document storage.
- Add automated testing.
- Improve monitoring and deployment reliability.
- Add production-grade security and tenant isolation.

## Project Scope

Atlas Enterprise AI demonstrates how modern AI components can work together to build an enterprise-style document intelligence application.

It combines retrieval-augmented generation, semantic search, conversational memory, workflow orchestration and human review into one application.

---

**Atlas Enterprise AI — Building intelligent knowledge assistants with modern AI technologies.**
