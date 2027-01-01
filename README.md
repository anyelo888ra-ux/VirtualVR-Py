# VirtualVR-Py

**Your PC. Your Virtual Reality.**

VirtualVR-Py is a free, open-source Python SDK and local VR simulation toolkit for developers. It provides a controllable virtual headset, left/right controller state, deterministic input injection, pose simulation, lifecycle/input callbacks, device-reference profiles, a debugger, OS diagnostics, and read-only OpenXR runtime discovery.

> **Version 1.0.0 scope:** the Python local-simulation SDK is available. VirtualVR-Py is not a native OpenXR runtime, SteamVR driver, system-wide virtual headset, or physical-device bridge. It does not make arbitrary games detect its simulated headset.

## Install

Requires Python 3.10 or newer.

```bash
python -m pip install --upgrade "virtualvr-py[personal]"
virtualvr setup
```

For development from a source checkout:

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

The setup command detects the operating system:
- **Windows 10/11:** choose Personal or Business.
- **Linux:** selects Business Server.
- **macOS:** planned; not yet supported.

Edition extras (`personal`, `business`, and `server`) are currently packaging selectors only. They do not install separate feature sets or create a security boundary. Setup saves the edition preference and performs non-invasive checks; it does not silently install drivers, change registry settings, or switch OpenXR runtimes.

## Quick start

```python
from virtualvr import VirtualVR, Vector3

vr = VirtualVR(device="quest3")

@vr.on_connect
def connected(device):
    print("Simulation started:", device.device)

@vr.on_button("A")
def button_pressed():
    print("A pressed")

@vr.on_pose
def pose_updated(pose):
    print("Head pose:", pose.position)

vr.start()
vr.emit_button("A")  # Inject a local test event.
vr.set_head_pose(position=Vector3(0, 1.6, 0))
vr.release_button("A")
vr.stop()
```

All poses and inputs in this example are simulated in the Python process. No physical headset tracking or real controller input is read.

## SDK features

- **Lifecycle:** `start()`, `stop()`, `running`, `on_connect`, `on_disconnect`.
- **Input simulation:** `on_button()`, `emit_button()`, `release_button()`.
- **Pose simulation:** `set_head_pose()`, `headset.get_pose()`, `on_pose`.
- **Controller state:** left and right controller data structures.
- **Typed data models:** `Pose`, `Vector3`, and `ControllerState`.
- **Profiles:** generic, Meta Quest 2, Meta Quest 3, and Apple Vision Pro reference profiles; the SDK validates profile IDs when constructing `VirtualVR` and exposes the selected metadata as `vr.profile`.
- **Diagnostics:** OS/Python information and read-only OpenXR manifest discovery.
- **Debugger:** optional local debug window (`debug=True`).

## Device and platform profile references

These are **simulation/reference profiles**, not certified hardware integrations:

| Profile | Reference target | What it means |
|---|---|---|
| `generic` | Generic XR device | Generic simulated headset/controller profile |
| `quest2` | Meta Quest 2 | Descriptive reference profile only |
| `quest3` | Meta Quest 3 | Descriptive reference profile only |
| `visionpro` | Apple Vision Pro / visionOS | Descriptive reference profile only |

**Compatibility status:** VirtualVR-Py 1.0.0 does not connect to, control, or emulate these physical devices at the operating-system level. The Quest 2/3 and Vision Pro profiles let developers select a named simulation reference inside the SDK. visionOS is Apple's operating system/platform name; Apple Vision Pro is the headset.

## Automatic updates

Before starting the simulator, the CLI checks GitHub for a newer stable release. If one is available, it installs that exact version from PyPI and restarts. If the update cannot be installed, the simulator does not start with the old version; if GitHub is unreachable, the check is skipped. Automatic updates can be disabled.

```bash
virtualvr update check
virtualvr update install
virtualvr update disable
virtualvr update enable
```

See [automatic update behavior](docs/updater.md).

## CLI

