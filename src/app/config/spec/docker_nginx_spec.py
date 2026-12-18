from __future__ import annotations

from pydantic import BaseModel, Field

from app.config.spec.base import TimeZoneStr


class DockerNginxSpec(BaseModel):
    base_image: str = "nginx:1.31.9"
    nginx_external_port: int = Field(8000, ge=1, le=65535)
    nginx_internal_port: int = Field(8000, ge=1, le=65535)
    include_compose: bool = True
    o_value: str = "Company Name"
    cn_value: str
    ou_value: str = "Company Team"
    timezone: TimeZoneStr
