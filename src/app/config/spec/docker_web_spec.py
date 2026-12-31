from __future__ import annotations

import re
from typing import Literal

from pydantic import BaseModel, Field, model_validator

from app.config.spec.base import TimeZoneStr
from app.config.spec.python_version_spec import PythonVersionSpec
from app.utils.dockerhub_image_checker import DockerHubImageChecker

# ── Docker ────────────────────────────────────────────────────────────────────


class DockerWebSpec(BaseModel):
    base_image: str
    python_version: PythonVersionSpec
    web_external_port: int
    web_internal_port: int
    workers: int = Field(default=4, ge=1, le=32)
    include_compose: bool = True
    services: list[Literal["postgresql", "redis"]] = []
    timezone: TimeZoneStr = "Asia/Athens"

    @model_validator(mode="after")
    def image_tag_matches_python_version(self) -> DockerWebSpec:
        version = self.python_version.version
        pattern = rf"(?<![\d.]){re.escape(version)}(?:\.\d+)?(?![\d.])"

        if not re.search(pattern, self.base_image):
            raise ValueError(
                f"base_image {self.base_image!r} does not appear to use "
                f"Python {version}"
            )
        return self

    def validate_base_image_on_dockerhub(self) -> None:
        """Validates packages from requirements section of given YAML against
        Dockerhub.com Container Registry"""
        DockerHubImageChecker().check(self.base_image)
