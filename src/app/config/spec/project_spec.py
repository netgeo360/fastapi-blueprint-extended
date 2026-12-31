from __future__ import annotations

from pydantic import BaseModel, EmailStr, Field, HttpUrl, model_validator

from app.config.spec.base import DatabaseBackend
from app.config.spec.docker_nginx_spec import DockerNginxSpec
from app.config.spec.docker_web_spec import DockerWebSpec
from app.config.spec.entrypoint_shell_spec import EntrypointShellSpec
from app.config.spec.makefile_spec import MakefileSpec
from app.config.spec.nginx_conf_spec import NginxConfSpec
from app.config.spec.python_version_spec import PythonVersionSpec
from app.config.spec.req_cnf_spec import ReqCnfSpec
from app.config.spec.requirements_spec import RequirementsSpec
from app.config.spec.router_spec import RouterSpec
from app.config.spec.schema_spec import SchemaSpec

# ── Project (root) ────────────────────────────────────────────────────────────


class ProjectSpec(BaseModel):
    """Root model — represents the entire input YAML spec."""

    name: str = Field(min_length=1, max_length=100)
    description: str = ""
    version: str = "0.0.0"
    url: HttpUrl
    email: EmailStr
    python_version: PythonVersionSpec
    database: DatabaseBackend = DatabaseBackend.POSTGRESQL
    generate_requirements: bool = True
    generate_tests: bool = True
    generate_docker: bool = True
    generate_alembic: bool = True
    generate_makefile: bool = True
    generate_entrypoint: bool = True

    routers: list[RouterSpec] = Field(min_length=1)
    schemas: list[SchemaSpec] = Field(min_length=1)
    docker_web: DockerWebSpec
    docker_nginx: DockerNginxSpec
    req_cnf: ReqCnfSpec
    nginx_conf: NginxConfSpec
    entrypoint_shell: EntrypointShellSpec = Field(alias="entrypoint")
    makefile: MakefileSpec
    requirements: RequirementsSpec

    @model_validator(mode="after")
    def all_response_schemas_exist(self) -> ProjectSpec:
        """
        Every response_schema / request_schema referenced in an endpoint
        must be defined in the schemas section.
        """
        defined = {s.name for s in self.schemas}
        for router in self.routers:
            for ep in router.endpoints:
                for schema_ref in filter(None, [ep.request_schema, ep.response_schema]):
                    base = schema_ref.replace("List[", "").replace("]", "")
                    if base not in defined:
                        raise ValueError(
                            f"Router '{router.name}' → endpoint '{ep.name}': "
                            f"schema '{base}' is not defined in schemas section."
                        )
        return self
