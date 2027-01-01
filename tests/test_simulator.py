from virtualvr import VirtualVR

def test_simulator_lifecycle():
    vr = VirtualVR()
    assert not vr.running
    vr.start()
    assert vr.running
    vr.stop()
    assert not vr.running

def test_button_callback():
    vr = VirtualVR()
    calls = []
    vr.on_button("A")(lambda: calls.append("pressed"))
    vr.emit_button("A")
    assert calls == ["pressed"]

def test_pose_starts_untracked():
    vr = VirtualVR()
    assert vr.headset.get_pose().tracked is False
