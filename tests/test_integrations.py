from virtualvr.integrations import get_integration, list_integrations, validate_registry


def test_registry_is_valid_and_has_unique_targets():
    assert validate_registry() == []
    items = list_integrations()
    ids = [item["id"] for item in items]
    assert len(ids) == len(set(ids))
    assert len(items) >= 5


def test_registry_does_not_claim_unverified_game_support():
    for item in list_integrations():
        assert item["status"] == "planned"
        assert "No VirtualVR-Py" in item["notes"] or "Target for developer testing" in item["notes"]


def test_get_integration_returns_copy():
    item = get_integration("vrchat-pc")
    item["status"] = "verified"
    assert get_integration("vrchat-pc")["status"] == "planned"


def test_unknown_integration_raises_key_error():
    try:
        get_integration("not-a-real-game")
    except KeyError as exc:
        assert "Unknown integration" in str(exc)
    else:
        raise AssertionError("Unknown integration should raise KeyError")
