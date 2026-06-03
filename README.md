# FastAPI Production Learning Roadmap
### Build an AI Knowledge Workspace API — Phase by Phase

> **Project Vision:** A single production-grade application built incrementally — a mix of Notion + ChatGPT + Document Search + Team Workspace. Every phase introduces real-world backend concepts that build on the previous one.

---

## How to Use This Roadmap

Each phase has:
- **Goal** — what you're building
- **Topics to Study** — concepts to learn *before or during* coding
- **What to Build** — concrete deliverables
- **Key Libraries/Tools** — exact packages to use

Check off phases as you complete them. Each phase assumes the previous ones are done.

---

## Phase Checklist Overview

| # | Phase | Core Skill | Status |
|---|-------|-----------|--------|
| 1 | Professional Project Setup | Project Structure & Config | ☐ |
| 2 | Database Layer | PostgreSQL + SQLAlchemy | ☐ |
| 3 | Authentication System | JWT + Security | ☐ |
| 4 | Dependency Injection | FastAPI DI System | ☐ |
| 5 | Middleware | Request Lifecycle | ☐ |
| 6 | User Management | RBAC + Profiles | ☐ |
| 7 | Repository Pattern | Clean Architecture | ☐ |
| 8 | Workspace Module | Relationships + Ownership | ☐ |
| 9 | Team Collaboration | Many-to-Many + Auth | ☐ |
| 10 | File Upload System | Multipart + Storage | ☐ |
| 11 | Background Tasks | Celery + Redis | ☐ |
| 12 | Redis Integration | Caching + Rate Limiting | ☐ |
| 13 | AI Integration (Beginner) | LLM APIs | ☐ |
| 14 | RAG System | Embeddings + Vector DB | ☐ |
| 15 | Streaming Responses | SSE + WebSockets | ☐ |
| 16 | Event Driven Architecture | Pub/Sub + Domain Events | ☐ |
| 17 | Rate Limiting | DDoS Protection | ☐ |
| 18 | Observability | Monitoring + Tracing | ☐ |
| 19 | Testing | pytest + Coverage | ☐ |
| 20 | Docker | Containerization | ☐ |
| 21 | CI/CD | GitHub Actions | ☐ |
| 22 | Production Deployment | Cloud + Nginx | ☐ |
| 23 | Billing System | Stripe + Webhooks | ☐ |
| 24 | Admin Panel | Audit Logs | ☐ |
| 25 | Enterprise Features | Multi-tenancy + SSO | ☐ |

---

## Phase 1 — Professional Project Setup

**Goal:** Learn how production projects are organized from day one.

### Topics to Study
- FastAPI application factory pattern
- `uv` package manager (modern alternative to pip/poetry)
- Environment variables and `.env` files
- Pydantic `BaseSettings` for typed config management
- Python logging best practices
- Project layering (api / core / services / models)

### What to Build
```
GET /          → Welcome message
GET /health    → App health check with version info
```

### Project Structure to Create
```
app/
├── api/v1/
├── core/
│   ├── config.py      ← BaseSettings class
│   ├── logger.py      ← Structured logging setup
│   └── database.py    ← (placeholder for Phase 2)
├── main.py
.env
pyproject.toml
```

### Key Libraries
```
fastapi
uvicorn[standard]
pydantic-settings
python-dotenv
```

### Key Concepts
- `BaseSettings` reads from `.env` automatically
- Never hardcode secrets — use environment variables
- `lifespan` context manager for startup/shutdown events

---

## Phase 2 — Database Layer

**Goal:** Create a reusable, production-ready database architecture.

### Topics to Study
- PostgreSQL fundamentals (tables, indexes, constraints)
- SQLAlchemy 2.0 — declarative models, async sessions
- Alembic — database migrations
- Connection pooling (why it matters in production)
- ORM relationships (one-to-one, one-to-many, many-to-many)

### What to Build
```python
# Table: users
User(id, email, hashed_password, created_at, is_active)
```

### Key Files to Create
```
app/
├── core/database.py       ← engine, session factory
├── models/user.py         ← SQLAlchemy User model
├── models/base.py         ← shared Base, timestamps
alembic/
alembic.ini
```

