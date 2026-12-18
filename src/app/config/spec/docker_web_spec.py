from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field, computed_field

from app.config.spec.base import PythonVersion, TimeZoneStr

# ── Docker ────────────────────────────────────────────────────────────────────


class DockerWebSpec(BaseModel):
    base_image: str = "python:3.15.2-slim"
    python_version: PythonVersion = PythonVersion.PY_315
    web_external_port: int = 8001
    web_internal_port: int = 8000
    workers: int = Field(default=4, ge=1, le=32)
    include_compose: bool = True
    services: list[Literal["postgresql", "redis"]] = []
    timezone: TimeZoneStr = "Asia/Athens"

    @computed_field
    @property
    def python_version_annotated(self) -> int | None:
        """
        Extracts and converts the created_at datetime into a YYYYMMDDHMS integer format.
        """
        if not self.created_at:
            return None
        return int(self.created_at.strftime("%Y%m%d%H%M%S"))
