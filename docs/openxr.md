# OpenXR integration

## What works now

VirtualVR-Py 0.2.1 can perform **read-only discovery** of an OpenXR runtime manifest already selected on the computer:

```bash
virtualvr openxr status
virtualvr doctor
```

On Windows it reads the Khronos OpenXR active-runtime registry value. On Linux it checks the `XR_RUNTIME_JSON` override and standard active-runtime manifest locations. It then reports manifest metadata and whether an absolute runtime library path exists.

This check does not load the runtime library, switch the active runtime, edit the registry, install drivers, or require administrator privileges.

## What does not work yet

VirtualVR-Py does **not** implement or register its own OpenXR runtime. It cannot expose the simulated headset/controllers to arbitrary OpenXR games or applications. The Python simulator remains a local SDK for application development and testing.

OpenXR is an interface between an XR application and a runtime. A real runtime must implement the native API, manage device/session lifecycle, provide tracking and input, submit frames, ship a valid runtime manifest, and undergo compatibility/conformance testing. See the [Khronos OpenXR overview](https://www.khronos.org/openxr/) and [loader/runtime architecture](https://registry.khronos.org/OpenXR/specs/1.1/loader.html).

## Roadmap

1. Native C/C++ runtime skeleton using the official Khronos headers and loader interfaces.
2. Runtime manifest and registration workflow with explicit user consent and rollback.
3. Graphics, swapchain, pose, input, and session implementation.
4. Runtime validation and tests on supported hardware before claiming game compatibility.

Until those steps are complete, report native VirtualVR OpenXR runtime support as **not implemented**.
