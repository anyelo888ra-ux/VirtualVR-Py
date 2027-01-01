"""High-level SDK facade."""
from .core.simulator import Simulator

class VirtualVR:
    def __init__(self, device="generic", debug=False, manual_control=True):
        self.simulator = Simulator(device=device)
        self.debug = debug
        self.manual_control = manual_control
        self._callbacks = {}
        self.headset = self.simulator.headset
        self.controllers = self.simulator.controllers

    @property
    def running(self):
        return self.simulator.running

    def start(self):
        self.simulator.start()
        if self.debug:
            from .debug.window import DebugWindow
            self.debug_window = DebugWindow(self)
            self.debug_window.open()
        return self

    def stop(self):
        self.simulator.stop()

    def on_button(self, button):
        def decorator(callback):
            self._callbacks.setdefault(button.upper(), []).append(callback)
            return callback
        return decorator

    def emit_button(self, button):
        for callback in self._callbacks.get(button.upper(), []):
            callback()
