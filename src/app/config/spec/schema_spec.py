from __future__ import annotations

from pydantic import BaseModel, Field

from app.config.spec.schema_field_spec import SchemaFieldSpec


class SchemaSpec(BaseModel):
    """Represents a single schema definition (e.g., TaskCreate)."""

    name: str = Field(min_length=1)
    fields: list[SchemaFieldSpec] = Field(min_length=1)
    from_attributes: bool = False
