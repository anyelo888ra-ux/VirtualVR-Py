# Game integration adapter contract

Game adapters are optional integration layers. They must not pretend that a
simulated profile is a connected headset and must not bypass anti-cheat or
application security checks.

## Adapter lifecycle

An adapter should expose:
- a stable adapter ID and supported application/version range;
- explicit capability requirements (OpenXR runtime, controllers, tracking);
- a non-invasive detection result;
- a user-visible enable/disable state;
- structured diagnostics and reproducible test metadata.

## Current adapter status

No game adapter is currently shipped as a working integration. Minecraft Java
(Vivecraft), Roblox PC VR, VRChat PC, Unity OpenXR, and Unreal OpenXR remain
targets for future testing. VRChat OSC, where used, is auxiliary avatar/control
messaging and is not a headset runtime.

## Verification record template

Before a game can be marked verified, record:
- VirtualVR-Py / VisionXR build and commit;
- OS and architecture;
- game and adapter version;
- active OpenXR runtime and graphics backend;
- headset/controllers actually used;
- exact test procedure and pass/fail result;
- known limitations and logs.

Use `experimental` until this evidence exists.


## Repository integration registry

The project now exposes a declarative registry for future targets and a CLI to
inspect it without probing or modifying installed games:

```bash
virtualvr games list
virtualvr games inspect minecraft-java-vivecraft
virtualvr games validate
```

Registry entries are marked `planned`. They describe requirements and known
boundaries only; they do not install mods, inject into processes, change game
settings, or claim compatibility. Each future adapter must be implemented and
tested independently against a supported runtime and actual hardware.
