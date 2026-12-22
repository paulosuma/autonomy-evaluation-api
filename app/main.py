"""FastAPI application entrypoint.

M0 scaffold: exposes a minimal app with a health endpoint so CI has something
to import and test. Real routing lands in M2.
"""

from fastapi import FastAPI

from app import __version__

app = FastAPI(
    title="Autonomy Evaluation API",
    version=__version__,
    description="REST API for an autonomous vehicle data evaluation platform.",
)


@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    """Liveness probe."""
    return {"status": "ok", "version": __version__}
