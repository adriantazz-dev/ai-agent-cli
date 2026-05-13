from typer.testing import CliRunner

from agent_cli.main import app


runner = CliRunner()


def test_ask_command_reports_missing_api_key(monkeypatch) -> None:
    monkeypatch.setattr("agent_cli.config.load_dotenv", lambda: False)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)

    result = runner.invoke(app, ["ask", "Explain pytest fixtures simply"])

    assert result.exit_code == 1
    assert "OPENAI_API_KEY is missing." in result.output


def test_ask_command_prints_model(monkeypatch) -> None:
    monkeypatch.setenv("OPENAI_API_KEY", "test-key")
    monkeypatch.setenv("OPENAI_MODEL", "test-model")
    monkeypatch.setattr("agent_cli.main.create_openai_client", lambda api_key: object())
    monkeypatch.setattr(
        "agent_cli.main.answer_question", lambda **kwargs: "Test answer"
    )

    result = runner.invoke(app, ["ask", "Explain pytest fixtures simply"])

    assert result.exit_code == 0
    assert "Test answer" in result.output
    assert "Model: test-model" in result.output
