from __future__ import annotations

from typing import Any

from pydantic import (
    BaseModel,
    Field,
)

# ── Schema field ──────────────────────────────────────────────────────────────


class SchemaFieldSpec(BaseModel):
    name: str = Field(min_length=1)
    type: str = Field(min_length=1)
    required: bool = True
    default: Any = None
    min_length: int | None = None
    max_length: int | None = None
    ge: int | float | None = None
    le: int | float | None = None
    gt: int | float | None = None
    lt: int | float | None = None

    @property
    def constraints(self) -> dict[str, Any]:
        """Returns only the active validation constraints."""
        relevant = ["min_length", "max_length", "ge", "le", "gt", "lt"]
        return {
            k: v
            for k, v in self.model_dump().items()
            if k in relevant and v is not None
        }