### Key Libraries
```
sqlalchemy[asyncio]
asyncpg
alembic
psycopg2-binary
```

### Key Concepts
- `AsyncSession` vs sync session — always use async in FastAPI
- `alembic revision --autogenerate` to generate migrations
- `Base.metadata.create_all()` is for dev only, not production

---

## Phase 3 — Authentication System

**Goal:** Build a secure, production-grade login system.

### Topics to Study
- JWT structure (header.payload.signature)
- Access tokens vs Refresh tokens
- Token rotation and expiry strategy
- Password hashing with bcrypt
- Cookie-based vs Authorization header auth
- OWASP authentication best practices

### Routes to Build
```
POST /auth/register   → Create new user account
POST /auth/login      → Return access + refresh tokens
POST /auth/refresh    → Exchange refresh token for new access token
POST /auth/logout     → Invalidate refresh token
```

### Key Files to Create
```
app/
├── api/v1/auth/
│   ├── router.py
│   └── schemas.py
├── core/security.py       ← token creation, password hashing
├── services/auth.py       ← business logic
```

### Key Libraries
```
python-jose[cryptography]
passlib[bcrypt]
python-multipart
```

### Key Concepts
- Access token: short-lived (15 min), stored in memory
- Refresh token: long-lived (7 days), stored in httpOnly cookie
- Never store raw passwords — always hash with bcrypt
- Use `SECRET_KEY` from environment, never hardcode

---

## Phase 4 — Dependency Injection

**Goal:** Master FastAPI's most powerful feature — clean, reusable dependencies.

### Topics to Study
- FastAPI `Depends()` system — how it works internally
- Scoped dependencies (request-level vs app-level)
- Dependency chains (dependencies that depend on dependencies)
- Yield dependencies for resource cleanup

### What to Build
```python
get_db()              → Yields a DB session, closes after request
get_current_user()    → Decodes JWT, returns User object
get_workspace()       → Fetches workspace, checks membership
get_admin_user()      → Extends get_current_user with role check
```

### Key File
```
app/dependencies/
├── auth.py       ← get_current_user, get_admin_user
├── database.py   ← get_db
└── workspace.py  ← get_workspace
```

### Key Concepts
- `Depends()` creates a dependency graph — FastAPI resolves it automatically
- Use `yield` for dependencies that need teardown (DB sessions, locks)
- Dependencies can be reused across any number of routes

---

## Phase 5 — Middleware

**Goal:** Add cross-cutting production concerns at the request/response layer.

### Topics to Study
- ASGI middleware — how it wraps every request
- Request lifecycle (receive → process → send)
- CORS — why it matters and how to configure it
- Structured logging with request context
- Global exception handling patterns

### What to Build

| Middleware | Purpose |
|-----------|---------|
| `RequestIDMiddleware` | Attach a unique `X-Request-ID` to every request |
| `TimingMiddleware` | Log response time for every endpoint |
| `CORSMiddleware` | Allow/deny cross-origin requests |
| `ExceptionMiddleware` | Return consistent JSON error shapes |

### Key File
```
app/middleware/
├── request_id.py
├── timing.py
└── exception_handler.py
```

### Key Libraries
```
starlette   (comes with FastAPI)
```

### Key Concepts
- Middleware runs for every request, before routing — keep it fast
- Always return consistent error shapes: `{error, message, request_id}`
- Add `request_id` to all log lines for traceability

---

## Phase 6 — User Management

**Goal:** Build authenticated user profile management with role-based access.

### Topics to Study
- RBAC (Role-Based Access Control) — roles, permissions, policies
- Soft delete vs hard delete
- Profile update patterns (partial updates with PATCH)
- Password change flows

### Routes to Build
```
GET    /users/me        → Return current user's profile
PATCH  /users/me        → Update profile (name, avatar, etc.)
DELETE /users/me        → Soft-delete account
```

### Key Concepts
- `PATCH` uses partial updates — only fields sent are changed
- Soft delete: set `is_active = False`, don't actually delete the row
- Always re-authenticate before sensitive operations (password change)

