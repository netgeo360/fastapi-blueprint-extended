import re

from pydantic import BaseModel, field_validator

from app.utils.python_version_checker import PythonVersionChecker


class PythonVersionSpec(BaseModel):
    version: str

    @field_validator("version")
    @classmethod
    def check_version_format(cls, value: str) -> str:
        if not re.fullmatch(r"\d+\.\d+", value):
            raise ValueError("Use major.minor format, such as '3.12'")
        return value

    def validate_official_release(self) -> None:
        PythonVersionChecker().check(self.version)
