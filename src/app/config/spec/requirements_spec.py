from __future__ import annotations

from pydantic import BaseModel

from app.config.spec.base import DatabaseBackend

# ── requirements.txt ──────────────────────────────────────────────────────────────────


class RequirementsSpec(BaseModel):
    """
    Dedicated model for generating requirements.txt content.
    """

    database: DatabaseBackend = DatabaseBackend.NONE
    # Version Pins
    fastapi: str = "0.111.0"
    uvicorn: str = "0.30.0"
    pydantic: str = "2.7.1"
    httpx: str = "0.27.0"
    gunicorn: str = "23.0.0"

    # DB & Tools
    sqlalchemy: str = "2.0.30"
    asyncpg: str = "0.29.0"
    alembic: str = "1.13.1"
    aiosqlite: str = "0.20.0"

    # Testing
    pytest: str = "8.2.0"
    pytest_asyncio: str = "0.23.6"
    pytest_cov: str = "5.0.0"

    def get_context(self) -> dict:
        """
        Wraps the fields into a 'versions' key to match the Jinja2 template.
        """
        return {"database": self.database.value, "versions": self.model_dump()}
