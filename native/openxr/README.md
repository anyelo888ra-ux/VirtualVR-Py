# VisionXR OpenXR runtime development model

This directory contains a native **session lifecycle model** to test state
transitions and frame-call ordering while the actual OpenXR runtime is being
developed.

It is deliberately not an OpenXR loader/runtime implementation: it exports no
`xr* ` entry points, does not use Khronos headers, does not create graphics
swapchains, and must not be registered as an active runtime. Its frame calls
model the required ordering only; they do not wait for a GPU or submit frames.

The next implementation stage must use the official Khronos OpenXR headers and
loader/runtime interface, then add platform graphics bindings, swapchain
ownership, real frame timing, tracking, actions, events, and conformance tests.
