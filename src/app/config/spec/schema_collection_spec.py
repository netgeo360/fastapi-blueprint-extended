from __future__ import annotations

from pydantic import BaseModel

from app.config.spec.schema_spec import SchemaSpec


class SchemaCollectionSpec(BaseModel):
    """Wrapper to maintain consistency in the generator."""

    schemas: list[SchemaSpec]
