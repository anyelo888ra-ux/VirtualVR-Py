from virtualvr import VirtualVR, Vector3


def test_lifecycle_events_are_emitted_once():
    vr = VirtualVR()
    events = []
    vr.on_connect(lambda app: events.append(("connect", app.device)))
    vr.on_disconnect(lambda app: events.append(("disconnect", app.device)))

    vr.start()
    vr.start()
    assert vr.running
    vr.stop()
    vr.stop()

    assert events == [("connect", "generic"), ("disconnect", "generic")]


def test_button_event_and_input_state():
    vr = VirtualVR()
    pressed = []
    vr.on_button("a")(lambda: pressed.append("A"))

    vr.emit_button("a")
    assert pressed == ["A"]
    assert vr.simulator.input.is_pressed("A")

    vr.release_button("A")
    assert not vr.simulator.input.is_pressed("A")


def test_pose_event_receives_updated_pose():
    vr = VirtualVR()
    received = []
    vr.on_pose(lambda pose: received.append(pose))
    pose = vr.set_head_pose(position=Vector3(1, 2, 3))

    assert received == [pose]
    assert pose.position.x == 1
    assert pose.tracked is True


def test_invalid_button_name_is_rejected():
    vr = VirtualVR()
    try:
        vr.emit_button("")
    except ValueError:
        pass
    else:
        raise AssertionError("empty button name should be rejected")


def test_application_exposes_validated_profile_metadata():
    vr = VirtualVR(device="quest3")
    assert vr.device == "quest3"
    assert vr.profile["id"] == "quest3"
    assert vr.profile["profile_type"] == "simulation_reference"


def test_application_rejects_unknown_profile():
    try:
        VirtualVR(device="not-a-real-profile")
    except FileNotFoundError as exc:
        assert "Unknown VirtualVR profile" in str(exc)
    else:
        raise AssertionError("unknown device profiles must be rejected")
