"""Read-only OpenXR runtime manifest discovery.

This module does not implement an OpenXR runtime, load native libraries, or
change the active runtime. It only reports the runtime manifest selected by
the operating system, when one can be found.
"""
from __future__ import annotations

import json
import os
import platform
from pathlib import Path


class OpenXRBridge:
    """Inspect the configured OpenXR runtime without modifying the system."""

    available = False  # Native VirtualVR OpenXR runtime is not implemented.

    @staticmethod
    def _manifest_path() -> tuple[Path | None, str | None]:
        system = platform.system().lower()
        if system == "windows":
            try:
                import winreg

                key_path = r"SOFTWARE\Khronos\OpenXR\1"
                with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path) as key:
                    value, _ = winreg.QueryValueEx(key, "ActiveRuntime")
                return Path(os.path.expandvars(value)), None
            except (OSError, ImportError) as exc:
                return None, str(exc)

        if system == "linux":
            candidates = []
            override = os.environ.get("XR_RUNTIME_JSON")
            if override:
                candidates.append(Path(os.path.expandvars(override)).expanduser())
            config_home = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
            candidates.extend([
                config_home / "openxr" / "1" / "active_runtime.json",
                Path("/etc/xdg/openxr/1/active_runtime.json"),
                Path("/etc/openxr/1/active_runtime.json"),
            ])
            for candidate in candidates:
                if candidate.is_file():
                    return candidate, None
            return None, "No active_runtime.json was found in standard locations."

        return None, f"OpenXR runtime discovery is not configured for {platform.system()}."

    def status(self) -> dict:
        manifest_path, discovery_error = self._manifest_path()
        result = {
            "native_bridge_available": False,
            "runtime_manifest_found": False,
            "manifest_path": str(manifest_path) if manifest_path else None,
            "runtime_name": None,
            "runtime_library": None,
            "runtime_library_exists": None,
            "error": discovery_error,
            "note": "Discovery only; VirtualVR-Py is not an OpenXR runtime.",
        }
        if manifest_path is None:
            return result

        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            runtime = manifest.get("runtime", {})
            library = runtime.get("library_path")
            library_path = Path(os.path.expandvars(library)).expanduser() if library else None
            result.update({
                "runtime_manifest_found": True,
                "runtime_name": runtime.get("name"),
                "runtime_library": str(library_path) if library_path else None,
                "runtime_library_exists": library_path.is_file() if library_path and library_path.is_absolute() else None,
                "error": None,
            })
        except (OSError, json.JSONDecodeError, AttributeError, TypeError) as exc:
            result["error"] = f"Could not read runtime manifest: {exc}"
        return result

    def start(self):
        raise RuntimeError(
            "VirtualVR-Py does not implement an OpenXR runtime. "
            "The OpenXR status command only discovers an already configured runtime."
        )
