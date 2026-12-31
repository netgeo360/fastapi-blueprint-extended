# ── Router ────────────────────────────────────────────────────────────────────
from __future__ import annotations

from pydantic import BaseModel, Field

from app.config.spec.endpoint_spec import EndpointSpec


class RouterSpec(BaseModel):
    name: str = Field(min_length=1)
    prefix: str = Field(min_length=1)
    tag: str
    endpoints: list[EndpointSpec] = Field(min_length=1)
