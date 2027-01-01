# VirtualVR-Py

**Your PC. Your Virtual Reality.**

VirtualVR-Py is a free, open-source Python toolkit for developing and testing local virtual-reality simulations. It provides virtual headset and controller state, a Python SDK, a lightweight debugger, device-profile references, and a foundation for future native OpenXR work.

> **Current status — early development:** the current implementation is a local simulator and SDK scaffold. It is not a system-wide OpenXR runtime, does not create a real headset device, and does not make arbitrary commercial games detect a headset.

## Features in the current scaffold

- Dependency-free core state for a virtual headset and two controllers.
- Python API: `from virtualvr import VirtualVR`.
- Button callback registration.
- Basic optional Tk debugger with clickable test buttons.
- CLI version, local prerequisite check, and simulation launch.
- Explicit separation between simulated state and real runtime capabilities.

## Quick start

Requires Python 3.10+.

```bash
python -m pip install -e .
python main.py --version
python main.py --install --auto
python main.py --device generic
```

Open the debugger:

```bash
python main.py --debug
```

## Python SDK

```python
from virtualvr import VirtualVR

vr = VirtualVR(device="generic", debug=False)
vr.start()

@vr.on_button("A")
def on_a_pressed():
    print("A pressed")

vr.emit_button("A")  # Inject a test event in the local simulator.
print(vr.headset.get_pose())
vr.stop()
```

The current scaffold exposes simulated pose/controller state only. Input events are injected by the application or debugger; physical tracking is not provided.

## Architecture

- `virtualvr/core`: headset, controller, pose, and session simulation.
- `virtualvr/debug`: local diagnostics UI.
- `virtualvr/runtime/native`: reserved for future native runtime work.
- `virtualvr/integrations`: future SteamVR/OpenXR/OSC adapters.
- `config/profiles`: reference profiles; these do not impersonate proprietary devices.
- `tests`: automated tests.

See [OpenXR status](docs/openxr.md) and [game compatibility](docs/game-compatibility.md).

## Roadmap

1. Stabilize the Python simulation API and tests.
2. Expand the debugger: live pose, controller state, input mapping, and embeddable panel.
3. Add profile validation and configuration loading.
4. Design and implement a native OpenXR runtime bridge, subject to conformance and security review.
5. Verify game integrations with reproducible test reports.
6. Build signed/reproducible Windows MSI packages and a secure updater.

## Compatibility policy

A profile is descriptive simulation data, not proof of runtime support. Minecraft Java VR generally relies on Vivecraft and a supported runtime; Roblox PC VR requires a supported VR runtime/device; VRChat OSC is not headset emulation. No game is marked verified until it has been tested.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Bug reports should include OS, Python version, logs, and exact reproduction steps.

## License

MIT. See [LICENSE](LICENSE).

VirtualVR-Py is an independent community project and is not affiliated with Meta, Apple, Valve, Roblox, VRChat, or Mojang.
