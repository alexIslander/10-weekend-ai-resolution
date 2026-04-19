from barefoot_python.config import AppSettings


def test_settings_defaults() -> None:
    settings = AppSettings()

    assert settings.app_name == "barefoot-python"
    assert settings.environment == "development"
    assert settings.debug is False
    assert settings.log_level == "INFO"


def test_settings_read_environment_overrides(monkeypatch) -> None:
    monkeypatch.setenv("BAREFOOT_ENVIRONMENT", "production")
    monkeypatch.setenv("BAREFOOT_DEBUG", "true")

    settings = AppSettings()

    assert settings.environment == "production"
    assert settings.debug is True
