"""Local VR device simulator; not a system OpenXR runtime."""
from .headset import Headset
from .controllers import ControllerPair
from .input_manager import InputManager


class Simulator:
    """In-process simulation state for SDK development and tests."""

    def __init__(self, device="generic"):
        self.device = device
        self.headset = Headset()
        self.controllers = ControllerPair.create()
        self.input = InputManager()
        self.running = False

    def start(self):
        self.running = True
        return self

    def stop(self):
        self.running = False
        self.input.pressed.clear()
