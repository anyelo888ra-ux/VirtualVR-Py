# VirtualVR-Py 1.0.0 architecture and compatibility roadmap

VirtualVR-Py 1.0.0 consolidates the local Python simulator, device-reference profiles, CLI diagnostics, and release updater into a stable first milestone. The following implementation stages remain tracked inside the 1.x development plan; they are not represented as completed features.

## Milestone status

| Original milestone | Scope | 1.0.0 status |
|---|---|---|
| 0.2.2 — Setup and Python SDK | Guided setup, OS detection, profile validation, stable Python event/input/pose API | Core Python setup and SDK improvements included; setup still does not install drivers or system runtimes |
| 0.3.0 — OpenXR Tools | Runtime discovery, manifest validation, diagnostics, experimental native integration | Read-only discovery, manifest validation, and diagnostics included; native runtime integration not implemented |
| 0.4.0 — Native Core | Shared C/C++ core, stable C ABI, Python native extension | Not implemented |
| 0.5.0 — Multilanguage SDK | C, C++, C#, Lua SDKs, bindings, samples | Not implemented; no arbitrary Python-to-native translator is included |

The 0.x milestone numbers are retained as historical planning labels. They do not imply that 0.2.2–0.5.0 were separately published packages.

## Planned native architecture

The intended long-term design is a language-neutral native core with a documented C ABI. Python, C++, C#, and Lua should bind to the same data model and lifecycle rather than maintaining incompatible simulators. A future translator may generate bindings or interoperability glue; it must not claim to translate arbitrary Python programs into equivalent C, C++, C#, or Lua.

The native runtime work must use official Khronos OpenXR interfaces and pass runtime conformance and application compatibility testing. A runtime manifest alone is not a working runtime.

## Device profile targets

| Profile | Target | Current status |
|---|---|---|
| `generic` | Generic OpenXR-style development profile | Local simulation only |
| `quest2` | Meta Quest 2 | Reference profile only; no device bridge/runtime |
| `quest3` | Meta Quest 3 | Reference profile only; no device bridge/runtime |
| `visionpro` | Apple Vision Pro / visionOS | Reference profile only; no visionOS runtime or hardware integration |

A generic profile is useful for writing device-agnostic OpenXR application logic, but it does not make the simulator visible to games. Quest 2, Quest 3, and Vision Pro require their own supported hardware/software paths. visionOS is the platform operating system; Apple Vision Pro is the headset.

## Game integration policy

Potential integration targets include Minecraft Java with Vivecraft, Roblox PC VR, VRChat PC, Unity and Unreal OpenXR applications, and other OpenXR titles. These are targets for future adapters and testing, not current VirtualVR-Py compatibility claims.

An application may be listed as **Verified** only after a reproducible test records the VirtualVR-Py build, OS, runtime, application version, hardware, procedure, and result. We will not spoof vendor identity, bypass anti-cheat, or claim compatibility based only on a profile name.

## Release quality gates

Before calling the native runtime and hardware integrations complete:

1. Implement the native session, graphics swapchains, frame submission, tracking, and input paths.
2. Provide a valid runtime manifest and explicit install/uninstall with rollback and user consent.
3. Test on real target hardware and supported OS versions.
4. Pass applicable OpenXR conformance tests.
5. Publish reproducible per-game compatibility reports.
6. Keep simulator-only functionality available when no headset or runtime is installed.