---

## Phase 7 — Repository Pattern

**Goal:** Separate database logic from business logic for clean, testable code.

### Topics to Study
- Repository pattern — what it is and why it matters
- Service layer — orchestrates business logic
- Difference between: route → service → repository → DB
- Dependency Injection with repositories
- Interface-based design for testability

### Architecture to Implement
```
Route (HTTP layer)
  ↓  validates input
Service (business logic)
  ↓  orchestrates rules
Repository (data access)
  ↓  speaks to DB
Database
```

### Key Files to Create
```
app/
├── repositories/
│   ├── base.py          ← generic CRUD base class
│   └── user.py          ← UserRepository
├── services/
│   └── user.py          ← UserService
```

### Key Concepts
- Repository only does DB operations — no business rules
- Service only does business logic — no SQL
- Routes only do HTTP — no business logic, no SQL
- This separation makes unit testing vastly easier

---

## Phase 8 — Workspace Module

**Goal:** Build a multi-workspace system with ownership.

### Topics to Study
- One-to-many relationships in SQLAlchemy
- Ownership models (user owns workspace)
- Cascade deletes
- Query optimization with eager loading (`selectinload`, `joinedload`)

### Routes to Build
```
POST    /workspaces           → Create workspace
GET     /workspaces           → List user's workspaces
GET     /workspaces/{id}      → Get single workspace
PATCH   /workspaces/{id}      → Update workspace
DELETE  /workspaces/{id}      → Delete workspace
```

### Tables
```python
User        (id, email, ...)
Workspace   (id, name, owner_id → User.id, created_at)
```

### Key Concepts
- Always check ownership before allowing mutations
- Use `selectinload` to avoid N+1 query problems
- Workspace slug for human-readable URLs (e.g., `/workspaces/my-team`)

---

## Phase 9 — Team Collaboration

**Goal:** Allow multiple users to share a workspace with roles.

### Topics to Study
- Many-to-many relationships with association tables
- Invitation flows (invite → pending → accepted)
- Authorization vs Authentication (who you are vs what you can do)
- Enum types for roles (owner, admin, member, viewer)

### Routes to Build
```
POST  /workspaces/{id}/invite    → Send invite to user by email
POST  /workspaces/{id}/accept    → Accept pending invitation
GET   /workspaces/{id}/members   → List all members
DELETE /workspaces/{id}/members/{uid} → Remove member
```

### Tables
```python
User        (id, email, ...)
Workspace   (id, name, owner_id, ...)
Membership  (id, user_id, workspace_id, role, status, invited_at)
```

### Key Concepts
- Membership table is the join table with extra fields (role, status)
- Only workspace owners/admins can invite others
- Pending invitations should expire (add `expires_at` column)

---

## Phase 10 — File Upload System

**Goal:** Accept, validate, and store uploaded documents.

### Topics to Study
- Multipart form uploads in FastAPI
- File validation (type, size, content)
- Local file storage vs cloud storage (S3)
- Async file I/O
- File naming strategies (UUIDs to prevent collisions)

### Routes to Build
```
POST   /documents/upload       → Upload a file
GET    /documents              → List documents in workspace
DELETE /documents/{id}         → Delete document
```

### Storage Strategy
```
Phase 10: Local disk storage → /uploads/{workspace_id}/{uuid}.pdf
Phase 22: Migrate to AWS S3  → s3://bucket/{workspace_id}/{uuid}.pdf
```

### Key Libraries
```
python-multipart
aiofiles
boto3          (for S3, later)
```

### Key Concepts
- Validate MIME type server-side — never trust the client's file extension
- Store original filename in DB, use UUID as actual filename on disk
- Set max file size limits to prevent abuse

---

## Phase 11 — Background Tasks

**Goal:** Process uploaded files asynchronously without blocking the API.

### Topics to Study
- FastAPI `BackgroundTasks` — simple, in-process tasks
- Celery — distributed task queue for heavy work
- Redis as a message broker
- Task states (PENDING → STARTED → SUCCESS/FAILURE)
- Retry strategies and dead-letter queues

