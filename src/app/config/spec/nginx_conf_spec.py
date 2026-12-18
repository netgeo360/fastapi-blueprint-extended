from __future__ import annotations

from pydantic import BaseModel, Field


class NginxConfSpec(BaseModel):
    upstream_host: str
    cn_value: str = "task.manager.localhost"
    conf_external_port: int = Field(443, ge=1, le=65535)
    conf_internal_port: int = Field(443, ge=1, le=65535)
    upstream_internal_port: int = Field(8000, ge=1, le=65535)
    proxy_connect_timeout: int = 1200
    proxy_send_timeout: int = 1200
    proxy_read_timeout: int = 1200
    send_timeout: int = 10
    client_max_body_size: str = "250M"
    ssl_certificate: str = "/etc/nginx/server.crt"
    ssl_certificate_key: str = "/etc/nginx/server.key"
