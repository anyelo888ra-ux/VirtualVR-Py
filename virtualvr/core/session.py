"""Lifecycle metadata for a local simulation session."""
from dataclasses import dataclass
from datetime import datetime, timezone

@dataclass
class Session:
    started_at: str | None = None
    active: bool = False

    def start(self):
        self.started_at = datetime.now(timezone.utc).isoformat()
        self.active = True

    def stop(self):
        self.active = False
