from __future__ import annotations

from ipaddress import IPv4Address, IPv6Address

from pydantic import BaseModel, Field


class ReqCnfSpec(BaseModel):
    sans_ips: list[IPv4Address | IPv6Address] = Field(default_factory=list)

    sans_dns: list[str] = Field(default_factory=list)
