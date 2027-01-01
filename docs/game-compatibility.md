# Game compatibility

This page distinguishes games that already have VR support from compatibility with **VirtualVR-Py**.

> **Important:** VirtualVR-Py 0.2.1 is a local Python simulator and does not expose a headset to games. None of the titles below is currently verified to work with a VirtualVR-Py simulated device. The games can use their own supported VR hardware/runtime paths.

## Existing games and VR paths

| Game / application | Existing VR support path | What is required | VirtualVR-Py status |
|---|---|---|---|
| Minecraft: Java Edition | Community VR mod: [Vivecraft](https://www.vivecraft.org/) | Vivecraft plus a supported SteamVR-compatible headset/runtime | Not integrated or tested |
| Roblox (Windows PC) | Roblox PC VR mode | Supported headset and its configured Oculus/SteamVR runtime; Roblox documents Quest Link, Rift, Vive and Index paths | Not integrated or tested |
| VRChat (PC) | Native VR mode through supported headsets / SteamVR | Supported headset and runtime; VRChat also has a separate OSC interface for avatar parameters and chatbox | Not integrated or tested |
| Unity / Unreal OpenXR projects | OpenXR application support | A functioning OpenXR runtime and compatible hardware | Not integrated or tested |

### Important distinctions

- **Minecraft:** this table refers to Java Edition with the community-made Vivecraft mod. Do not confuse it with official Minecraft Bedrock VR support, which was discontinued.
- **Roblox:** a device profile in VirtualVR-Py does not satisfy Roblox's headset/runtime requirements.
- **VRChat OSC:** OSC is an auxiliary control/data interface. It does not emulate a headset or replace SteamVR/OpenXR.
- **SteamVR:** SteamVR is an existing runtime/platform that supports compatible physical VR hardware; VirtualVR-Py is not currently a SteamVR driver.

## Verification policy

We will only change a VirtualVR-Py status to **Verified** after a reproducible test on a named software version, operating system, runtime, and device. A game's own VR support is not evidence that VirtualVR-Py supports it.

## References

- [Roblox Support: Setting up VR](https://en.help.roblox.com/hc/en-us/articles/208260046-Setting-up-VR-for-Roblox)
- [Vivecraft FAQ](https://www.vivecraft.org/faq/)
- [VRChat system requirements](https://help.vrchat.com/hc/en-us/articles/1500002378722-System-Requirements)
- [VRChat controls and supported headset paths](https://docs.vrchat.com/docs/controls)
