# VisionXR runtime architecture

VisionXR is the planned native XR runtime project name. The native core currently
provides a tested, language-neutral **simulation ABI**, not an OpenXR runtime.

## Runtime boundary

A conformant runtime needs substantially more than a manifest or a device profile:
OpenXR loader-facing exported entry points, instance/system discovery, session
state transitions, graphics binding and swapchain image ownership, frame timing
and submission, view configuration, spaces and tracking, action/input handling,
events, extensions, and conformance testing.

The current repository does not implement those facilities. Do not register
the simulation library as an active OpenXR runtime and do not advertise it to
games as a headset runtime.

## Planned layers

1. **VisionXR Core:** native C ABI for common lifecycle, pose, and input data.
2. **VisionXR OpenXR Runtime:** separate loader-facing implementation using the
   official OpenXR headers and specifications.
3. **Device simulation:** generic, Quest 2, Quest 3, and Vision Pro reference
   profiles for local development. These profiles are not hardware identities.
4. **Language SDKs:** C, C++, C#, Lua, and Python bindings to shared core APIs.
5. **Game adapters:** opt-in integrations layered above OpenXR where supported.

## Safety and compatibility requirements

- Never spoof a physical vendor/device identity or bypass application security.
- Never modify the active system runtime without explicit user consent.
- Keep simulation-only mode available when no runtime is installed.
- Publish per-application test evidence before marking a game compatible.
- A runtime release must pass applicable Khronos OpenXR conformance tests and
  real hardware/application validation before being described as production-ready.

## Current status

The C ABI and basic C/C++/C#/Lua starter interfaces are implemented for
simulation lifecycle and state. The OpenXR runtime, graphics backend, physical
tracking, hardware bridge, and game integrations remain future work.