### Processing Pipeline
```
User uploads PDF
    ↓
API returns 202 Accepted immediately
    ↓  (background)
Extract text from PDF
    ↓
Chunk into paragraphs
    ↓
Store chunks in DB
    ↓
Update document status → "processed"
```

### Key Libraries
```
celery
redis
pypdf2 or pdfplumber    (PDF text extraction)
flower                  (Celery monitoring UI)
```

### Key Concepts
- Use `BackgroundTasks` for lightweight tasks (emails, logging)
- Use Celery for heavy tasks (PDF processing, AI calls)
- Always return a task ID so clients can poll for status

---

## Phase 12 — Redis Integration

**Goal:** Use Redis for caching, sessions, and rate limiting.

### Topics to Study
- Redis data structures (strings, hashes, sorted sets, lists)
- Cache invalidation strategies (TTL, explicit invalidation)
- Cache-aside pattern
- Redis for session storage
- Atomic operations with Redis (INCR for rate limiting)

### Use Cases to Implement
```
1. Cache workspace details (TTL: 5 min)
2. Cache user profile (TTL: 1 min, invalidate on update)
3. Rate limit counter per user
4. Session/token blacklist for logout
```

### Key Libraries
```
redis[asyncio]
hiredis        (faster Redis client)
```

### Key Concepts
- Always set TTL on cached keys — never cache forever
- Cache at the service layer, not the route layer
- Use Redis `SETEX` for atomic set + expire

---

## Phase 13 — AI Integration (Beginner)

**Goal:** Add your first AI-powered endpoint.

### Topics to Study
- OpenAI (or compatible) API — chat completions
- Prompt engineering fundamentals
- System prompts vs user prompts
- Structured outputs with JSON mode
- API key management and cost control
- Token counting and context limits

### Route to Build
```
POST /chat        → Send a message, get an AI response
```

### Request/Response Flow
```
User sends message
    ↓
FastAPI receives request
    ↓
Build prompt with context
    ↓
Call OpenAI API
    ↓
Return response to user
    ↓
Store conversation in DB
```

### Key Libraries
```
openai
tiktoken    (token counting)
```

### Key Concepts
- Never expose API keys in responses or logs
- Always implement a token budget per user/workspace
- Store conversation history in DB to maintain context

---

## Phase 14 — RAG System

**Goal:** Let users chat with their own uploaded documents.

### Topics to Study
- What are embeddings (semantic vector representations)
- Vector databases and similarity search (cosine similarity)
- Chunking strategies (fixed size, sentence-based, semantic)
- RAG pipeline: retrieve → augment → generate
- Reranking results for better accuracy

### Full RAG Pipeline
```
PDF uploaded
    ↓
Extract text
    ↓
Split into chunks (500 tokens, 50 token overlap)
    ↓
Generate embedding per chunk (OpenAI text-embedding-3-small)
    ↓
Store chunks + vectors in pgvector / Qdrant
    ↓
User asks question
    ↓
Embed the question
    ↓
Find top-K similar chunks
    ↓
Inject chunks into LLM prompt
    ↓
Stream answer back
```

### Vector DB Options
| Option | Best For |
|--------|---------|
| `pgvector` | Already using PostgreSQL, simpler stack |
| `Qdrant` | Dedicated vector DB, better performance at scale |
| `Weaviate` | Built-in hybrid search |

### Key Libraries
```
openai                    (embeddings + chat)
pgvector                  (if using Postgres)
qdrant-client             (if using Qdrant)
langchain / llama-index   (optional, for chunking utils)
```

---

## Phase 15 — Streaming Responses

**Goal:** Implement ChatGPT-style token-by-token streaming.

### Topics to Study
- Server-Sent Events (SSE) protocol
- FastAPI `StreamingResponse`
- OpenAI streaming API
- WebSockets vs SSE (when to use which)
- Handling client disconnects during streaming

### Route to Build
```
POST /chat/stream    → Stream AI response token by token
```

### Key Concepts
```python
# SSE format:
data: {"token": "Hello"}
data: {"token": " world"}
data: [DONE]
```

