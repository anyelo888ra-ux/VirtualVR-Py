# OpenXR integration

## Available in 1.0.0

VirtualVR-Py can perform **read-only discovery** of an OpenXR runtime manifest already selected on the computer:

```bash
virtualvr openxr status
virtualvr doctor
```

On Windows it reads the Khronos OpenXR active-runtime registry value. On Linux it checks the `XR_RUNTIME_JSON` override and standard active-runtime manifest locations. It reports manifest metadata, validates required runtime fields, and checks whether an absolute runtime library path exists. The validation command exits with a non-zero status if the manifest is missing or invalid.

These checks do not load the runtime library, switch the active runtime, edit the registry, install drivers, or require administrator privileges. A structurally valid manifest is not proof that the runtime can initialize, submit frames, or pass OpenXR conformance.

## Runtime development foundation

The native tree now includes `native/openxr/visionxr_session.c`, a tested session lifecycle and frame-order model. It checks legal transitions and wait/begin/end ordering for development. This is **not** an OpenXR runtime: it exports no loader-facing `xr*` functions, does not use the Khronos loader ABI, and does not create graphics swapchains or submit frames. See [the session model notes](../native/openxr/README.md).

## Not implemented

VirtualVR-Py does **not** implement or register its own OpenXR runtime. It cannot expose the simulated headset/controllers to arbitrary OpenXR games or applications. The Python simulator remains a local SDK for application development and testing.

A real runtime must implement the native API, manage device/session lifecycle, provide tracking and input, submit frames, ship a valid runtime manifest, and undergo compatibility/conformance testing. See the [Khronos OpenXR overview](https://www.khronos.org/openxr/) and [loader/runtime architecture](https://registry.khronos.org/OpenXR/specs/1.1/loader.html).

## Roadmap

1. Native C/C++ runtime skeleton using official Khronos headers and loader interfaces.
2. Runtime manifest and registration workflow with explicit user consent and rollback.
3. Graphics, swapchain, pose, input, and session implementation.
4. Runtime validation and tests on supported hardware before claiming game compatibility.

Until those steps are complete, report native VirtualVR OpenXR runtime support as **not implemented**.
