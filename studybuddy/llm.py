
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv(override=True)

def get_llm(system_message, temperature=0.7):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            base_url="https://generativelanguage.googleapis.com",
            api_version="v1beta"
        )
    )

    return client, system_message, temperature
