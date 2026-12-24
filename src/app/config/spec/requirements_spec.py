from __future__ import annotations

from typing import Any

from pydantic import BaseModel, Field, model_validator

from app.utils.pypi_checker import PyPIRequirementsChecker


class RequirementsSpec(BaseModel):
    """
    Dedicated model for generating requirements.txt content.
    """

    versions: dict[str, str] = Field(default_factory=dict)

    @model_validator(mode="before")
    @classmethod
    def wrap_flat_mapping(cls, data: Any) -> Any:
        """Treats every key in the YAML block as a package."""
        if isinstance(data, dict) and "versions" not in data:
            return {"versions": data}
        return data

    def validate_on_pypi(self) -> None:
        """Validates packages from requirements section of given YAML against PyPI"""
        PyPIRequirementsChecker().check(self.versions)

    def get_context(self) -> dict:
        return {"versions": self.versions}
