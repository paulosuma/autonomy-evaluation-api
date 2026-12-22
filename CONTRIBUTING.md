# Contributing

## Workflow

`main` is **protected**: no direct pushes. Every change lands through a pull request.

1. **Branch** off `main` using `m<N>-<short-slug>` (e.g. `m2-fastapi-skeleton`).
2. **Implement** the milestone deliverable.
3. **Push** the branch and **open a PR** into `main`.
4. **CI must pass** (lint, format, type-check, tests).
5. **Review** the PR (self-review is fine while learning; a second reviewer is better).
6. **Squash-merge** into `main` once green.

## Local setup

```bash
uv sync --extra dev          # create .venv and install deps
uv run uvicorn app.main:app --reload
```

## Before pushing

```bash
uv run ruff check .
uv run ruff format .
uv run mypy app
uv run pytest
```

## Commit messages

Conventional Commits: `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`.

## Definition of done

- CI green.
- Behavior covered by tests.
- Docs updated where relevant.
- `main` remains in a working, tested state after merge.
