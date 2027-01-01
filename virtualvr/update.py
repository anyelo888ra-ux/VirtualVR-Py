"""Release-aware updater for VirtualVR-Py.

The updater checks GitHub's latest stable release and installs the matching
version from PyPI. It never executes downloaded release assets directly.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

RELEASE_API = "https://api.github.com/repos/anyelo888ra-ux/VirtualVR-Py/releases/latest"
PROJECT_URL = "https://github.com/anyelo888ra-ux/VirtualVR-Py/releases"
_PACKAGE = "virtualvr-py"


def _version_tuple(value: str) -> tuple[int, ...]:
    """Extract numeric version components from tags such as v1.2.3."""
    match = re.search(r"(\d+(?:\.\d+){1,3})", str(value))
    if not match:
        raise ValueError(f"Invalid release version: {value!r}")
    parts = tuple(int(part) for part in match.group(1).split("."))
    return parts + (0,) * (4 - len(parts))


def is_newer_version(candidate: str, current: str) -> bool:
    """Return True only when candidate is numerically newer than current."""
    return _version_tuple(candidate) > _version_tuple(current)


def latest_release(timeout: float = 3.0) -> dict:
    """Fetch GitHub's latest published, non-draft stable release."""
    request = Request(
        RELEASE_API,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "VirtualVR-Py-Updater",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            release = json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as exc:
        raise RuntimeError(f"Could not check GitHub releases: {exc}") from exc

    if not isinstance(release, dict):
        raise RuntimeError("GitHub returned an invalid release response.")
    if release.get("draft") or release.get("prerelease"):
        raise RuntimeError("GitHub did not return a stable published release.")

    tag = str(release.get("tag_name", "")).strip()
    version = re.search(r"\d+(?:\.\d+){1,3}", tag)
    if not version:
        raise RuntimeError("The latest GitHub release has no valid semantic version.")

    return {
        "version": version.group(0),
        "tag": tag,
        "name": release.get("name") or tag,
        "url": release.get("html_url") or PROJECT_URL,
        "published_at": release.get("published_at"),
        "notes": release.get("body") or "",
    }


def check_for_updates(current_version: str) -> dict:
    """Compare the installed package with the latest stable GitHub release."""
    try:
        release = latest_release()
        available = is_newer_version(release["version"], current_version)
        return {
            "current_version": current_version,
            "latest_version": release["version"],
            "update_available": available,
            "release_url": release["url"],
            "release_name": release["name"],
            "error": None,
        }
    except (RuntimeError, ValueError) as exc:
        return {
            "current_version": current_version,
            "latest_version": None,
            "update_available": False,
            "release_url": PROJECT_URL,
            "release_name": None,
            "error": str(exc),
        }


def install_update(version: str) -> subprocess.CompletedProcess:
    """Install an exact published version from PyPI using the active Python."""
    if not re.fullmatch(r"\d+(?:\.\d+){1,3}", str(version)):
        raise ValueError("Refusing to install an invalid version string.")
    command = [
        sys.executable, "-m", "pip", "install", "--upgrade",
        f"{_PACKAGE}=={version}",
    ]
    return subprocess.run(command, check=False)
