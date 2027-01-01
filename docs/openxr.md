# OpenXR integration status

The current release is a local simulation SDK only. It does **not** implement or register a system-wide OpenXR runtime and cannot make arbitrary commercial games detect a headset.

A real OpenXR runtime requires a conformant native implementation, runtime manifest, graphics/input integration, and hardware/runtime validation. The `virtualvr/runtime/native` directory is reserved for that future work. Until implemented and tested, report OpenXR support as **not available**.
