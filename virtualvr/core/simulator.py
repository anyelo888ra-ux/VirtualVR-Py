"""Local VR device simulator; does not impersonate a system OpenXR runtime."""
from .headset import Headset
from .controllers import ControllerPair

class Simulator:
    def __init__(self, device="generic"):
        self.device = device
        self.headset = Headset()
        self.controllers = ControllerPair.create()
        self.running = False

    def start(self):
        self.running = True
        return self

    def stop(self):
        self.running = False
