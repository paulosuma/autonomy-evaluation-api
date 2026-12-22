# Autonomy Evaluation API

A production-style REST API for an autonomous vehicle data evaluation platform, built as a
hands-on study project (FastAPI + PostgreSQL).

Users can upload evaluation datasets, manage evaluation jobs, retrieve planner performance
metrics, compare behavior planners, and monitor job execution status.

## Status

Following a 7-day intensive plan, broken into PR-sized milestones. See
[`docs/plan/milestones.md`](docs/plan/milestones.md).

| Milestone | Focus | State |
|-----------|-------|-------|
| M0 | Repo bootstrap & governance | 🚧 in progress |
| M1 | API design & specification | ⏳ |
| M2 | FastAPI skeleton | ⏳ |
| M3 | Persistence | ⏳ |
| M4 | Security & reliability | ⏳ |
| M5 | Testing, docs & performance | ⏳ |
| M6 | Production & deployment | ⏳ |

## Quickstart

```bash
uv sync --extra dev
uv run uvicorn app.main:app --reload
# docs at http://127.0.0.1:8000/docs
```

## Development

See [`CONTRIBUTING.md`](CONTRIBUTING.md). `main` is protected — all changes go through PRs.

## Project layout

```
app/
├── main.py            # FastAPI entrypoint
├── api/               # routers & dependencies
├── core/              # config, security, logging
├── models/            # SQLAlchemy models
├── schemas/           # Pydantic schemas
├── services/          # business logic
├── repositories/      # persistence access
└── db/                # session/engine
tests/
├── unit/
└── integration/
docs/plan/milestones.md
```
