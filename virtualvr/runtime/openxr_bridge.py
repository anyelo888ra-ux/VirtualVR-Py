"""Placeholder interface for a future native OpenXR bridge."""
class OpenXRBridge:
    available = False

    def status(self) -> dict:
        return {
            "available": False,
            "reason": "Native OpenXR runtime is not implemented in this release."
        }

    def start(self):
        raise RuntimeError("VirtualVR-Py does not ship an OpenXR runtime yet.")
