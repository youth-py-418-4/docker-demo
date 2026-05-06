# Docker + FastAPI + Postgres Teaching Sample

This project demonstrates Docker and Docker Compose patterns for development and production environments using FastAPI and PostgreSQL.

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── main.py           # FastAPI application entry
│   ├── config.py         # Configuration management
│   ├── models.py         # Pydantic models
│   ├── database.py       # Database connection
│   └── routers/
│       └── items.py      # Sample CRUD endpoints
├── Dockerfile.dev        # Development image
├── Dockerfile.prod      # Production image
├── docker-compose.dev.yml   # Dev: FastAPI + Postgres
├── docker-compose.prod.yml  # Prod: FastAPI + Postgres + Nginx
├── nginx/
│   └── nginx.conf        # Production reverse proxy
├── requirements.txt
└── README.md
```

## Quick Start

### Development
```bash
docker compose -f docker-compose.dev.yml up --build
```

### Production
```bash
docker compose -f docker-compose.prod.yml up --build
```

## Architecture

| Environment | Services | Purpose |
|-------------|----------|---------|
| Development | FastAPI + Postgres | Local development with hot reload |
| Production | FastAPI + Postgres | Production deployment with resource limits |