"""Input event injection for local simulation."""
class InputManager:
    def __init__(self):
        self.pressed: set[str] = set()

    def press(self, name: str):
        self.pressed.add(name.upper())

    def release(self, name: str):
        self.pressed.discard(name.upper())

    def is_pressed(self, name: str) -> bool:
        return name.upper() in self.pressed
