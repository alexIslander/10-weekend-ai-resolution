import json

from barefoot_python.main import build_startup_payload


def test_build_startup_payload_returns_expected_defaults() -> None:
    payload = build_startup_payload()

    assert payload == {
        "app_name": "barefoot-python",
        "environment": "development",
        "debug": False,
        "log_level": "INFO",
    }
    assert json.dumps(payload)
