"""Runtime discovery without modifying system configuration."""
from .openxr_bridge import OpenXRBridge

class RuntimeManager:
    def __init__(self):
        self.openxr = OpenXRBridge()

    def capabilities(self):
        return {"local_simulation": True, "openxr_runtime": self.openxr.available}
