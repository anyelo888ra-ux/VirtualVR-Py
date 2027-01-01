"""Command-line interface."""
import argparse
import json
import platform
import sys
from pathlib import Path
from . import __version__

def main(argv=None):
    parser = argparse.ArgumentParser(prog="virtualvr", description="VirtualVR-Py simulator toolkit")
    parser.add_argument("--version", action="version", version=f"VirtualVR-Py {__version__}")
    parser.add_argument("--install", action="store_true", help="Check local installation prerequisites")
    parser.add_argument("--auto", action="store_true", help="Use non-interactive checks (no privileged changes)")
    parser.add_argument("--update", action="store_true", help="Check for an update (download/install not implemented yet)")
    parser.add_argument("--device", default="generic", help="Device profile name")
    parser.add_argument("--debug", action="store_true", help="Open the local debugger")
    args = parser.parse_args(argv)

    if args.install:
        print(f"VirtualVR-Py {__version__} prerequisite check")
        print(f"Platform: {platform.system()} {platform.machine()}")
        print(f"Python: {sys.version.split()[0]}")
        print("No drivers or system settings were changed.")
        return 0
    if args.update:
        print("Update service is not implemented yet. Check GitHub Releases manually.")
        return 0

    from .application import VirtualVR
    app = VirtualVR(device=args.device, debug=args.debug)
    app.start()
    if not args.debug:
        print(json.dumps({"running": app.running, "device": args.device, "runtime": "local-simulation"}, indent=2))
        app.stop()
    return 0
