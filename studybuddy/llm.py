
import os
import json
import urllib.request
from dotenv import load_dotenv
from groq import Groq

load_dotenv(override=True)


class LLM:
    def __init__(self, provider, model):
        self.provider = provider
        self.model = model

        if provider == "groq":
            self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate(self, prompt, system_message="You are a helpful teacher."):
        if self.provider == "groq":
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ]
            )
            return response.choices[0].message.content

        if self.provider == "ollama":
            data = json.dumps({
                "model": self.model,
                "stream": False,
                "options": {
                    "temperature": 0.2,
                    "num_predict":250,
                    "num_ctx": 2048,
                    "num_thread": 8
                },
                "messages": [
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ]
            }).encode("utf-8")

            request = urllib.request.Request(
                "http://localhost:11434/api/chat",
                data=data,
                headers={"Content-Type": "application/json"}
            )

            with urllib.request.urlopen(request, timeout=180) as response:
                result = json.loads(response.read().decode("utf-8"))

            return result["message"]["content"]


def get_llm(provider=None, model=None):
    provider = provider or os.getenv("LLM_PROVIDER", "groq")

    if provider == "groq":
        if not os.getenv("GROQ_API_KEY"):
            raise ValueError("GROQ_API_KEY is missing.")

        model = model or "openai/gpt-oss-120b"

    elif provider == "ollama":
        model = model or os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")

    else:
        raise ValueError("Unsupported LLM provider. Use groq or ollama.")

    return LLM(provider, model)
