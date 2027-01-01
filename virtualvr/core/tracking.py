"""Deterministic manual tracking helpers for simulation."""
from .types import Pose, Vector3

class TrackingState:
    def __init__(self):
        self.head = Pose()
        self.left_hand = Pose()
        self.right_hand = Pose()

    def set_head_position(self, x=0.0, y=0.0, z=0.0):
        self.head.position = Vector3(float(x), float(y), float(z))
        self.head.tracked = True
