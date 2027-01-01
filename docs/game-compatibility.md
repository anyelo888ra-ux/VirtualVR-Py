# Device and application compatibility

This document separates **simulation reference profiles**, **physical-device support**, and **third-party application VR support**.

## Bundled VirtualVR-Py device profiles

| Profile ID | Reference target | Profile type | Physical connection |
|---|---|---|---|
| `generic` | Generic XR device | Simulation reference | Not implemented |
| `quest2` | Meta Quest 2 | Simulation reference | Not implemented |
| `quest3` | Meta Quest 3 | Simulation reference | Not implemented |
| `visionpro` | Apple Vision Pro / visionOS | Simulation reference | Not implemented |

These profiles are descriptive identifiers loaded by the Python SDK. They do not identify a real device to Windows, install vendor software, provide tracking, or emulate a vendor runtime. visionOS is Apple's operating system/platform; Apple Vision Pro is the headset.

## Third-party applications with their own VR support

The applications below have existing VR support paths independent of VirtualVR-Py:

| Application | Existing VR support path | VirtualVR-Py 1.0.0 status |
|---|---|---|
| Minecraft: Java Edition | Community [Vivecraft](https://www.vivecraft.org/) mod with a supported headset/runtime | Not integrated or verified |
| Roblox (Windows PC) | Roblox PC VR mode with supported headset and configured runtime | Not integrated or verified |
| VRChat (PC) | Native VR mode through supported headsets/runtimes; OSC is an auxiliary interface | Not integrated or verified |
| Unity / Unreal OpenXR projects | OpenXR app with a functioning runtime and compatible hardware | Not integrated or verified |

## OpenXR

VirtualVR-Py 1.0.0 can discover selected OpenXR runtime manifest metadata on supported Windows/Linux configurations. It does not implement an OpenXR runtime or expose its simulated device state to external applications.

A manifest being present is not proof that the runtime can initialize, a device is connected, or a game is compatible.

## Verification policy

A VirtualVR-Py integration will only be marked **Verified** after a reproducible test records:
- VirtualVR-Py version and commit.
- Operating system and architecture.
- Application/game version.
- Runtime and runtime version.
- Physical device (if required).
- Exact test procedure and result.

A game's own VR support is not evidence that VirtualVR-Py supports it.

## References

- [Roblox Support: Setting up VR](https://en.help.roblox.com/hc/en-us/articles/208260046-Setting-up-VR-for-Roblox)
- [Vivecraft FAQ](https://www.vivecraft.org/faq/)
- [VRChat system requirements](https://help.vrchat.com/hc/en-us/articles/1500002378722-System-Requirements)
- [VRChat controls and supported headset paths](https://docs.vrchat.com/docs/controls)
