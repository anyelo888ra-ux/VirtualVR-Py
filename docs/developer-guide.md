# Developer guide

The public entry point is `VirtualVR` from the `virtualvr` package. It currently exposes local simulation state and callback injection.

```python
from virtualvr import VirtualVR

vr = VirtualVR(device="generic")
vr.start()
vr.on_button("A")(lambda: print("A pressed"))
vr.emit_button("A")
print(vr.headset.get_pose())
vr.stop()
```

This does not provide physical tracking, rendering, a virtual camera, a system-wide device, or OpenXR runtime registration. Keep future adapters behind explicit capability checks.
