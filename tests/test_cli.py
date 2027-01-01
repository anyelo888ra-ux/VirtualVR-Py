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


def test_cli_info_reports_version():
    result = run_cli("info")
    assert result.returncode == 0
    payload = json.loads(result.stdout)
    assert payload["version"]
    assert payload["python"] if "python" in payload else payload["os"]


def test_cli_doctor_is_non_invasive():
    result = run_cli("doctor")
    assert result.returncode == 0
    assert "System changes: none" in result.stdout


def test_cli_edition_show_before_setup():
    result = run_cli("edition", "show")
    assert result.returncode == 0
