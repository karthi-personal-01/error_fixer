import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from openai import APIError
from langchain_core.messages import HumanMessage, SystemMessage


OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"


def explain_error(error_text: str) -> str:
    """Send an error message to OpenRouter and return the model's explanation."""
    load_dotenv()

    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key or api_key == "your_openrouter_api_key_here":
        raise RuntimeError(
            "OPENROUTER_API_KEY is missing. Copy .env.example to .env "
            "and add your OpenRouter API key."
        )

    model = os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini")
    chat = ChatOpenAI(
        model=model,
        api_key=api_key,
        base_url=OPENROUTER_BASE_URL,
        temperature=0.2,
    )

    messages = [
        SystemMessage(
            content=(
                "Explain the programming error in plain language. Identify the "
                "likely cause and suggest a safe next step. Do not claim to have "
                "inspected or changed the user's project."
            )
        ),
        HumanMessage(content=error_text),
    ]

    try:
        response = chat.invoke(messages)
    except APIError as exc:
        raise RuntimeError(f"The OpenRouter request failed: {exc}") from exc

    if not isinstance(response.content, str):
        raise RuntimeError("The LLM returned a response in an unexpected format.")
    return response.content
