
import time
from studybuddy.llm import get_llm

prompts = [
    "Explain Artificial Intelligence in simple words.",
    "Explain the difference between AI, Machine Learning and Deep Learning.",
    "Give three real-world applications of Generative AI."
]

models = [
    ("Groq Large", "groq", "openai/gpt-oss-120b"),
    ("Groq Small", "groq", "openai/gpt-oss-20b"),
    ("Ollama Local", "ollama", "qwen2.5:1.5b")
]

system_message = "You are a patient teacher. Explain clearly using simple words."

for name, provider, model in models:
    print("\n" + "=" * 60)
    print(name, "-", model)
    print("=" * 60)

    llm = get_llm(provider, model)

    for i, prompt in enumerate(prompts, 1):
        print(f"\nPROMPT {i}: {prompt}")

        start = time.perf_counter()

        try:
            answer = llm.generate(prompt, system_message)
            elapsed = time.perf_counter() - start

            print("ANSWER:", answer)
            print(f"TIME: {elapsed:.2f} seconds")

        except Exception as error:
            print("ERROR:", error)
