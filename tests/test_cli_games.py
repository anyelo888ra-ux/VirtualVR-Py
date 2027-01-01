import json
import os
import subprocess
import sys


def run_cli(*args):
    env = os.environ.copy()
    env["VIRTUALVR_NO_UPDATE_CHECK"] = "1"
    return subprocess.run(
        [sys.executable, "-m", "virtualvr.cli", *args],
        text=True,
        capture_output=True,
        env=env,
        check=False,
    )


def test_games_list_shows_planned_integrations():
    result = run_cli("games", "list")
    assert result.returncode == 0
    assert "minecraft-java-vivecraft" in result.stdout
    assert "planned" in result.stdout
    assert "not a verified integration" in result.stdout.lower()


def test_games_inspect_outputs_json():
    result = run_cli("games", "inspect", "vrchat-pc")
    assert result.returncode == 0
    data = json.loads(result.stdout)
    assert data["id"] == "vrchat-pc"
    assert data["status"] == "planned"


def test_games_validate_registry():
    result = run_cli("games", "validate")
    assert result.returncode == 0
    assert "Validated 5 integration targets." in result.stdout
