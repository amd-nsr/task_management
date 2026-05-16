# Task Management API & MCP

Production-oriented backend for team task and project management. The service exposes a REST API for users, projects, tasks, and comments, with JWT authentication, role-based project membership, and an optional MCP (Model Context Protocol) layer for programmatic and agent-driven workflows.

## Overview

Task Management API is designed as a modular, async-first service suitable for integration into internal tools, dashboards, or AI assistants. Core domain operations run through a layered architecture (routes → services → repositories) backed by PostgreSQL. Selected operations are also available as MCP tools for external clients and automation.

### Capabilities

- **User accounts** — registration, authentication, and profile access
- **Projects** — create and manage projects with ownership and membership
- **Tasks** — CRUD-style task management with status workflow (`todo`, `in_progress`, `done`) and assignment
- **Comments** — threaded discussion on tasks
- **Access control** — JWT-protected endpoints with project-scoped authorization
- **MCP integration** — expose auth, project, and task operations as MCP tools
- **Agent runtime** — optional LangChain-based agent that consumes MCP tools (see [AI Agent](#ai-agent))

## Architecture

```text
┌─────────────┐     ┌─────────────┐     ┌──────────────────┐
│  REST API   │     │  MCP Server │     │  Agent (optional)│
│  (FastAPI)  │     │  (fastmcp)  │     │  (LangChain)     │
└──────┬──────┘     └──────┬──────┘     └────────┬─────────┘
       │                   │                      │
       └───────────────────┼──────────────────────┘
                           ▼
                  ┌─────────────────┐
                  │    Services     │
                  └────────┬────────┘
                           ▼
                  ┌─────────────────┐
                  │  Repositories   │
                  └────────┬────────┘
                           ▼
                  ┌─────────────────┐
                  │  PostgreSQL     │
                  │  (asyncpg)      │
                  └─────────────────┘
```

| Layer | Responsibility |
|-------|----------------|
| `app/api` | HTTP routing, dependency injection, request validation |
| `app/services` | Business rules, authorization, orchestration |
| `app/repositories` | Data access and query encapsulation |
| `app/models` | SQLAlchemy ORM entities |
| `app/mcp` | MCP tool definitions and shared service container |
| `app/agent` | MCP client and LangChain agent for natural-language operations |

## Tech Stack

| Component | Technology |
|-----------|------------|
| Runtime | Python 3.11+ |
| API framework | FastAPI |
| ORM | SQLAlchemy 2.x (async) |
| Database driver | asyncpg |
| Migrations | Alembic |
| Configuration | pydantic-settings |
| Authentication | JWT (HS256) via python-jose, bcrypt via passlib |
| MCP | fastmcp |

## Prerequisites

- Python 3.11 or newer
- PostgreSQL 14+
- Virtual environment tool of your choice (`venv`, `uv`, etc.)

## Installation

```bash
git clone <repository-url>
cd task_management

python -m venv .venv
source .venv/bin/activate

pip install -r app/requirements.txt
```

Install additional dependencies for MCP and the agent module when those features are required:

```bash
pip install fastmcp langchain langchain-openai
```

## Configuration

Create a `.env` file in the project root:

```env
database_url=postgresql+asyncpg://USER:PASSWORD@HOST:5432/DB_NAME
secret_key=<strong-random-secret>
access_token_expire_minutes=30
debug=false
app_name=Task Management API
```

| Variable | Description |
|----------|-------------|
| `database_url` | Async PostgreSQL connection string |
| `secret_key` | Signing key for JWT access tokens |
| `access_token_expire_minutes` | Token lifetime (default: 30) |
| `debug` | Enable debug-oriented behavior |
| `app_name` | Application display name |

## Database Setup

Run migrations from the `app` directory (location of `alembic.ini`):

```bash
cd app
alembic upgrade head
cd ..
```

## Running the Service

**API server** (from project root):

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

| Resource | URL |
|----------|-----|
| OpenAPI (Swagger) | `http://localhost:8000/docs` |
| ReDoc | `http://localhost:8000/redoc` |

**MCP server** (from project root):

```bash
python -m app.mcp.run_mcp
```

## Authentication

Protected endpoints require a Bearer token obtained from `POST /auth/login`:

```http
Authorization: Bearer <access_token>
```

Tokens are signed with HS256 using the configured `secret_key`. Register users via `POST /auth/register` before obtaining credentials.

## API Reference

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/auth/register` | Create a new user account |
| `POST` | `/auth/login` | Authenticate and receive an access token |

### Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/users/me` | Current authenticated user |
| `GET` | `/users/{user_id}` | User profile by ID |

### Projects

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/projects` | Create a project |
| `GET` | `/projects` | List projects for the current user (paginated) |
| `GET` | `/projects/{project_id}` | Project details |

### Tasks

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/tasks` | Create a task in a project |
| `GET` | `/tasks/project/{project_id}` | List tasks for a project |
| `GET` | `/tasks` | List tasks with filters and pagination |

Task list supports optional filters: `status`, `assigned_to`.

### Comments

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/comments` | Add a comment to a task |
| `GET` | `/comments/task/{task_id}` | List comments for a task |

## MCP Server

The MCP layer (`app/mcp/`) registers tools for authentication, project management, and task operations. Tools reuse the same service layer as the REST API, ensuring consistent business logic across interfaces.

Tool modules:

- `app/mcp/tools/auth_tools.py`
- `app/mcp/tools/project_tools.py`
- `app/mcp/tools/task_tools.py`

Configure your MCP client to launch `python -m app.mcp.run_mcp` and connect to the **Tasks Management** server.

## AI Agent

The `app/agent/` module provides an optional LangChain ReAct agent that connects to the MCP server, discovers available tools, and executes natural-language requests against the task management domain.

Requires `OPENAI_API_KEY` in the environment and the agent dependencies listed in [Installation](#installation).

## Project Layout

```text
task_management/
├── app/
│   ├── api/              # Routes and HTTP dependencies
│   ├── core/             # Config, security, exceptions, middleware
│   ├── db/               # Engine, session, base metadata
│   ├── models/           # SQLAlchemy models
│   ├── repositories/     # Data access layer
│   ├── services/         # Business logic
│   ├── schemas/          # Pydantic schemas and filters
│   ├── mcp/              # MCP server and tools
│   ├── agent/            # LangChain agent and MCP client
│   ├── alembic/          # Database migrations
│   ├── main.py           # FastAPI application entry
│   └── requirements.txt
├── .env                  # Local configuration (not committed)
└── README.md
```

## Testing

```bash
pytest
```

Test dependencies (`pytest`, `httpx`) are included in `app/requirements.txt`.

## Author

Ahmed Abdelnasser

Backend & Data Engineering | AI Infrastructure | Python Developer​
