"""Declarative registry of future application integration targets."""
from __future__ import annotations

from copy import deepcopy

_INTEGRATIONS = (
    {
        "id": "minecraft-java-vivecraft",
        "name": "Minecraft: Java Edition (Vivecraft)",
        "category": "game",
        "status": "planned",
        "integration_type": "openxr",
        "requirements": ["Vivecraft", "a functioning OpenXR runtime", "supported headset and controllers"],
        "notes": "No VirtualVR-Py adapter is shipped. Vivecraft's own VR path requires a supported runtime and hardware.",
    },
    {
        "id": "roblox-pc-vr",
        "name": "Roblox for Windows PC",
        "category": "game",
        "status": "planned",
        "integration_type": "openxr",
        "requirements": ["Roblox PC VR support", "a functioning OpenXR/compatible runtime", "supported headset"],
        "notes": "No VirtualVR-Py adapter is shipped or verified.",
    },
    {
        "id": "vrchat-pc",
        "name": "VRChat for PC",
        "category": "game",
        "status": "planned",
        "integration_type": "openxr",
        "requirements": ["VRChat PC", "a functioning supported XR runtime", "supported headset and controllers"],
        "notes": "No VirtualVR-Py adapter is shipped. OSC is optional auxiliary avatar messaging; it is not a headset runtime or a replacement for tracking.",
    },
    {
        "id": "unity-openxr",
        "name": "Unity OpenXR applications",
        "category": "engine",
        "status": "planned",
        "integration_type": "openxr",
        "requirements": ["Unity OpenXR configuration", "a functioning OpenXR runtime", "compatible graphics backend"],
        "notes": "Target for developer testing; no VirtualVR-Py runtime connection exists yet.",
    },
    {
        "id": "unreal-openxr",
        "name": "Unreal Engine OpenXR applications",
        "category": "engine",
        "status": "planned",
        "integration_type": "openxr",
        "requirements": ["Unreal OpenXR configuration", "a functioning OpenXR runtime", "compatible graphics backend"],
        "notes": "Target for developer testing; no VirtualVR-Py runtime connection exists yet.",
    },
)


def list_integrations() -> list[dict]:
    """Return a copy of all known integration targets."""
    return [deepcopy(item) for item in _INTEGRATIONS]


def get_integration(integration_id: str) -> dict:
    """Return one integration target by its stable identifier."""
    for item in _INTEGRATIONS:
        if item["id"] == integration_id:
            return deepcopy(item)
    raise KeyError(f"Unknown integration '{integration_id}'.")


def validate_registry() -> list[str]:
    """Return schema/uniqueness errors; an empty list means metadata is valid."""
    errors = []
    seen = set()
    required = {"id", "name", "category", "status", "integration_type", "requirements", "notes"}
    for index, item in enumerate(_INTEGRATIONS):
        missing = required - item.keys()
        if missing:
            errors.append(f"Entry {index} is missing: {', '.join(sorted(missing))}.")
        if item.get("id") in seen:
            errors.append(f"Duplicate integration id: {item.get('id')}.")
        seen.add(item.get("id"))
        if item.get("status") not in {"planned", "experimental", "verified", "unsupported"}:
            errors.append(f"Invalid status for {item.get('id')}.")
        if not isinstance(item.get("requirements"), list) or not item.get("requirements"):
            errors.append(f"{item.get('id')} must declare requirements.")
    return errors
