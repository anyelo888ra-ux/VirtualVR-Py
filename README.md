# VirtualVR-Py

**Your PC. Your Virtual Reality.**

VirtualVR-Py is a free, open-source Python toolkit for developing and testing local virtual-reality simulations. It provides virtual headset and controller state, a Python SDK, a lightweight debugger, device-profile references, and read-only discovery of an already configured OpenXR runtime.

> **Development status (0.2.1):** the local simulator and SDK are available. OpenXR runtime discovery is read-only. VirtualVR-Py does not ship its own native OpenXR runtime, create a system-wide virtual headset, or make arbitrary games detect the simulated device.

## Install

Requires Python 3.10 or newer.

```bash
python -m pip install virtualvr-py
virtualvr setup
```

For a source checkout:

```bash
python -m pip install ".[personal]"
```

The setup command detects the operating system:
- **Windows 10/11:** choose Personal or Business.
- **Linux:** automatically selects Business Server.
- **macOS:** planned, not confirmed or supported yet.

Edition extras (`personal`, `business`, and `server`) are packaging selectors only; they do not currently install separate feature sets or create a security boundary.

## Commands

```bash
virtualvr setup
virtualvr edition show
virtualvr edition switch --to business
virtualvr info
virtualvr doctor
virtualvr openxr status
virtualvr --version
```

`virtualvr openxr status` checks for an OpenXR runtime manifest already selected by the operating system. It does not load the runtime, change the active runtime, install drivers, or modify system settings.

## Python SDK

```python
from virtualvr import VirtualVR

vr = VirtualVR(device="generic", debug=False)
vr.start()

@vr.on_button("A")
def on_a_pressed():
    print("A pressed")

vr.emit_button("A")  # Inject a local test event.
print(vr.headset.get_pose())
vr.stop()
```

The current simulator exposes local pose/controller state. Physical tracking is not provided.

## Existing VR games and applications

The following projects already have VR support through their own mods, devices, or runtimes. **This is not a claim that they currently work with a VirtualVR-Py simulated headset.**

| Game / application | Existing VR route | Requirements / notes |
|---|---|---|
| **Minecraft: Java Edition** | [Vivecraft](https://www.vivecraft.org/) community mod | Requires Vivecraft and a supported SteamVR-compatible headset/runtime. Bedrock's former official VR support was discontinued. |
| **Roblox (Windows PC)** | Built-in PC VR mode | Requires a supported headset and configured Oculus/SteamVR runtime. See [Roblox's setup guide](https://en.help.roblox.com/hc/en-us/articles/208260046-Setting-up-VR-for-Roblox). |
| **VRChat (PC)** | Built-in VR mode | Uses supported headsets/runtimes such as SteamVR. OSC is an auxiliary avatar/chatbox interface, not headset emulation. |
| **Unity / Unreal OpenXR apps** | Native OpenXR | Require a functioning OpenXR runtime and compatible hardware. |

**VirtualVR-Py integration status:** none of these titles is currently verified with the VirtualVR-Py simulator. See [the detailed compatibility matrix](docs/game-compatibility.md).

## OpenXR status

OpenXR is an API used by applications to communicate with an XR runtime. VirtualVR-Py 0.2.1 can discover the selected runtime manifest on Windows and Linux, but does not implement its own runtime. A future native C/C++ implementation must provide graphics, tracking, input, session lifecycle, a runtime manifest, and validation before it can claim game compatibility.

See [OpenXR integration and roadmap](docs/openxr.md).

## Editions and release channels

| Platform | Personal | Business |
|---|---|---|
| Windows 10/11 | Stable track planned | Early Access + stable |
| Linux | Not offered initially | Business Server |
| macOS | Planned, unconfirmed | Planned, unconfirmed |

Business receives opt-in experimental and beta features first. Stabilized features can later move to Personal Stable. Business can also use stable releases. See [beta testing policy](docs/beta-testing.md).

## Architecture

- `virtualvr/core`: headset, controller, pose, and session simulation.
- `virtualvr/debug`: local diagnostics UI.
- `virtualvr/runtime`: runtime capability reporting and OpenXR manifest discovery.
- `virtualvr/runtime/native`: reserved for future native runtime implementation.
- `virtualvr/integrations`: planned SteamVR/OpenXR/OSC adapters.
- `virtualvr/data/profiles`: bundled descriptive device profiles.
- `tests`: automated tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the pull request template. Please select requested changes, platform, edition, acceptance criteria, tests, and risks.

## License

MIT. See [LICENSE](LICENSE).

VirtualVR-Py is an independent community project and is not affiliated with Meta, Apple, Valve, Roblox, VRChat, Mojang, or Khronos.
