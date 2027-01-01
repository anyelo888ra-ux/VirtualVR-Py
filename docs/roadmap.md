# VirtualVR-Py / VisionXR implementation roadmap

VirtualVR-Py remains the Python SDK and developer toolkit. **VisionXR** is the native runtime project name. The completed native code currently implements a small cross-language simulation core; it is not yet an OpenXR runtime.

## Milestone status

| Milestone | Status | Delivered / remaining |
|---|---|---|
| 0.4.0 — Native Core C/C++ | **Core foundation implemented** | C ABI, lifecycle, simulated head pose, button state, CMake build, C and C++ smoke tests. Python extension and production hardening remain. |
| 0.5.0 — SDK C, C++, C# and Lua | **Starter SDKs implemented** | C header, C++ RAII wrapper, C# P/Invoke starter, LuaJIT FFI starter. Full API parity, packaging, examples and cross-platform CI remain. |
| VisionXR OpenXR runtime | **Session model foundation implemented** | Native lifecycle/frame-order model and tests added. Still no OpenXR loader entry points, graphics swapchains, frame submission, tracking, actions, manifest/install lifecycle or conformance. |
| Real game integration | **Registry and CLI foundation implemented** | Declarative target registry, requirements, validation, and `virtualvr games` commands added. No game adapter is shipped or verified. |

## Native Core 0.4.0

The current ABI is in `native/include/visionxr_core.h` and implementation in
`native/src/visionxr_core.c`. It provides:
- context allocation and destruction;
- start/stop lifecycle;
- a simulated head-pose value;
- a 64-button state bitset;
- ABI version reporting.

Build and test:

```sh
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

This core stores simulation state only. It does not access a headset, renderer, tracking sensor, or OpenXR loader.

## SDK 0.5.0

- **C:** direct use of the stable C ABI header.
- **C++:** small RAII wrapper around the C context.
- **C#:** starter P/Invoke binding.
- **Lua:** starter LuaJIT FFI module.
- **Python:** existing pure-Python SDK remains available; a compiled binding to the native core is still pending.

The bindings are initial interoperability layers, not fully feature-equivalent SDK releases. A future binding generator may generate glue code; it will not translate arbitrary Python source into equivalent programs in other languages.

## VisionXR OpenXR runtime

A separate runtime implementation is required. It must implement the official Khronos OpenXR loader/runtime contract, session state machine, graphics binding, swapchains, frame timing and submission, spaces, views, tracking, actions, events, and supported extensions. It must pass applicable conformance tests before being described as a functioning runtime.

The Generic profile will target device-agnostic OpenXR development. Quest 2, Quest 3, and Vision Pro remain simulation/reference profiles until there are real, supported device paths. A profile must never be used to impersonate a physical device.

## Real game integration

Potential future test targets include Minecraft Java with Vivecraft, Roblox PC VR, VRChat PC, and Unity/Unreal OpenXR applications. No compatibility is claimed today. Each adapter must be opt-in, non-invasive, respect application security, and publish reproducible test evidence before a title can be marked verified.

## Quality gates

1. Native builds and ABI tests pass on supported Windows, Linux, and macOS toolchains.
2. Language bindings have lifecycle, pose, and input parity tests.
3. OpenXR runtime passes applicable Khronos conformance tests on target platforms.
4. Device paths are tested with actual supported hardware.
5. Game compatibility reports include exact versions, runtime, hardware, steps, and results.
6. Installers never change the active system runtime or install drivers without explicit user consent.
