"""Small, dependency-free VR data types."""
from dataclasses import dataclass, field

@dataclass
class Vector3:
    x: float = 0.0
    y: float = 0.0
    z: float = 0.0

@dataclass
class Pose:
    position: Vector3 = field(default_factory=Vector3)
    rotation: Vector3 = field(default_factory=Vector3)
    tracked: bool = False

@dataclass
class ControllerState:
    buttons: set[str] = field(default_factory=set)
    trigger: float = 0.0
    grip: float = 0.0
    joystick_x: float = 0.0
    joystick_y: float = 0.0
    connected: bool = True
