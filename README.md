# Autonomous AI DevOps Agent Platform

A self-hosted multi-agent system for infrastructure management, CI/CD optimization, and automated diagnostics. Powered by Ollama (Llama3 + CodeLlama) with FAISS-based RAG. Zero cloud dependencies.

## Architecture

```
                    +-------------------+
                    |   Next.js 15      |
                    |   Frontend :3000  |
                    +--------+----------+
                             |
                    +--------v----------+
                    |   FastAPI          |
                    |   Backend :8000   |
                    +--+------+------+--+
                       |      |      |
              +--------+  +---+---+  +--------+
              | Redis   |  | FAISS |  | Ollama |
              | :6379   |  | Vector|  | :11434 |
              +---------+  +-------+  +--------+
                                      | Llama3  |
                                      |CodeLlama|
                                      +---------+
```

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Next.js 15, React 19, TypeScript, Tailwind CSS, Zustand, Monaco Editor |
| Backend | FastAPI, Python 3.12+, Pydantic v2, structlog |
| Database | SQLAlchemy async + SQLite + Alembic |
| Cache | Redis 7 |
| Vector DB | FAISS + sentence-transformers (all-MiniLM-L6-v2) |
| LLM | Ollama (Llama3 + CodeLlama) |
| ML | PyTorch (fine-tune + RLHF stubs) |
| Infra | Docker Compose, Kubernetes manifests, GitHub Actions CI |

## Prerequisites

- **Docker** and **Docker Compose** (v2+)
- **Make** (optional, for convenience commands)
- ~16 GB RAM recommended (Ollama models need ~8 GB)

For local development without Docker:
- Python 3.12+
- Node.js 20+
- Redis server
- [Ollama](https://ollama.ai) installed locally

## Quick Start

```bash
# Clone and enter the project
git clone <repo-url>
cd devops-agent-platform

# Full setup: builds images, starts services, pulls LLM models, seeds DB
make setup

# Open the platform
open http://localhost:3000
```

**Demo Login:** `demo@devops.ai` / `demo1234`

> First startup takes several minutes while Ollama pulls Llama3 and CodeLlama models (~4 GB each).

## Agents

| Agent | Description |
|-------|-------------|
| **Infrastructure** | Generates Docker Compose, Kubernetes manifests, and Terraform configs from natural language |
| **Pipeline** | Analyzes CI/CD YAML for anti-patterns, suggests optimizations, generates new pipelines |
| **Heal** | Diagnoses K8s/Docker errors (CrashLoopBackOff, OOMKilled, ImagePullBackOff) and generates remediation commands |
| **Orchestrator** | Coordinates multi-agent workflows with sequential/parallel execution |

## API

Swagger docs available at `http://localhost:8000/docs` when running.

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/auth/register` | POST | Register a new user |
| `/api/v1/auth/login` | POST | Login and receive JWT |
| `/api/v1/agents/run` | POST | Execute an agent task |
| `/api/v1/pipelines/analyze` | POST | Analyze CI/CD pipeline |
| `/api/v1/logs/rag/query` | POST | Query logs via RAG |
| `/api/v1/infra/generate` | POST | Generate infrastructure configs |
| `/health` | GET | Health check |

See [`docs/API.md`](docs/API.md) for full API documentation.

## Development

```bash
# Dev mode with hot reload (backend + frontend)
make dev

# Run backend tests
make test

# Run frontend lint + type check
make test-frontend

# Tail service logs
make logs

# Stop all services
make down

# Stop services and remove volumes
make clean
```

### Project Structure

```
.
├── backend/
│   ├── app/
│   │   ├── agents/        # AI agent implementations
│   │   ├── api/           # FastAPI route handlers
│   │   ├── core/          # Config, security, logging
│   │   ├── db/            # Database + Redis
│   │   ├── ml/            # RAG, vector store, fine-tuning
│   │   ├── models/        # SQLAlchemy models
│   │   ├── schemas/       # Pydantic schemas
│   │   └── main.py        # App entrypoint
│   ├── alembic/           # DB migrations
│   ├── tests/             # Pytest test suite
│   └── sample_data/       # Example logs, pipelines, knowledge base
├── frontend/
│   └── src/
│       ├── app/           # Next.js pages (App Router)
│       ├── components/    # React components + UI primitives
│       ├── hooks/         # Custom hooks (API, auth, WebSocket)
│       ├── lib/           # API client, constants
│       ├── stores/        # Zustand state stores
│       └── types/         # TypeScript type definitions
├── infra/
│   ├── docker/            # Docker Compose config
│   ├── k8s/               # Kubernetes manifests
│   ├── scripts/           # Setup, dev, and seed scripts
│   └── .github/           # CI workflow
├── docs/                  # API documentation
└── Makefile               # Project commands
```

## Configuration

All configuration is via environment variables. Copy the example and customize:

```bash
cp backend/.env.example backend/.env
```

| Variable | Default | Description |
|----------|---------|-------------|
| `SECRET_KEY` | (required) | JWT signing key (min 32 chars) |
| `DATABASE_URL` | `sqlite+aiosqlite:///./devops_agent.db` | Database connection string |
| `REDIS_URL` | `redis://localhost:6379/0` | Redis connection URL |
| `OLLAMA_URL` | `http://localhost:11434` | Ollama API endpoint |
| `OLLAMA_MODEL` | `llama3` | Primary LLM model |
| `OLLAMA_CODE_MODEL` | `codellama` | Code-specialized model |
| `EMBEDDING_MODEL` | `all-MiniLM-L6-v2` | Sentence transformer model |
| `LOG_LEVEL` | `INFO` | Logging level |
| `CORS_ORIGINS` | `http://localhost:3000` | Allowed CORS origins |

## License

MIT
