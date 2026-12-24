from collections.abc import Mapping
from urllib.parse import quote

import httpx
from packaging.specifiers import InvalidSpecifier, SpecifierSet
from packaging.version import InvalidVersion, Version


class PyPIRequirementsChecker:
    def version_specifier(self, requirement: str) -> SpecifierSet:
        try:
            return SpecifierSet(requirement)
        except InvalidSpecifier:
            try:
                version = Version(requirement)
            except InvalidVersion as exc:
                raise ValueError(
                    f"Invalid version or specifier: {requirement!r}"
                ) from exc

            return SpecifierSet(f"=={version}")

    def check(self, versions: Mapping[str, str]) -> None:
        with httpx.Client(timeout=10.0) as client:
            for package, requirement in versions.items():
                specifier = self.version_specifier(requirement)

                response = client.get(
                    f"https://pypi.org/pypi/{quote(package, safe='')}/json"
                )

                if response.status_code == 404:
                    raise ValueError(f"Package {package!r} was not found on PyPI")

                response.raise_for_status()
                releases = response.json().get("releases", {})

                if not any(
                    specifier.contains(version, prereleases=True)
                    for version in releases
                ):
                    raise ValueError(
                        f"No PyPI release of {package!r} matches {requirement!r}"
                    )
