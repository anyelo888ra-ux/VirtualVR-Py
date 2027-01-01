"""VirtualVR-Py command-line interface and first-run edition selector."""
import argparse
import json
import os
import platform
import sys
from pathlib import Path

from . import __version__
from .core.device_profiles import load_profile
from .runtime.runtime_manager import RuntimeManager
from .integrations import get_integration, list_integrations, validate_registry

EDITIONS = {
    "windows": ("personal", "business"),
    "linux": ("business-server",),
    "darwin": (),
}

PROFILE_NAMES = ("generic", "quest2", "quest3", "visionpro")


def _config_file() -> Path:
    system = platform.system().lower()
    if system == "windows":
        root = Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming"))
    else:
        root = Path(os.environ.get("XDG_CONFIG_HOME", Path.home() / ".config"))
    return root / "virtualvr" / "settings.json"


def _read_settings() -> dict:
    path = _config_file()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def _save_settings(settings: dict) -> None:
    path = _config_file()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(settings, indent=2) + "\n", encoding="utf-8")


def _save_edition(edition: str) -> None:
    settings = _read_settings()
    settings.update({
        "edition": edition,
        "setup_version": __version__,
        "auto_update": settings.get("auto_update", True),
    })
    _save_settings(settings)


def _supported_editions():
    return EDITIONS.get(platform.system().lower(), ())


def _choose_windows_edition(non_interactive: bool) -> str:
    if non_interactive or not sys.stdin.isatty():
        return "personal"
    print("\nChoose your VirtualVR-Py edition:")
    print("  1. Personal  — stable tools for individual developers")
    print("  2. Business  — early-access features and testing tools")
    while True:
        choice = input("Select [1/2]: ").strip()
        if choice in ("1", "2"):
            return "personal" if choice == "1" else "business"
        print("Please enter 1 or 2.")


