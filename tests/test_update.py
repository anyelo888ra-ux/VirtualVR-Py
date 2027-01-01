import io
import json

from virtualvr import __version__
from virtualvr import update


def test_version_comparison_handles_release_tags():
    assert update.is_newer_version("v1.0.1", "1.0.0")
    assert not update.is_newer_version("v1.0.0", "1.0.0")
    assert not update.is_newer_version("v0.9.9", "1.0.0")


def test_check_for_updates_reports_new_release(monkeypatch):
    release = {
        "tag_name": "v1.0.1",
        "name": "VirtualVR-Py 1.0.1",
        "html_url": "https://github.com/anyelo888ra-ux/VirtualVR-Py/releases/tag/v1.0.1",
        "published_at": "2027-01-01T00:00:00Z",
        "draft": False,
        "prerelease": False,
        "body": "Fixes",
    }

    class Response(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.close()

    monkeypatch.setattr(
        update,
        "urlopen",
        lambda request, timeout: Response(json.dumps(release).encode("utf-8")),
    )
    result = update.check_for_updates(__version__)
    assert result["update_available"] is True
    assert result["latest_version"] == "1.0.1"


def test_check_for_updates_does_not_offer_downgrade(monkeypatch):
    monkeypatch.setattr(
        update,
        "latest_release",
        lambda: {"version": "0.2.1", "url": "https://example.test", "name": "old"},
    )
    result = update.check_for_updates("1.0.0")
    assert result["update_available"] is False


def test_check_for_updates_reports_network_error(monkeypatch):
    def fail():
        raise RuntimeError("offline")

    monkeypatch.setattr(update, "latest_release", fail)
    result = update.check_for_updates("1.0.0")
    assert result["error"] == "offline"
    assert result["update_available"] is False


def test_install_update_pins_validated_version(monkeypatch):
    calls = []
    class Result:
        returncode = 0

    monkeypatch.setattr(update.subprocess, "run", lambda command, check: calls.append(command) or Result())
    result = update.install_update("1.0.1")
    assert result.returncode == 0
    assert calls[0][-1] == "virtualvr-py==1.0.1"
