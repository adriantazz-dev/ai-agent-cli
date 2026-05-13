import typer

from agent_cli.agents.general_agent import answer_question
from agent_cli.agents.orchestrator import GENERAL_AGENT, choose_agent
from agent_cli.config import load_settings
from agent_cli.console import show_answer, show_error
from agent_cli.openai_client import create_openai_client


app = typer.Typer(help="Ask a question through the agent orchestrator.")


@app.callback()
def main() -> None:
    """Agent CLI."""


@app.command()
def ask(question: str) -> None:
    """Ask the agent CLI a question."""
    try:
        settings = load_settings()
        client = create_openai_client(settings.api_key)

        agent_name = choose_agent(question)

        if agent_name == GENERAL_AGENT:
            answer = answer_question(
                client=client,
                model=settings.model,
                user_prompt=question,
            )
            show_answer(answer, model=settings.model)
            return

        raise RuntimeError(f"No handler found for agent: {agent_name}")

    except Exception as error:
        show_error(str(error))
        raise typer.Exit(code=1) from error
