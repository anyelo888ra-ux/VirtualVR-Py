import json
import os
import subprocess
import sys


def run_cli(*args, env=None):
    merged = os.environ.copy()
    if env:
        merged.update(env)
    return subprocess.run(
        [sys.executable, "-m", "virtualvr.cli", *args],
        text=True,
        capture_output=True,
        env=merged,
        check=False,
    )


def test_cli_info_reports_version_and_profiles():
    result = run_cli("info")
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["version"] == "1.0.0"
    assert "quest2" in payload["profiles"]
    assert "quest3" in payload["profiles"]
    assert "visionpro" in payload["profiles"]


def test_cli_doctor_is_non_invasive():
    result = run_cli("doctor")
    assert result.returncode == 0
    assert "System changes: none" in result.stdout
    assert "Physical headset connection: not implemented" in result.stdout


def test_cli_edition_show_before_setup():
    result = run_cli("edition", "show")
    assert result.returncode == 0


def test_cli_profiles_list_includes_reference_profiles():
    result = run_cli("profiles", "list")
    assert result.returncode == 0
    assert "quest2" in result.stdout
    assert "quest3" in result.stdout
    assert "visionpro" in result.stdout
    assert "simulation-reference" in result.stdout


def test_cli_profiles_show_returns_json():
    result = run_cli("profiles", "show", "visionpro")
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["id"] == "visionpro"
    assert payload["profile_type"] == "simulation_reference"


def test_cli_profiles_validate_all_bundled_profiles():
    result = run_cli("profiles", "validate")
    assert result.returncode == 0
    assert "Validated 4/4 profiles." in result.stdout
