# Changelog

## Unreleased — VisionXR foundations

- Added a native C ABI simulation core with lifecycle, simulated head pose, and button state.
- Added C and C++ native smoke tests and CMake build configuration.
- Added starter C++ RAII, C# P/Invoke, and LuaJIT FFI bindings over the shared ABI.
- Documented VisionXR OpenXR runtime architecture and game adapter verification requirements.
- Clarified that a conformant OpenXR runtime and real game integrations remain unimplemented.

## 1.0.0 - 2026-12-31

- Declared the first 1.0.0 stable API milestone for the local Python simulation SDK.
- Added lifecycle subscriptions: `on_connect` and `on_disconnect`.
- Added pose update subscriptions with `on_pose` and `set_head_pose()`.
- Added validated button event injection and `release_button()`.
- Exposed simulator input state through the high-level SDK facade.
- Ensured repeated start/stop calls do not duplicate lifecycle events.
- Expanded documentation for device profiles, operating-system scope, OpenXR limitations, and existing VR application paths.
- Clarified that Quest 2, Quest 3, and Vision Pro/visionOS are simulation-reference profiles, not hardware integrations.
- Added automated tests for lifecycle, input, pose events, invalid input, and release-update logic.
- Added GitHub stable-release checking, exact-version PyPI installation, automatic pre-launch update/restart, and enable/disable controls.
- Added `virtualvr profiles validate` and `virtualvr openxr validate` commands.
- Added OpenXR manifest field validation and runtime-library path checks.
- Kept native OpenXR runtime, C/C++/C#/Lua bindings, physical tracking, and game integration explicitly out of scope for this release.

## 0.2.1 - 2026-12-31

- Fixed the package and CLI version mismatch.
- Added read-only OpenXR active-runtime manifest discovery for Windows and Linux.
- Added `virtualvr openxr status` and expanded `virtualvr doctor` diagnostics.
- Updated the README and game compatibility guide with existing VR paths and explicit VirtualVR-Py integration status.
- Modernized SPDX license metadata in `pyproject.toml`.

## 0.2.0

- Added OS-aware edition selection and saved edition preferences.
- Added bundled descriptive device profile data.
- Added package build configuration, contribution templates, and CI packaging workflow.

## 0.1.0

- Initial public project scaffold.
- Added Python simulation API for headset pose and controller state.
- Added device profiles, CLI, basic debugger window, and tests.
- Native OpenXR runtime was not implemented.
