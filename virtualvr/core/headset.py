"""Virtual headset state."""
from .types import Pose

class Headset:
    def __init__(self):
        self.pose = Pose()

    def get_pose(self) -> Pose:
        return self.pose

    def set_pose(self, position=None, rotation=None, tracked=True):
        if position is not None:
            self.pose.position = position
        if rotation is not None:
            self.pose.rotation = rotation
        self.pose.tracked = tracked
