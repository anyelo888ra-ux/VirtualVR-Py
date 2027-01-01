"""High-level, dependency-free VirtualVR-Py SDK facade."""
from __future__ import annotations

from collections import defaultdict
from typing import Callable

from .core.simulator import Simulator
from .core.device_profiles import load_profile


class VirtualVR:
    """Control a local VR simulation and subscribe to lifecycle/input events.

    This API only controls the in-process simulator. It does not create a
    system headset, provide physical tracking, or act as an OpenXR runtime.
    """

    def __init__(self, device: str = "generic", debug: bool = False,
                 manual_control: bool = True):
        if not isinstance(device, str) or not device.strip():
            raise ValueError("device must be a non-empty profile name")
        self.profile = load_profile(device.strip().lower())
        self.simulator = Simulator(device=self.profile["id"])
        self.debug = debug
        self.manual_control = manual_control
        self._callbacks: dict[str, list[Callable]] = defaultdict(list)
        self.headset = self.simulator.headset
        self.controllers = self.simulator.controllers

    @property
    def running(self) -> bool:
        return self.simulator.running

    @property
    def device(self) -> str:
        return self.simulator.device

    def start(self) -> "VirtualVR":
        """Start the local simulation and notify connection subscribers."""
        if self.running:
            return self
        self.simulator.start()
        for callback in tuple(self._callbacks["connect"]):
            callback(self)
        if self.debug:
            from .debug.window import DebugWindow
            self.debug_window = DebugWindow(self)
            self.debug_window.open()
        return self

    def stop(self) -> None:
        """Stop the simulation and notify disconnect subscribers."""
        if not self.running:
            return
        for callback in tuple(self._callbacks["disconnect"]):
            callback(self)
        self.simulator.stop()

    def _subscribe(self, event: str, callback: Callable) -> Callable:
        if not callable(callback):
            raise TypeError("callback must be callable")
        self._callbacks[event].append(callback)
        return callback

    def on_connect(self, callback=None):
        """Subscribe to simulator start; usable as decorator or direct call."""
        if callback is None:
            return lambda fn: self._subscribe("connect", fn)
        return self._subscribe("connect", callback)

    def on_disconnect(self, callback=None):
        """Subscribe to simulator stop; usable as decorator or direct call."""
        if callback is None:
            return lambda fn: self._subscribe("disconnect", fn)
        return self._subscribe("disconnect", callback)

    def on_pose(self, callback=None):
        """Subscribe to manually updated headset poses."""
        if callback is None:
            return lambda fn: self._subscribe("pose", fn)
        return self._subscribe("pose", callback)

    def on_button(self, button: str):
        """Subscribe to a simulated button press."""
        if not isinstance(button, str) or not button.strip():
            raise ValueError("button must be a non-empty string")
        name = button.strip().upper()
        return lambda callback: self._subscribe(f"button:{name}", callback)

    def emit_button(self, button: str) -> None:
        """Inject a local test button event; no physical input is read."""
        if not isinstance(button, str) or not button.strip():
            raise ValueError("button must be a non-empty string")
        name = button.strip().upper()
        self.simulator.input.press(name)
        for callback in tuple(self._callbacks[f"button:{name}"]):
            callback()

    def release_button(self, button: str) -> None:
        """Release a button in the local input state."""
        self.simulator.input.release(button)

    def set_head_pose(self, position=None, rotation=None, tracked: bool = True):
        """Set a simulated headset pose and notify pose subscribers."""
        self.headset.set_pose(position=position, rotation=rotation, tracked=tracked)
        pose = self.headset.get_pose()
        for callback in tuple(self._callbacks["pose"]):
            callback(pose)
        return pose
