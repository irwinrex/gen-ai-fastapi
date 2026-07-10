# GenAI FastAPI

Production-ready FastAPI backend with Generative AI capabilities — supporting OpenAI, Anthropic, and other LLM providers via LangChain.

## Stack

- **FastAPI** — async Python web framework
- **LangChain** — unified LLM interface (OpenAI, Anthropic, Ollama)
- **SQLite** / PostgreSQL — database via SQLAlchemy
- **JWT** — stateless authentication
- **Docker** — containerized deployment
- **EC2** — AWS deployment target

## Quick Start

### 1. Clone & Configure

```bash
cp .env.example .env
# Edit .env — set your JWT_SECRET and at least one LLM API key
```

### 2. Run Locally (no Docker)

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### 3. Run with Docker

```bash
docker compose up --build
```

Open http://localhost:8000/docs

## API Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| `GET` | `/health` | No | Health check |
| `POST` | `/api/v1/auth/register` | No | Create account |
| `POST` | `/api/v1/auth/login` | No | Get JWT token |
| `POST` | `/api/v1/chat` | JWT | Chat completion |
| `POST` | `/api/v1/summarize` | JWT | Summarize text |
| `POST` | `/api/v1/generate` | JWT | Generate text |

## Authentication Flow

1. `POST /api/v1/auth/register` — create user
2. `POST /api/v1/auth/login` — get `access_token`
3. Include header: `Authorization: Bearer <token>` on all other requests

## Project Structure

```
app/
├── main.py              # FastAPI app entry point
├── config.py            # Environment-based settings
├── dependencies.py      # Auth & DB dependencies
├── db/database.py       # SQLAlchemy engine & session
├── models/              # Pydantic & SQLAlchemy models
├── core/security.py     # JWT & password hashing
├── core/exceptions.py   # Custom exception handling
├── services/
│   ├── llm_service.py   # LangChain LLM wrapper
│   └── auth_service.py  # Auth business logic
└── api/v1/
    ├── auth.py          # Register / Login
    ├── chat.py          # Chat completion
    ├── summarize.py     # Text summarization
    └── generate.py      # Text generation
```

## Deploy to EC2

### Prerequisites

- Docker installed locally
- EC2 instance (Ubuntu 24.04) with SSH access
- Security group: ports **22**, **80**, **443**, **8000**

### One-Command Deploy

```bash
./deploy.sh ec2-<your-host>.compute-1.amazonaws.com
```

### Manual Deploy

```bash
# On EC2:
sudo apt update && sudo apt install -y docker.io docker-compose-v2
sudo usermod -aG docker $USER
# Log out and back in

# Copy files and run:
docker compose up -d
```

### Production Setup (Nginx + TLS)

```nginx
server {
    listen 80;
    server_name api.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl;
    server_name api.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/api.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.yourdomain.com/privkey.pem;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## Configuration

All config via environment variables (see `.env.example`):

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `JWT_SECRET` | Yes | — | Secret key for JWT signing |
| `OPENAI_API_KEY` | Yes* | — | OpenAI API key |
| `DEFAULT_LLM_PROVIDER` | No | `openai` | LLM provider (`openai`, `anthropic`, `ollama`) |
| `DEFAULT_LLM_MODEL` | No | `gpt-4o-mini` | Model name for chosen provider |
| `DATABASE_URL` | No | `sqlite:///./data/app.db` | Database connection string |
