from openai import OpenAI


def create_openai_client(api_key: str) -> OpenAI:
    return OpenAI(api_key=api_key)


def ask_model(client: OpenAI, model: str, system_prompt: str, user_prompt: str) -> str:
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": system_prompt,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ],
    )

    answer = response.output_text.strip()
    if not answer:
        raise RuntimeError("The model returned an empty response.")

    return answer
