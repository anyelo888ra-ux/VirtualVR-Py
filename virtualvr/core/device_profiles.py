"""Load bundled descriptive device profile JSON files."""
import json
from importlib.resources import files


def load_profile(name: str) -> dict:
    """Load a bundled simulation reference profile by its short name."""
    filename = f"{name.lower()}.json"
    profile_path = files("virtualvr").joinpath("data", "profiles", filename)
    try:
        data = json.loads(profile_path.read_text(encoding="utf-8"))
    except (FileNotFoundError, ModuleNotFoundError) as exc:
        raise FileNotFoundError(f"Unknown VirtualVR profile: {name}") from exc
    if data.get("profile_type") != "simulation_reference":
        raise ValueError("Profile must be marked as simulation_reference")
    return data
