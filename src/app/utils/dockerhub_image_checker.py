from urllib.parse import quote

import httpx


class DockerHubImageChecker:
    def check(self, image: str) -> None:
        name, separator, tag = image.partition(":")
        tag = tag if separator else "latest"

        parts = name.split("/")
        if len(parts) == 1:
            repository = f"library/{parts[0]}"
        elif len(parts) == 2:
            repository = name
        else:
            raise ValueError(f"Expected a Docker Hub image name, got {image!r}")

        if "@" in image:
            raise ValueError("Digest references are not supported; use a tag.")

        with httpx.Client(timeout=10.0) as client:
            token_response = client.get(
                "https://auth.docker.io/token",
                params={
                    "service": "registry.docker.io",
                    "scope": f"repository:{repository}:pull",
                },
            )
            token_response.raise_for_status()
            token = token_response.json()["token"]

            response = client.head(
                f"https://registry-1.docker.io/v2/{quote(repository, safe='/')}"
                f"/manifests/{quote(tag, safe='')}",
                headers={
                    "Authorization": f"Bearer {token}",
                    "Accept": (
                        "application/vnd.oci.image.index.v1+json,"
                        "application/vnd.oci.image.manifest.v1+json,"
                        "application/vnd.docker.distribution.manifest.list.v2+json,"
                        "application/vnd.docker.distribution.manifest.v2+json"
                    ),
                },
            )

            if response.status_code == 404:
                raise ValueError(f"Docker Hub image tag {image!r} was not found")

            response.raise_for_status()
