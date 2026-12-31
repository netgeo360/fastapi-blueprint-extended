from __future__ import annotations

from pydantic import BaseModel, Field, model_validator

from app.config.spec.base import HttpMethod, PathParam, QueryParam

# ── Endpoint ──────────────────────────────────────────────────────────────────


class EndpointSpec(BaseModel):
    name: str = Field(min_length=1)
    method: HttpMethod
    path: str = Field(min_length=1)
    summary: str = ""
    request_schema: str | None = None
    response_schema: str | None = None
    status_code: int = 200
    auth: bool = True
    path_params: list[PathParam] = []
    query_params: list[QueryParam] = []

    @model_validator(mode="after")
    def post_requires_request_schema(self) -> EndpointSpec:
        """POST and PUT endpoints should have a request_schema."""
        if self.method in (HttpMethod.POST, HttpMethod.PUT):
            if not self.request_schema:
                raise ValueError(
                    f"Endpoint '{self.name}': "
                    f"{self.method} endpoints should define a request_schema."
                )
        return self
