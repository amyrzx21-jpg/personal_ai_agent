import os

from openai import OpenAI
from dotenv import load_dotenv

# load_dotenv()
from pathlib import Path
load_dotenv(Path(__file__).resolve().parents[2]/".env",override=True)


api_key = os.getenv("OPENAI_API_KEY")
base_url = os.getenv("OPENAI_BASE_URL")

if not api_key:
    raise ValueError("OPENAI_API_KEY is missing in .env")

client_options = {"api_key": api_key }

if base_url:
    client_options["base_url"] = base_url

client= OpenAI(**client_options)

def get_response(message, history=None):
    if history is None:
        history = []

    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "openai/gpt-oss-20b"),
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are Personal Chief of Staff, "
                        "a helpful personal AI assistant."
                    )
                },
                *history,
                {
                    "role": "user",
                    "content": message
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"LLM Error: {e}")
        return None