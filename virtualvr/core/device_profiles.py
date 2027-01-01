"""Load descriptive device profile JSON files."""
import json
from pathlib import Path

PROFILE_DIR = Path(__file__).resolve().parents[2] / "config" / "profiles"

def load_profile(name: str) -> dict:
    path = PROFILE_DIR / f"{name.lower()}.json"
    if not path.is_file():
        raise FileNotFoundError(f"Unknown VirtualVR profile: {name}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("profile_type") != "simulation_reference":
        raise ValueError("Profile must be marked as simulation_reference")
    return data
