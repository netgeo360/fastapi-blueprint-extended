from __future__ import annotations

from pydantic import BaseModel, Field

from app.config.spec.base import TimeZoneStr
from app.utils.dockerhub_image_checker import DockerHubImageChecker


class DockerNginxSpec(BaseModel):
    base_image: str
    nginx_external_port: int = Field(8000, ge=1, le=65535)
    nginx_internal_port: int = Field(8000, ge=1, le=65535)
    include_compose: bool = True
    o_value: str = "Company Name"
    cn_value: str
    ou_value: str = "Company Team"
    timezone: TimeZoneStr

    def validate_base_image_on_dockerhub(self) -> None:
        """Validates packages from requirements section of given YAML against
        Dockerhub.com Container Registry"""
        DockerHubImageChecker().check(self.base_image)
