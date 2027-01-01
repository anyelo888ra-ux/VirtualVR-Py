import json

from virtualvr.runtime.openxr_bridge import OpenXRBridge


def test_linux_openxr_manifest_discovery(tmp_path, monkeypatch):
    monkeypatch.setattr("virtualvr.runtime.openxr_bridge.platform.system", lambda: "Linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    monkeypatch.delenv("XR_RUNTIME_JSON", raising=False)

    manifest = tmp_path / "openxr" / "1" / "active_runtime.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text(json.dumps({
        "runtime": {
            "name": "Test OpenXR Runtime",
            "library_path": "/tmp/libtest-openxr.so"
        }
    }), encoding="utf-8")

    status = OpenXRBridge().status()

    assert status["runtime_manifest_found"] is True
    assert status["runtime_name"] == "Test OpenXR Runtime"
    assert status["native_bridge_available"] is False


def test_openxr_discovery_does_not_claim_runtime_when_missing(tmp_path, monkeypatch):
    monkeypatch.setattr("virtualvr.runtime.openxr_bridge.platform.system", lambda: "Linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    monkeypatch.delenv("XR_RUNTIME_JSON", raising=False)

    status = OpenXRBridge().status()

    assert status["runtime_manifest_found"] is False
    assert status["native_bridge_available"] is False


def test_openxr_manifest_invalid_json_is_reported(tmp_path, monkeypatch):
    monkeypatch.setattr("virtualvr.runtime.openxr_bridge.platform.system", lambda: "Linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    monkeypatch.delenv("XR_RUNTIME_JSON", raising=False)

    manifest = tmp_path / "openxr" / "1" / "active_runtime.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text("{not-json", encoding="utf-8")

    status = OpenXRBridge().status()

    assert status["runtime_manifest_found"] is False
    assert "Could not read runtime manifest" in status["error"]


def test_openxr_manifest_validation_reports_missing_runtime_library(tmp_path, monkeypatch):
    monkeypatch.setattr("virtualvr.runtime.openxr_bridge.platform.system", lambda: "Linux")
    monkeypatch.setenv("XDG_CONFIG_HOME", str(tmp_path))
    monkeypatch.delenv("XR_RUNTIME_JSON", raising=False)

    manifest = tmp_path / "openxr" / "1" / "active_runtime.json"
    manifest.parent.mkdir(parents=True)
    manifest.write_text(json.dumps({
        "runtime": {
            "name": "Missing Library Runtime",
            "library_path": str(tmp_path / "missing-runtime.so"),
        }
    }), encoding="utf-8")

    status = OpenXRBridge().status()

    assert status["runtime_manifest_found"] is True
    assert status["runtime_manifest_valid"] is False
    assert status["runtime_library_exists"] is False
    assert any("does not exist" in item for item in status["validation_errors"])
