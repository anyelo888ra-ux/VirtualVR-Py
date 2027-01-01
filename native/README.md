# VisionXR Native Core

This directory contains the first VisionXR C ABI implementation for local
simulation state. It is not an OpenXR runtime and does not access physical XR
hardware.

## Build and test

```sh
cmake -S . -B ../build/native -DCMAKE_BUILD_TYPE=Release
cmake --build ../build/native --config Release
ctest --test-dir ../build/native --output-on-failure
```

The C smoke test validates context lifecycle, pose storage, and button state.
The C++ smoke test validates the RAII wrapper.
