# VisionXR language SDKs

All language bindings in this directory call the same native C ABI in
`native/include/visionxr_core.h`. The current ABI is a small **local
simulation core**: lifecycle state, a head pose value, and a 64-bit button
state. It does not create an OpenXR session, render frames, access physical
tracking, or connect to a headset.

## Build the native library

```sh
cmake -S native -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --config Release
ctest --test-dir build/native --output-on-failure
```

## Bindings

- C: use `native/include/visionxr_core.h` directly.
- C++: include `sdk/cpp/visionxr.hpp` and link `visionxr_core`.
- C#: add `sdk/csharp/VisionXR.cs` to a project and ensure the native shared library is discoverable at runtime.
- Lua: LuaJIT FFI is required; see `sdk/lua/visionxr.lua`.

The C# and Lua files are starter bindings. They are not packaged NuGet or LuaRocks releases yet. Python continues to use the existing pure-Python simulator; a compiled Python extension is a future binding task.
