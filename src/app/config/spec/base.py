"""
fastapi_blueprint/config/spec/base.py

File which contains reusable functions and Pydantic models used by various Spec files.
"""

from __future__ import annotations

from enum import Enum
from typing import Annotated, Literal
from zoneinfo import available_timezones

from pydantic import (
    AfterValidator,
    BaseModel,
    Field,
)

VALID_TIMEZONES = available_timezones()
LOWERCASE_TZ_MAP = {tz.lower(): tz for tz in VALID_TIMEZONES}


def validate_timezone(tz: str) -> str:
    """Strictly validates IANA timezones and enforces 'Region/City' format."""
    cleaned_tz = tz.strip()

    parts = cleaned_tz.split("/")
    if len(parts) != 2:
        raise ValueError(
            f"'{tz}' does not match the required 'Region/City' format. "
            "Single abbreviations (like 'UTC') are not allowed. "
            "Please use the full format (e.g., 'Europe/Athens' or 'Etc/UTC')."
        )

    lowercase_tz = cleaned_tz.lower()

    if lowercase_tz in LOWERCASE_TZ_MAP:
        return LOWERCASE_TZ_MAP[lowercase_tz]

    city_target = parts[1].replace("_", " ").lower()
    suggestions = []
    for real_tz in VALID_TIMEZONES:
        real_parts = real_tz.split("/")
        if len(real_parts) == 2:
            real_city = real_parts[1].replace("_", " ").lower()
            if city_target == real_city:
                suggestions.append(real_tz)

    if not suggestions:
        suggestions = [
            real_tz
            for real_tz in VALID_TIMEZONES
            if len(real_tz.split("/")) == 2 and city_target in real_tz.lower()
        ]

    hint = (
        f" Did you mean one of these? {', '.join(suggestions[:3])}"
        if suggestions
        else ""
    )

    raise ValueError(
        f"'{tz}' is not a valid IANA timezone.{hint} "
        "Please refer to the TZ database names listed under "
        "https://en.wikipedia.org/wiki/List_of_tz_database_time_zones"
    )


TimeZoneStr = Annotated[
    str,
    AfterValidator(validate_timezone),
    Field(
        description="Valid IANA TZ database zone name, e.g., 'Europe/Athens' or 'UTC'"
    ),
]

# ── Enums ────────────────────────────────────────────────────────────────────


class HttpMethod(str, Enum):
    GET = "GET"
    POST = "POST"
    PUT = "PUT"
    PATCH = "PATCH"
    DELETE = "DELETE"


class DatabaseBackend(str, Enum):
    POSTGRESQL = "postgresql"
    SQLITE = "sqlite"
    NONE = "none"


class PythonVersion(str, Enum):
    PY_315 = "3.15"
    PY_312 = "3.12"
    PY_311 = "3.11"
    PY_310 = "3.10"


# ── Path / Query params ───────────────────────────────────────────────────────


class PathParam(BaseModel):
    name: str
    type: Literal["int", "str", "float", "uuid"] = "int"
    gt: int | None = None
    ge: int | None = None


class QueryParam(BaseModel):
    name: str
    type: Literal["int", "str", "float", "bool"] = "str"
    default: int | str | float | bool | None = None
    required: bool = False
