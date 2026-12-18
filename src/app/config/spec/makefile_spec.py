from __future__ import annotations

from functools import cached_property
from ipaddress import IPv4Address, IPv4Network
from typing import Any

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    PrivateAttr,
    model_validator,
)


class MakefileSpec(BaseModel):
    """Configuration for generating the project Makefile\
    with dynamic network infrastructure."""

    docker_network_name: str = Field(default="company_secure_sandbox")
    docker_subnet: str = Field(default="172.27.0.0/26")
    docker_gateway_ip: IPv4Address = Field(default=IPv4Address("172.27.0.1"))
    generate_ips_count: int = Field(
        default=2,
        ge=1,
        description="Number of container IPs to generate, excluding the gateway.",
    )

    _network: IPv4Network = PrivateAttr()

    @model_validator(mode="after")
    def validate_and_parse_network(self) -> MakefileSpec:
        try:
            network = IPv4Network(self.docker_subnet, strict=True)
        except ValueError as e:
            raise ValueError(
                f"Invalid CIDR configuration for docker_subnet: {e}"
            ) from e

        if self.docker_gateway_ip not in network:
            raise ValueError(
                f"Gateway {self.docker_gateway_ip} is outside subnet {network}."
            )

        object.__setattr__(self, "_network", network)

        available_hosts = sum(
            1 for ip in network.hosts() if ip != self.docker_gateway_ip
        )

        if available_hosts < self.generate_ips_count:
            raise ValueError(
                f"Subnet {network} provides only {available_hosts} container IPs "
                f"after excluding gateway {self.docker_gateway_ip}, "
                f"but {self.generate_ips_count} were requested."
            )

        return self

    @cached_property
    def generated_ips(self) -> list[IPv4Address]:
        """Generate container IPs,\
        excluding the configured gateway."""
        return [ip for ip in self._network.hosts() if ip != self.docker_gateway_ip][
            : self.generate_ips_count
        ]

    @property
    def app_name_web_ip(self) -> IPv4Address:
        return self.generated_ips[0]

    @property
    def app_name_nginx_ip(self) -> IPv4Address:
        return self.generated_ips[1]

    def model_dump(self, **kwargs: Any) -> dict[str, Any]:
        data = super().model_dump(**kwargs)
        data["generated_ips"] = [str(ip) for ip in self.generated_ips]
        data["app_name_web_ip"] = str(self.app_name_web_ip)
        data["app_name_nginx_ip"] = str(self.app_name_nginx_ip)
        return data

    model_config = ConfigDict(
        frozen=True,
        arbitrary_types_allowed=True,
        protected_namespaces=(),
    )
