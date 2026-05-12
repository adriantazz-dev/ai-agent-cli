from agent_cli.agents.orchestrator import GENERAL_AGENT, choose_agent


def test_choose_agent_returns_general_agent() -> None:
    assert choose_agent("Explain pytest fixtures simply") == GENERAL_AGENT
