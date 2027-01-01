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
            "runtime_manifest_valid": False,
            "manifest_path": str(manifest_path) if manifest_path else None,
            "runtime_name": None,
            "runtime_library": None,
            "runtime_library_exists": None,
            "validation_errors": [],
            "error": discovery_error,
            "note": "Discovery only; VirtualVR-Py is not an OpenXR runtime.",
        }
        if manifest_path is None:
            if discovery_error:
                result["validation_errors"].append(discovery_error)
            return result

        try:
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            if not isinstance(manifest, dict):
                raise ValueError("The manifest root must be a JSON object.")
            runtime = manifest.get("runtime")
            if not isinstance(runtime, dict):
                raise ValueError("The manifest must contain a runtime object.")

            name = runtime.get("name")
            library = runtime.get("library_path")
            errors = []
            if not isinstance(name, str) or not name.strip():
                errors.append("runtime.name must be a non-empty string.")
            if not isinstance(library, str) or not library.strip():
                errors.append("runtime.library_path must be a non-empty string.")

            library_path = (
                Path(os.path.expandvars(library)).expanduser()
                if isinstance(library, str) and library.strip()
                else None
            )
            library_exists = (
                library_path.is_file()
                if library_path and library_path.is_absolute()
                else None
            )
            if library_exists is False:
                errors.append("The configured runtime library does not exist.")

            result.update({
                "runtime_manifest_found": True,
                "runtime_manifest_valid": not errors,
                "runtime_name": name if isinstance(name, str) else None,
                "runtime_library": str(library_path) if library_path else None,
                "runtime_library_exists": library_exists,
                "validation_errors": errors,
                "error": "; ".join(errors) if errors else None,
            })
        except (OSError, json.JSONDecodeError, AttributeError, TypeError, ValueError) as exc:
            message = f"Could not read runtime manifest: {exc}"
            result["error"] = message
            result["validation_errors"] = [message]
        return result

    def start(self):
        raise RuntimeError(
            "VirtualVR-Py does not implement an OpenXR runtime. "
            "The OpenXR status command only discovers an already configured runtime."
        )
