"""Minimal chat completion against an Azure OpenAI / Azure AI Foundry deployment.

Run:  python src/openai_chat.py
      python src/openai_chat.py "Your question here"
"""

import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(dotenv_path=Path(__file__).resolve().parent.parent / ".env")

DEPLOYMENT_NAME = os.getenv("OPENAI_DEPLOYMENT_NAME", "gpt-4o-mini")


def ask(question):
    api_key = os.getenv("AI_SERVICE_KEY")
    endpoint = os.getenv("AI_SERVICE_ENDPOINT")

    if not api_key or not endpoint:
        print("Missing AI_SERVICE_KEY / AI_SERVICE_ENDPOINT. Copy .env.example to .env and fill them in.")
        return

    # The Foundry endpoint ends in /responses; the OpenAI client wants the base URL.
    base_url = endpoint.removesuffix("/responses")
    client = OpenAI(api_key=api_key, base_url=base_url)

    response = client.chat.completions.create(
        model=DEPLOYMENT_NAME,
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": question},
        ],
    )
    print(response.choices[0].message.content)


if __name__ == "__main__":
    question = " ".join(sys.argv[1:]) or "Where is Milan?"
    ask(question)
