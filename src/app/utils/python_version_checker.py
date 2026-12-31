import re

import httpx


class PythonVersionChecker:
    RELEASE_RE = re.compile(r"Python (\d+)\.(\d+)\.(\d+)")

    def check(self, version: str) -> None:
        response = httpx.get(
            "https://www.python.org/downloads/source/",
            timeout=10.0,
        )
        response.raise_for_status()

        requested = tuple(map(int, version.split(".")))
        official_versions = {
            (int(major), int(minor))
            for major, minor, _patch in self.RELEASE_RE.findall(response.text)
        }

        if requested not in official_versions:
            raise ValueError(
                f"Python {version} was not found in Python.org's source releases."
            )
