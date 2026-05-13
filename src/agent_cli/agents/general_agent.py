from openai import OpenAI

from agent_cli.openai_client import ask_model


SYSTEM_PROMPT = """
You are a helpful general-purpose AI agent.
Answer clearly, directly, and practically.
""".strip()


def answer_question(client: OpenAI, model: str, user_prompt: str) -> str:
    return ask_model(
        client=client,
        model=model,
        system_prompt=SYSTEM_PROMPT,
        user_prompt=user_prompt,
    )
