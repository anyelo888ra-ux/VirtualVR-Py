"""Runtime discovery without modifying system configuration."""
from .openxr_bridge import OpenXRBridge


class RuntimeManager:
    def __init__(self):
        self.openxr = OpenXRBridge()

    def capabilities(self):
        status = self.openxr.status()
        return {
            "local_simulation": True,
            "native_openxr_bridge": self.openxr.available,
            "configured_openxr_runtime": status["runtime_manifest_found"],
            "openxr_manifest_valid": status["runtime_manifest_valid"],
            "runtime_library_exists": status["runtime_library_exists"],
        }

    def openxr_status(self):
        return self.openxr.status()
