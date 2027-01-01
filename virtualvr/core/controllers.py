"""Virtual left/right controller state."""
from dataclasses import dataclass
from .types import ControllerState

@dataclass
class ControllerPair:
    left: ControllerState
    right: ControllerState

    @classmethod
    def create(cls):
        return cls(ControllerState(), ControllerState())
