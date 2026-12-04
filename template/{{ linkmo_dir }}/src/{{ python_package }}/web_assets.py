"""The browser libraries of the project's pages: their pinned releases, and copies the server serves.

The form page and the API references at /docs, /redoc and /scalar load their libraries from
the jsDelivr CDN until the project holds copies in ASSET_DIR. `just fetch-assets` makes the
copies from npm packages, from a registry or from package files, and keeps a file only when
its hash is the pinned one. The server then serves each copy at /assets/<name>.
"""

from __future__ import annotations

import base64
import hashlib
import io
import json
import os
import sys
import tarfile
import urllib.request
from dataclasses import dataclass
from pathlib import Path

from . import settings


@dataclass(frozen=True)
class Asset:
    """One file of an npm package, served as ``name``, and where a page finds it without a copy."""

    name: str
    package: str
    version: str
    path: str
    integrity: str
    cdn: str


# To take a new release, change its version and the integrity of each of its files together.
# The CDN addresses of Swagger UI and ReDoc are FastAPI's defaults, and Scalar's is its latest.
ASSETS = {
    asset.name: asset
    for asset in (
        Asset(
            "jsoneditor.js",
            "@json-editor/json-editor",
            "2.17.4",
            "dist/jsoneditor.js",
            "sha384-tFqXnzz4Fmjc2hvJ1bNbE4zovNWw+xov06nLRHI2xH79OpnpndYadTVOZ9TFWhjF",
            "https://cdn.jsdelivr.net/npm/@json-editor/json-editor@2.17.4/dist/jsoneditor.js",
        ),
        Asset(
            "swagger-ui-bundle.js",
            "swagger-ui-dist",
            "5.36.0",
            "swagger-ui-bundle.js",
            "sha384-fUpRgC19yPykTqzdrUbdAg8NTiu16NEKf9U12J+IJWCg8/1mEI8f2+PEIz60Wyd+",
            "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js",
        ),
        Asset(
            "swagger-ui.css",
            "swagger-ui-dist",
            "5.36.0",
            "swagger-ui.css",
            "sha384-z/AtSaOHGn5MJ5auAHXUypohywlIWLBZo1jeGmhdpVIbCnFhxAH92cwdV41oyINc",
            "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css",
        ),
        Asset(
            "redoc.standalone.js",
            "redoc",
            "2.5.4",
            "bundles/redoc.standalone.js",
            "sha384-w447zOpYfw/1Tv/5AK9NfHTlQIqE3RVR6KY62jCyy9zNDgO64cMwGGP1Fj0zJVf5",
            "https://cdn.jsdelivr.net/npm/redoc@2/bundles/redoc.standalone.js",
        ),
        Asset(
            "scalar.js",
            "@scalar/api-reference",
            "1.86.2",
            "dist/browser/standalone.js",
            "sha384-YuOZ5jIbldSgSuttNfyeouw1g/AT8JOEM2ghjtTg9JAozxF7Ut4FOSqfQXp3LU33",
            "https://cdn.jsdelivr.net/npm/@scalar/api-reference",
        ),
    )
}
ASSET_DIR = settings.PROJECT_DIR / "vendor"
DEFAULT_REGISTRY = "https://registry.npmjs.org/"


def served() -> list[Asset]:
    """The assets the project's pages load: json-editor only for a project with the form page."""
    form_page = settings.WRITABLE and settings.FORM_PAGE
    return [asset for asset in ASSETS.values() if form_page or asset.name != "jsoneditor.js"]


def local_copy(name: str) -> Path | None:
    """The project's copy of an asset, when it has one."""
    copy = ASSET_DIR / name
    return copy if name in ASSETS and copy.is_file() else None


def url(name: str) -> str:
    """Where a page at the top of the API loads an asset: the server's copy, else the CDN."""
    return f"assets/{name}" if local_copy(name) else ASSETS[name].cdn


def integrity(content: bytes) -> str:
    """The subresource integrity value of a file, in the form Asset.integrity has."""
    return "sha384-" + base64.b64encode(hashlib.sha384(content).digest()).decode()


def registry() -> str:
    """The registry npm uses: npm_config_registry, else the registry line of ~/.npmrc."""
    found = os.environ.get("npm_config_registry") or os.environ.get("NPM_CONFIG_REGISTRY") or ""
    npmrc = Path.home() / ".npmrc"
    if not found and npmrc.is_file():
        for line in npmrc.read_text(encoding="utf-8").splitlines():
            key, _, value = line.partition("=")
            if key.strip() == "registry":
                found = value.strip()
    return found or DEFAULT_REGISTRY


def package_url(registry_url: str, package: str, version: str) -> str:
    """The address of a package file in an npm registry."""
    return f"{registry_url.rstrip('/')}/{package}/-/{package.rsplit('/', 1)[-1]}-{version}.tgz"


def _package_id(package: bytes) -> tuple[str, str]:
    with tarfile.open(fileobj=io.BytesIO(package), mode="r:gz") as archive:
        member = archive.extractfile("package/package.json")
        manifest = json.loads(member.read()) if member else {}
    return manifest.get("name", ""), manifest.get("version", "")


def _member(package: bytes, path: str) -> bytes:
    with tarfile.open(fileobj=io.BytesIO(package), mode="r:gz") as archive:
        member = archive.extractfile(f"package/{path}")
        if member is None:
            raise ValueError(f"package/{path} is not a file")
        return member.read()


def fetch(sources: list[str]) -> list[str]:
    """Write each served asset to ASSET_DIR, and return a line for each package that failed.

    A source is a registry's address, a package file, or a folder of package files. A
    pinned package that no package file holds comes from the registry named, else from
    the registry npm uses.
    """
    files: list[Path] = []
    registry_url = ""
    for source in sources:
        path = Path(source).expanduser()
        if path.is_dir():
            files.extend(sorted(path.glob("*.tgz")))
        elif path.is_file():
            files.append(path)
        else:
            registry_url = source
    given = {}
    problems = []
    for file in files:
        try:
            package = file.read_bytes()
            given[_package_id(package)] = package
        except (OSError, KeyError, tarfile.TarError, ValueError) as error:
            problems.append(f"{file}: {error}")
    for package_id in dict.fromkeys((a.package, a.version) for a in served()):
        name, version = package_id
        try:
            package = given.get(package_id)
            if package is None:
                with urllib.request.urlopen(package_url(registry_url or registry(), name, version), timeout=120) as response:
                    package = response.read()
            contents = {}
            for asset in (a for a in served() if (a.package, a.version) == package_id):
                contents[asset.name] = _member(package, asset.path)
                if integrity(contents[asset.name]) != asset.integrity:
                    raise ValueError(f"its {asset.path} is not the pinned file")
            ASSET_DIR.mkdir(parents=True, exist_ok=True)
            for asset_name, content in contents.items():
                (ASSET_DIR / asset_name).write_bytes(content)
        except (OSError, KeyError, tarfile.TarError, ValueError) as error:
            problems.append(f"{name} {version}: {error}")
    return problems


def main(argv: list[str] | None = None) -> int:
    problems = fetch(sys.argv[1:] if argv is None else argv)
    for problem in problems:
        print(f"fetch-assets: {problem}", file=sys.stderr)
    wanted = served()
    held = [asset for asset in wanted if local_copy(asset.name)]
    print(f"{len(held)} of {len(wanted)} assets are in {ASSET_DIR}, and the pages load those from the server.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