- SSE is simpler than WebSockets for one-way streaming (server → client)
- Use WebSockets when you need bidirectional real-time communication
- Always handle `asyncio.CancelledError` when client disconnects

---

## Phase 16 — Event Driven Architecture

**Goal:** Decouple components using domain events.

### Topics to Study
- Domain events pattern — what happened in the system
- Event publishers and subscribers
- Pub/Sub with Redis or a message broker
- Eventual consistency
- Event sourcing concepts

### Events to Implement
```python
UserRegistered        → Send welcome email
WorkspaceCreated      → Initialize default settings
DocumentUploaded      → Trigger processing pipeline
MemberInvited         → Send invitation email
```

### Implementation Options
```
Simple:  in-process event bus (just Python)
Medium:  Redis Pub/Sub
Heavy:   Kafka or RabbitMQ
```

### Key Concepts
- Events are past tense — they describe what happened
- Handlers should be idempotent (safe to run twice)
- Events enable loose coupling — publisher doesn't know about subscribers

---

## Phase 17 — Rate Limiting

**Goal:** Protect your API from abuse and DDoS.

### Topics to Study
- Rate limiting algorithms (fixed window, sliding window, token bucket)
- Per-user vs per-IP vs per-endpoint limits
- 429 Too Many Requests responses with `Retry-After` header
- Distributed rate limiting with Redis

### Limits to Implement
```
Anonymous:     10 req/min
Free tier:     60 req/min
Pro tier:      300 req/min
AI endpoints:  10 req/min (expensive)
```

### Key Libraries
```
slowapi     (rate limiting for FastAPI/Starlette)
redis       (for distributed counting)
```

---

## Phase 18 — Observability

**Goal:** Know what your application is doing in production.

### Topics to Study
- The three pillars: Logs, Metrics, Traces
- Structured logging (JSON logs, not plain text)
- Distributed tracing (trace a request across services)
- Prometheus metrics (counters, gauges, histograms)
- Grafana dashboards

### What to Instrument
```
Logs:    Every request, error, and business event (structured JSON)
Metrics: Request count, latency p50/p95/p99, error rate, active users
Traces:  Full request trace from API → service → DB → cache
```

### Key Libraries
```
structlog              (structured logging)
prometheus-client      (metrics)
opentelemetry-sdk      (tracing)
```

---

## Phase 19 — Testing

**Goal:** Build a test suite with 80%+ coverage you can trust.

### Topics to Study
- Unit tests vs integration tests vs end-to-end tests
- Testing FastAPI with `httpx` and `TestClient`
- Test database setup (SQLite in-memory or test Postgres)
- Mocking external services (OpenAI, S3, email)
- Fixtures and factory patterns for test data
- Coverage reporting

### Test Types to Write
```
Unit tests:         services, repositories, utilities
Integration tests:  route → service → DB
API tests:          full HTTP request/response cycle
```

### Key Libraries
```
pytest
pytest-asyncio
httpx
pytest-cov
factory-boy     (test data factories)
respx           (mock HTTP calls)
```

### Coverage Goals
```
Overall:          80%+
Auth module:      95%+
Billing module:   90%+
```

---

## Phase 20 — Docker

**Goal:** Package your app so it runs identically everywhere.

### Topics to Study
- Docker fundamentals (images, containers, layers)
- Writing efficient `Dockerfile`s (layer caching, multi-stage builds)
- `docker-compose` for local development
- Environment variable injection at runtime
- Health checks in containers

### Files to Create
```
Dockerfile
docker-compose.yml
docker-compose.prod.yml
.dockerignore
```

### Services in docker-compose
```yaml
services:
  api:       FastAPI app
  postgres:  Database
  redis:     Cache + broker
  celery:    Background worker
  flower:    Celery monitoring
```

---

## Phase 21 — CI/CD

**Goal:** Automate testing and deployment on every push.

### Topics to Study
- GitHub Actions — workflows, jobs, steps
- CI (Continuous Integration) vs CD (Continuous Deployment)
- Running tests in CI
- Linting and code formatting (ruff, black)
- Security scanning (bandit, safety)
- Docker image builds and pushes

