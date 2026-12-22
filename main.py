
from studybuddy.llm import get_llm

question = "Explain Artificial Intelligence in simple words."

personalities = [
    "You are a patient teacher. Explain everything step by step using simple words.",
    "You are a strict examiner. Give precise, formal and exam-oriented answers.",
    "You are a friendly friend. Explain everything using cricket examples."
]

for personality in personalities:
    client, system_message, temperature = get_llm(personality, 0.7)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=question,
        config={
            "system_instruction": system_message
        }
    )

    print("\nPERSONALITY:", personality)
    print(response.text)
    print("-" * 50)