def setup(non_interactive=False) -> int:
    system = platform.system().lower()
    print(f"VirtualVR-Py {__version__} setup")
    print(f"Detected OS: {platform.system()} ({platform.machine()})")
    print(f"Python: {sys.version.split()[0]}")
    if sys.version_info < (3, 10):
        print("Python 3.10 or newer is required.")
        return 2
    if system == "windows":
        edition = _choose_windows_edition(non_interactive)
    elif system == "linux":
        edition = "business-server"
        print("Linux detected: selecting Business Server automatically.")
    elif system == "darwin":
        print("macOS support is planned but not confirmed or available yet.")
        print("No edition was selected and no system changes were made.")
        return 2
    else:
        print("This operating system is not currently supported.")
        return 2
    _save_edition(edition)
    print(f"Selected edition: {edition}")
    print(f"Configuration saved to: {_config_file()}")
    print("Python environment check: passed")
    try:
        for profile_name in PROFILE_NAMES:
            load_profile(profile_name)
    except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
        print(f"Profile validation failed: {exc}")
        return 2
    print(f"Bundled device profiles: {len(PROFILE_NAMES)} validated")
    print("Setup saves preferences only; it does not install drivers,")
    print("enable an OpenXR runtime, or change privileged system settings.")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(prog="virtualvr", description="VirtualVR-Py simulator toolkit")
    parser.add_argument("--version", action="version", version=f"VirtualVR-Py {__version__}")
    sub = parser.add_subparsers(dest="command")

    p_setup = sub.add_parser("setup", help="Detect your OS and select the supported edition")
    p_setup.add_argument("--yes", action="store_true", help="Use safe defaults without prompting")

    p_edition = sub.add_parser("edition", help="Show or change the selected edition")
    p_edition.add_argument("action", choices=["show", "switch"], nargs="?", default="show")
    p_edition.add_argument("--to", choices=["personal", "business", "business-server"])

    sub.add_parser("info", help="Show platform and installation information")
    sub.add_parser("doctor", help="Run non-invasive environment diagnostics")

    p_profiles = sub.add_parser("profiles", help="List or inspect simulation-reference profiles")
    p_profiles.add_argument("action", choices=["list", "show", "validate"], nargs="?", default="list")
    p_profiles.add_argument("name", nargs="?", choices=PROFILE_NAMES)

    p_openxr = sub.add_parser("openxr", help="Inspect OpenXR runtime configuration")
    openxr_actions = p_openxr.add_subparsers(dest="openxr_action", required=True)
    openxr_actions.add_parser("status", help="Show the configured OpenXR runtime manifest")
    openxr_actions.add_parser("validate", help="Validate manifest fields and runtime library path")

    p_games = sub.add_parser("games", help="Inspect planned game and engine integration targets")
    games_actions = p_games.add_subparsers(dest="games_action", required=True)
    games_actions.add_parser("list", help="List integration targets and their current status")
    p_games_inspect = games_actions.add_parser("inspect", help="Show integration requirements")
    p_games_inspect.add_argument("integration_id")
    games_actions.add_parser("validate", help="Validate the integration metadata registry")

    p_update = sub.add_parser("update", help="Check or install the latest stable GitHub release")
    p_update.add_argument(
        "action", choices=["check", "install", "enable", "disable"],
        nargs="?", default="check",
    )

    parser.add_argument("--device", default="generic", help="Device profile name")
    parser.add_argument("--debug", action="store_true", help="Open the local debugger")
    args = parser.parse_args(argv)

    if args.command == "setup":
        return setup(args.yes)
    if args.command == "edition":
        settings = _read_settings()
        if args.action == "switch":
            target = args.to
            if not target:
                parser.error("edition switch requires --to")
            if target not in _supported_editions():
                print(f"Edition '{target}' is not supported on {platform.system()}.")
                return 2
            _save_edition(target)
            print(f"Edition preference changed to: {target}")
        else:
            print(settings.get("edition", "Not configured. Run: virtualvr setup"))
        return 0
    if args.command == "games":
        if args.games_action == "validate":
            errors = validate_registry()
            for error in errors:
                print(f"[ERROR] {error}")
            if not errors:
                print(f"Validated {len(list_integrations())} integration targets.")
            return 1 if errors else 0
        if args.games_action == "inspect":
            try:
                print(json.dumps(get_integration(args.integration_id), indent=2))
            except KeyError as exc:
                print(str(exc))
                return 2
            return 0
        for item in list_integrations():
            print(f"{item['id']} [{item['status']}] — {item['name']}")
        print("These are planned targets, not verified VirtualVR-Py integrations.")
        return 0
    if args.command == "update":
        if args.action in ("enable", "disable"):
            settings = _read_settings()
            settings["auto_update"] = args.action == "enable"
            _save_settings(settings)
            print(f"Automatic updates: {'enabled' if settings['auto_update'] else 'disabled'}")
            return 0

        from .update import check_for_updates, install_update
        status = check_for_updates(__version__)
        if args.action == "check":
            print(json.dumps(status, indent=2))
            return 0 if status["error"] is None else 2
        if status["error"]:
            print(status["error"])
            return 2
        if not status["update_available"]:
            print(f"VirtualVR-Py {__version__} is already up to date.")
            return 0
        print(f"Installing VirtualVR-Py {status['latest_version']} from PyPI...")
        result = install_update(status["latest_version"])
        if result.returncode != 0:
            print("Update failed. Your current installation was left in place.")
            return result.returncode or 1
        print("Update installed. Restart VirtualVR-Py to use the new version.")
        return 0

    if args.command == "profiles":
        if args.action == "validate":
            failures = []
            for name in PROFILE_NAMES:
                try:
                    profile = load_profile(name)
                    if profile.get("id") != name:
                        raise ValueError("profile id does not match its filename")
                    print(f"[OK] {name}: {profile.get('display_name', name)}")
                except (FileNotFoundError, ValueError, json.JSONDecodeError) as exc:
                    failures.append(f"{name}: {exc}")
                    print(f"[ERROR] {name}: {exc}")
            print(f"Validated {len(PROFILE_NAMES) - len(failures)}/{len(PROFILE_NAMES)} profiles.")
            return 1 if failures else 0
        if args.action == "show":
            if not args.name:
                parser.error("profiles show requires a profile name")
            print(json.dumps(load_profile(args.name), indent=2))
        else:
            for name in PROFILE_NAMES:
                profile = load_profile(name)
                print(f"{name}: {profile.get('display_name', name)}")
            print("All entries are simulation-reference profiles, not hardware connections.")
        return 0
    if args.command == "info":
        print(json.dumps({
            "version": __version__,
            "auto_update": _read_settings().get("auto_update", True),
            "os": platform.platform(),
            "system": platform.system(),
            "architecture": platform.machine(),
            "python": sys.version.split()[0],
            "python_supported": sys.version_info >= (3, 10),
            "edition": _read_settings().get("edition", "not-configured"),
            "config": str(_config_file()),
            "profiles": list(PROFILE_NAMES),
        }, indent=2))
        return 0
    if args.command == "openxr":
        status = RuntimeManager().openxr_status()
        print(json.dumps(status, indent=2))
        if args.openxr_action == "validate":
            return 0 if status["runtime_manifest_valid"] else 2
        return 0
    if args.command == "doctor":
        status = RuntimeManager().openxr_status()
        print(f"VirtualVR-Py {__version__} diagnostics")
        print(f"OS: {platform.system()} | Architecture: {platform.machine()}")
        print(f"Python: {sys.version.split()[0]} (requires 3.10+)")
        print(f"Edition: {_read_settings().get('edition', 'not configured')}")
        print(f"Bundled profiles: {len(PROFILE_NAMES)}")
        print(f"OpenXR runtime manifest: {'found' if status['runtime_manifest_found'] else 'not found'}")
        validation = "valid" if status["runtime_manifest_valid"] else (
            "invalid" if status["runtime_manifest_found"] else "not available"
        )
        print(f"OpenXR manifest validation: {validation}")
        if status["runtime_library_exists"] is not None:
            print(f"OpenXR runtime library exists: {status['runtime_library_exists']}")
        print("VirtualVR native OpenXR runtime: not implemented")
        print("Physical headset connection: not implemented")
        print("System changes: none")
        return 0

    # Only simulator launches perform an automatic update check.
    settings = _read_settings()
    if settings.get("auto_update", True) and os.environ.get("VIRTUALVR_NO_UPDATE_CHECK") != "1":
        from .update import check_for_updates, install_update
        update_status = check_for_updates(__version__)
        if update_status["error"]:
            print(f"Update check skipped: {update_status['error']}")
        elif update_status["update_available"]:
            target = update_status["latest_version"]
            print(f"VirtualVR-Py {target} is available; updating before launch...")
            result = install_update(target)
            if result.returncode != 0:
                print("Automatic update failed. The simulator was not started with the old version.")
                print("Retry with: virtualvr update install")
                return result.returncode or 1
            print("Update installed. Restarting VirtualVR-Py...")
            launch_args = list(argv) if argv is not None else sys.argv[1:]
            os.execv(sys.executable, [sys.executable, "-m", "virtualvr.cli", *launch_args])

    from .application import VirtualVR
    app = VirtualVR(device=args.device, debug=args.debug)
    app.start()
    if not args.debug:
        print(json.dumps({"running": app.running, "device": args.device,
                          "runtime": "local-simulation"}, indent=2))
        app.stop()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