### Pipeline to Build
```
Push to GitHub
    ↓
Lint (ruff)
    ↓
Type check (mypy)
    ↓
Run tests (pytest)
    ↓
Security scan (bandit)
    ↓
Build Docker image
    ↓
Push to registry
    ↓
Deploy (on main branch only)
```

---

## Phase 22 — Production Deployment

**Goal:** Deploy your application to the cloud securely.

### Topics to Study
- Nginx as a reverse proxy
- SSL/TLS certificates (Let's Encrypt)
- Environment secrets management (AWS Secrets Manager, Vault)
- Zero-downtime deployments
- Database connection pooling with PgBouncer

### Deployment Options
| Platform | Best For |
|---------|---------|
| DigitalOcean App Platform | Simple, cost-effective |
| AWS ECS | Scalable, production |
| Google Cloud Run | Serverless containers |
| Railway / Render | Quick deploys |

### Production Checklist
```
☐ HTTPS enabled
☐ Secrets in environment (not code)
☐ Database backups configured
☐ Error alerting set up
☐ Logging to centralized service
☐ Rate limiting active
☐ CORS properly restricted
```

---

## Phase 23 — Billing System

**Goal:** Monetize your application with subscription plans.

### Topics to Study
- Stripe Products, Prices, and Subscriptions
- Stripe webhooks — event-driven billing
- Webhook signature verification
- Idempotency in payment processing
- Free tier vs paid tier feature gating

### Routes to Build
```
POST /billing/subscribe        → Start a subscription
POST /billing/cancel           → Cancel subscription
GET  /billing/portal           → Stripe customer portal link
POST /billing/webhook          → Receive Stripe events
```

### Key Stripe Webhook Events
```
customer.subscription.created    → Upgrade user to paid
customer.subscription.deleted    → Downgrade to free
invoice.payment_failed           → Notify user, pause access
```

### Key Libraries
```
stripe
```

---

## Phase 24 — Admin Panel

**Goal:** Build internal tooling for managing your platform.

### Topics to Study
- Admin-only authorization patterns
- Audit logging (who did what, when)
- Pagination for large datasets
- Admin search and filtering
- Impersonation (act as a user for debugging)

### Routes to Build
```
GET    /admin/users                  → List all users (paginated)
PATCH  /admin/users/{id}             → Update user (ban, role change)
GET    /admin/workspaces             → List all workspaces
GET    /admin/audit-logs             → View audit trail
GET    /admin/metrics                → Platform statistics
```

---

## Phase 25 — Enterprise Features

**Goal:** Make your platform enterprise-ready.

### Topics to Study
- API key authentication (for programmatic access)
- Multi-tenancy patterns (shared vs isolated databases)
- SSO with SAML / OAuth2 / OIDC
- Feature flags (gradual rollouts, A/B testing)
- Usage-based billing
- GDPR compliance basics

### Features to Build

| Feature | Description |
|---------|-------------|
| API Keys | Long-lived tokens for programmatic access |
| Usage Tracking | Per-workspace API call + token counting |
| Audit Logs | Immutable record of every action |
| Feature Flags | Toggle features per workspace/plan |
| SSO | Login with Google/GitHub/SAML |
| Multi-tenancy | Data isolation between organizations |

---

## Skills Mastered by the End

### Backend
`FastAPI` · `SQLAlchemy 2.0` · `PostgreSQL` · `Alembic` · `Redis` · `Celery`

### Architecture
`Clean Architecture` · `Repository Pattern` · `Dependency Injection` · `Middleware` · `Event Driven Design`

### AI
`LLM APIs` · `RAG` · `Embeddings` · `Vector Databases` · `Streaming Chat`

### DevOps
`Docker` · `CI/CD` · `Monitoring` · `Production Deployment`

### Production Engineering
`Authentication` · `Authorization` · `Rate Limiting` · `Logging` · `Observability` · `Security`

---

*This roadmap mirrors the progression of a real SaaS + AI platform. Each concept builds on the previous one — complete them in order for the best learning experience.*