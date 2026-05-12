import pytest

from agent_cli.config import LAST_FALLBACK_MODEL, Settings, load_settings


def test_settings_defaults_model() -> None:
    settings = Settings(api_key="test-key")

    assert settings.api_key == "test-key"
    assert settings.model == LAST_FALLBACK_MODEL


def test_load_settings_reads_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("agent_cli.config.load_dotenv", lambda: False)
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_MODEL", "test-model")

    settings = load_settings()

    assert settings.api_key == "test-key"
    assert settings.model == "test-model"


def test_load_settings_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("agent_cli.config.load_dotenv", lambda: False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)

    with pytest.raises(RuntimeError, match="OPENAI_API_KEY is missing."):
        load_settings()
