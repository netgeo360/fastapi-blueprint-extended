from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


# ── Entrypoint.sh ────────────────────────────────────────────────────────────────────
class EntrypointShellSpec(BaseModel):
    git_repo_url: str | None = Field(
        default=None,
        description="The remote Git repository URL (supports HTTPS token-based "
        "or SSH paths).",
    )
    app_port: int = Field(
        default=8000,
        ge=1,
        le=65535,
        description="The port Gunicorn/Uvicorn will listen on.",
    )
    gunicorn_workers: int = Field(
        default=5, ge=1, description="Number of worker processes for handling requests."
    )
    app_module: str = Field(
        default="app:app",
        description="The entry point of your FastAPI application (module:instance).",
    )
    worker_class: str = Field(
        default="uvicorn.workers.UvicornH11Worker",
        description="The Uvicorn ASGI worker class for Gunicorn.",
    )
    gunicorn_timeout: int = Field(
        default=1200,
        ge=0,
        description="Workers silent for more than this many seconds are killed.",
    )
    log_level: Literal["debug", "info", "warning", "error", "critical"] = Field(
        default="info", description="The granularity of Gunicorn log outputs."
    )
