"""json-editor, the form page's form library: its pinned release, and a copy the server serves.

The form page loads json-editor from the jsDelivr CDN until the project holds a copy at
LOCAL_COPY. `just fetch-json-editor` makes that copy from an npm registry or from a package
file, and keeps it only when its hash is the pinned one, which the browser checks too.
"""

from __future__ import annotations

import base64
import hashlib
import io
import os
import sys
import tarfile
import urllib.request
from pathlib import Path

from . import settings

# Change the version and the hash together.
VERSION = "2.17.4"
INTEGRITY = "sha384-tFqXnzz4Fmjc2hvJ1bNbE4zovNWw+xov06nLRHI2xH79OpnpndYadTVOZ9TFWhjF"
CDN_URL = f"https://cdn.jsdelivr.net/npm/@json-editor/json-editor@{VERSION}/dist/jsoneditor.js"
LOCAL_COPY = settings.PROJECT_DIR / "vendor" / "jsoneditor.js"

DEFAULT_REGISTRY = "https://registry.npmjs.org/"
PACKAGE_MEMBER = "package/dist/jsoneditor.js"


def integrity(content: bytes) -> str:
    """The subresource integrity value of a file, in the form INTEGRITY has."""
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


def package_url(registry_url: str) -> str:
    """The address of the pinned release's package file in an npm registry."""
    return f"{registry_url.rstrip('/')}/@json-editor/json-editor/-/json-editor-{VERSION}.tgz"


def fetch(source: str = "") -> Path:
    """Write json-editor to LOCAL_COPY from a package file, a registry address, or npm's registry."""
    path = Path(source).expanduser()
    if source and path.is_file():
        package = path.read_bytes()
    else:
        with urllib.request.urlopen(package_url(source or registry()), timeout=60) as response:
            package = response.read()
    with tarfile.open(fileobj=io.BytesIO(package), mode="r:gz") as archive:
        member = archive.extractfile(PACKAGE_MEMBER)
        if member is None:
            raise ValueError(f"{PACKAGE_MEMBER} in the package is not a file")
        content = member.read()
    if integrity(content) != INTEGRITY:
        raise ValueError(f"the package's {PACKAGE_MEMBER} is not json-editor {VERSION} as pinned")
    LOCAL_COPY.parent.mkdir(parents=True, exist_ok=True)
    LOCAL_COPY.write_bytes(content)
    return LOCAL_COPY


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    try:
        copy = fetch(args[0] if args else "")
    except (OSError, KeyError, tarfile.TarError, ValueError) as error:
        print(f"fetch-json-editor: {error}", file=sys.stderr)
        return 1
    print(f"json-editor {VERSION} is at {copy}, and the form page loads it from the server.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
