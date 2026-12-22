# Milestones — Autonomy Evaluation API

A one-week intensive study plan turned into **PR-sized milestones**. Each milestone is completed by:
implement → open a PR → CI green → review → **merge into protected `main`**.

> Source plan: `API Design Study Plan.pdf` (7-day API engineering intensive).
> Final project: a production-style REST API for an autonomous vehicle data evaluation platform.

## Working agreement

- `main` is a **protected branch**. No direct pushes. All work lands via PR.
- Branch naming: `m<N>-<short-slug>` (e.g. `m2-fastapi-skeleton`).
- Every PR must have: green CI, a filled-in PR template, and at least the author's self-review.
- Commit style: Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `test:`).
- Each milestone leaves `main` in a working, tested state (never merge a broken build).

## Milestone overview

| # | Milestone | Plan day | Deliverable |
|---|-----------|----------|-------------|
| M0 | Repo bootstrap & governance | setup | Scaffold, `pyproject.toml`, CI, PR template, branch protection, README |
| M1 | API design & specification | Day 1–2 | `docs/api-spec.md` + `openapi.yaml`: resources, 10+ endpoints, schemas, status codes |
| M2 | FastAPI skeleton | Day 3 | Routing, Pydantic schemas, DI, service + repository layers, error handling, in-memory repo |
| M3 | Persistence | Day 4 | SQLAlchemy models, Alembic migrations, Postgres via docker-compose, DB-backed repo |
| M4 | Security & reliability | Day 5 | JWT auth, RBAC, ownership checks, CORS, rate limiting, idempotency keys |
| M5 | Testing, docs & performance | Day 6 | pytest unit + integration, Testcontainers, OpenAPI docs, load test, structured logging |
| M6 | Production & deployment | Day 7 | Dockerfile, health/readiness, CI/CD, async job workflow (202 + worker + polling), caching |

---

## M0 — Repo bootstrap & governance

**Goal:** a clean, reproducible project skeleton with CI and contribution rules in place before any feature code.

**Deliverables**
- `pyproject.toml` (uv-managed), pinned Python version, ruff + pytest config.
- Project layout: `app/` (api, core, models, schemas, services, repositories, db), `tests/` (unit, integration), `migrations/`.
- GitHub Actions CI: lint + type-check + test on every PR.
- PR template + `CONTRIBUTING.md` describing the branch/PR/merge workflow.
- Branch protection on `main`.

**Exit criteria:** opening a trivial PR runs CI and cannot be merged until checks pass.

---

## M1 — API design & specification

**Goal:** design the API on paper first — resources, endpoints, schemas, and error model — before writing code.

**Deliverables**
- `docs/api-spec.md`: resource model (Users, Datasets, Evaluation Jobs, Metrics, Planners), 10+ endpoints, HTTP methods, path/query params, status codes, pagination/filtering/sorting, versioning, idempotency.
- `openapi.yaml`: the machine-readable contract.
- Decisions log: why REST, how nested resources are modeled, how job cancellation & duplicate prevention work.

**Exit criteria:** design reviewed against the Day 2 checklist; every endpoint has method, path, params, request/response schema, and status codes.

---

## M2 — FastAPI skeleton

**Goal:** a running API with clean separation of routing, business logic, and persistence.

**Deliverables**
- FastAPI app with `/api/v1` router, dependency injection.
- Pydantic request/response schemas + validation.
- Service layer (business logic) and repository layer (persistence interface).
- In-memory repository implementation (so it runs before the DB exists).
- Consistent exception handling + error response model.
- Endpoints: create job, get job, list jobs, update job status.

**Exit criteria:** API serves the core job lifecycle from an in-memory store; layers are independently testable.

---

## M3 — Persistence

**Goal:** replace the in-memory store with PostgreSQL via SQLAlchemy, managed by Alembic.

**Deliverables**
- SQLAlchemy models for Users, Datasets, Evaluation Jobs with keys, relationships, constraints.
- Async DB session management + connection pooling.
- Alembic migrations (initial schema).
- `docker-compose.yml` for local Postgres.
- Swap the in-memory repository for a DB-backed repository behind the same interface.

**Exit criteria:** data persists across restarts; migrations apply cleanly from scratch; no N+1 queries on list endpoints.

---

## M4 — Security & reliability

**Goal:** authenticate, authorize, and harden the API.

**Deliverables**
- JWT authentication; password hashing.
- Protected endpoints + RBAC (roles) + per-user ownership checks (can't touch another user's jobs).
- CORS configuration.
- Rate limiting.
- Idempotency keys for job creation (prevent duplicates).
- Consistent error responses; input validation against injection.

**Exit criteria:** unauthenticated/unauthorized requests fail correctly; duplicate submissions are idempotent.

---

## M5 — Testing, documentation & performance

**Goal:** prove correctness and document the API.

**Deliverables**
- pytest unit tests (services, schemas) and integration tests (endpoints, DB) using `TestClient`.
- Testcontainers for real Postgres in integration tests.
- Mocking strategy for external services.
- Generated OpenAPI/Swagger docs verified.
- Load test (Locust or k6) with recorded baseline numbers.
- Structured logging.

**Exit criteria:** meaningful coverage on core paths; CI runs the full suite; docs render and match the spec.

---

## M6 — Production & deployment

**Goal:** ship it like a production service.

**Deliverables**
- `Dockerfile` (multi-stage) + `docker-compose.yml` (app + Postgres + Redis).
- Health and readiness endpoints.
- GitHub Actions CD workflow.
- Async job workflow: `POST` returns `202 Accepted`, background worker executes, client polls status.
- Redis caching for hot reads.
- Deployment (e.g. AWS) + graceful shutdown.

**Exit criteria:** the API is deployed, tested, documented, and behaves like a production service.

---

## Competency checklist (from the plan)

Track these 15 competencies; each milestone should close several.

- [ ] Explain HTTP communication
- [ ] Distinguish REST, GraphQL, gRPC, SOAP
- [ ] Design resource-oriented REST endpoints
- [ ] Understand HTTP methods and status codes
- [ ] Design request/response schemas
- [ ] Understand validation and error handling
- [ ] Implement APIs with FastAPI
- [ ] Integrate PostgreSQL with SQLAlchemy
- [ ] Understand authentication and authorization
- [ ] Implement pagination, filtering, sorting
- [ ] Understand idempotency and versioning
- [ ] Write unit and integration tests
- [ ] Generate and interpret OpenAPI docs
- [ ] Dockerize and deploy an API
- [ ] Explain scalability, caching, async processing
