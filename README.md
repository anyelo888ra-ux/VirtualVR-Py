# VirtualVR-Py

**Your PC. Your Virtual Reality.**

VirtualVR-Py is a free, open-source Python toolkit for developing and testing local virtual-reality simulations. It provides virtual headset and controller state, a Python SDK, a lightweight debugger, device-profile references, and a foundation for future native OpenXR work.

> **Development status:** this release is an early local simulator and SDK scaffold. It is not a system-wide OpenXR runtime, does not create a physical or system virtual headset, and does not make arbitrary games detect a headset.

## Install

Requires Python 3.10 or newer.

```bash
python -m pip install virtualvr-py
virtualvr setup
```

The setup command detects the operating system:
- **Windows 10/11:** choose Personal or Business.
- **Linux:** automatically selects Business Server.
- **macOS:** planned, not confirmed or supported yet.

Edition extras are available for environments that want to declare intent explicitly:

```bash
python -m pip install "virtualvr-py[personal]"   # Windows Personal
python -m pip install "virtualvr-py[business]"   # Windows Business
python -m pip install "virtualvr-py[server]"     # Linux Business Server
```

These extras are packaging selectors, not a licensing or security boundary. The first-run selector stores the edition preference in the user's configuration directory. It does not install drivers, change the registry, configure a system OpenXR runtime, or perform privileged operations.

Useful commands:

```bash
virtualvr setup
virtualvr edition show
virtualvr edition switch --to business
virtualvr info
virtualvr doctor
virtualvr --version
```

On Windows, `virtualvr setup --yes` selects Personal without prompting. Linux selects Business Server automatically. macOS setup exits with an explicit not-supported message.

## Editions and release channels

| Platform | Personal | Business |
|---|---|---|
| Windows 10/11 | Planned/stable track | Early Access + stable |
| Linux | Not offered initially | Business Server |
| macOS | Planned, unconfirmed | Planned, unconfirmed |

Business receives opt-in experimental and beta features first. Once tested and stabilized, approved features can move to Personal Stable. Business can also use stable releases. Read [the beta testing policy](docs/beta-testing.md).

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

The current scaffold exposes simulated pose/controller state only. Input events are injected by the application or debugger; physical tracking is not provided.

## Architecture

- `virtualvr/core`: headset, controller, pose, and session simulation.
- `virtualvr/debug`: local diagnostics UI.
- `virtualvr/runtime/native`: reserved for future native runtime work.
- `virtualvr/integrations`: future SteamVR/OpenXR/OSC adapters.
- `virtualvr/data/profiles`: bundled reference profiles included in pip distributions.
- `config/profiles`: editable source-tree copies of reference profiles.
- `tests`: automated tests.

See [OpenXR status](docs/openxr.md), [game compatibility](docs/game-compatibility.md), and [macOS status](macOS.md).

## Compatibility policy

A profile is descriptive simulation data, not proof of runtime support. Minecraft Java VR generally relies on Vivecraft and a supported runtime; Roblox PC VR requires a supported VR runtime/device; VRChat OSC is not headset emulation. No game is marked verified until it has been tested.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and the pull request template. Please select every requested change, platform, edition, and acceptance criterion so maintainers can understand the intended outcome.

## License

MIT. See [LICENSE](LICENSE).

VirtualVR-Py is an independent community project and is not affiliated with Meta, Apple, Valve, Roblox, VRChat, or Mojang.