```bash
virtualvr --version
virtualvr setup
virtualvr edition show
virtualvr edition switch --to business
virtualvr info
virtualvr doctor
virtualvr profiles list
virtualvr profiles show quest3
virtualvr profiles validate
virtualvr openxr status
virtualvr openxr validate
virtualvr games list
virtualvr games inspect minecraft-java-vivecraft
virtualvr games validate
```

- `info` reports version, OS, architecture, Python, edition, config location, and bundled profile IDs.
- `doctor` performs non-invasive environment diagnostics.
- `profiles list` lists bundled simulation profiles; `profiles show quest3` prints metadata; `profiles validate` checks every bundled profile.
- `openxr status` discovers an already selected runtime manifest; `openxr validate` checks required fields and the configured library path. A valid manifest does **not** prove that the runtime can start or that a headset is connected.
- `games list`, `games inspect <id>`, and `games validate` inspect the planned integration registry. Entries are not working game adapters.

## Native Core and language SDKs

VisionXR now includes an initial native C ABI for local simulation state, with C and C++ usage plus starter C# P/Invoke and LuaJIT FFI bindings. Build it with CMake:

```bash
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

These bindings share lifecycle and simulated state; they do not provide hardware tracking or an OpenXR session. A separate native session lifecycle model is available under `native/openxr` for testing state transitions and frame-call order, but it is not a loader-compatible runtime. See [SDK instructions](sdk/README.md) and the [VisionXR runtime architecture](docs/visionxr-runtime.md).

## OpenXR and real headset compatibility

OpenXR is the API applications use to communicate with an XR runtime. VirtualVR-Py can inspect selected runtime manifest metadata, but it does not implement or register its own runtime, load native runtime libraries, submit frames, or expose simulated devices to OpenXR applications.

VisionXR's native simulation core is now present, but a conformant OpenXR runtime still requires loader-facing entry points, graphics/session lifecycle, tracking and input, a runtime manifest, validation, and compatibility testing. See [OpenXR status and roadmap](docs/openxr.md), [VisionXR runtime architecture](docs/visionxr-runtime.md), and the [native/multilanguage roadmap](docs/roadmap.md).

## Existing VR applications (not VirtualVR-Py integrations)

The following software has its own VR support routes. These are future integration targets; this list is informational and **does not mean VirtualVR-Py currently works with these applications**.

| Software | Existing VR route | VirtualVR-Py integration |
|---|---|---|
| Minecraft: Java Edition | Community [Vivecraft](https://www.vivecraft.org/) mod with a supported headset/runtime | Not integrated or verified |
| Roblox for Windows PC | Roblox PC VR mode with a supported headset/runtime | Not integrated or verified |
| VRChat for PC | Native VR mode through supported headset/runtime; OSC is auxiliary only | Not integrated or verified |
| Unity / Unreal OpenXR apps | OpenXR runtime and compatible hardware | Not integrated or verified |

See [the detailed compatibility matrix](docs/game-compatibility.md).

## Supported development environment

- Windows 10/11 x64: primary tested target.
- Linux: basic Python package and manifest-discovery path; server edition selection is available.
- macOS: planned, not supported in this release.
- Python 3.10+: supported package baseline.
- C ABI and starter C/C++/C#/Lua bindings are now in the repository; full SDK parity and a compiled Python binding remain in progress. The project does not translate arbitrary Python programs into other languages.

## Project structure

- `virtualvr/core`: simulator, headset, controllers, input, tracking, and typed data.
- `virtualvr/debug`: local debugger UI.
- `virtualvr/runtime`: capability reporting and read-only OpenXR discovery.
- `native`: VisionXR native simulation core and C ABI.
- `sdk`: C++, C#, and Lua starter bindings.
- `virtualvr/data/profiles`: bundled descriptive device profiles.
- `tests`: automated tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Contributions should include reproducible tests and clearly distinguish simulation from hardware/runtime integration.

## License

MIT. See [LICENSE](LICENSE).

VirtualVR-Py is an independent community project and is not affiliated with Meta, Apple, Valve, Roblox, Mojang, or Khronos.
