
import re

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizQuestionSet


llm = get_llm()


# DAY 4

def call_llm(prompt_value):
    messages = prompt_value.to_messages()
    system_message = messages[0].content
    user_message = messages[1].content

    return llm.generate(user_message, system_message)


explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful teacher. Explain topics clearly "
        "at the requested learning level: school, college, or professional."
    ),
    ("human", "Explain this topic at {level} level: {topic}")
])

explain_chain = explain_prompt | RunnableLambda(call_llm)


revision_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a study assistant. Create exactly three "
        "short and useful revision points from the explanation."
    ),
    (
        "human",
        "Topic: {topic}\n\nExplanation:\n{explanation}\n\n"
        "Give exactly three revision points."
    )
])

revision_chain = revision_prompt | RunnableLambda(call_llm)


study_chain = (
    RunnablePassthrough.assign(explanation=explain_chain)
    .assign(revision_points=revision_chain)
)


# DAY 5

def clean_json_response(response):
    response = response.strip()

    match = re.search(r"\{.*\}", response, re.DOTALL)

    if not match:
        raise ValueError("The AI did not return a JSON object.")

    return match.group(0)


def make_flashcards(topic):
    prompt = f"""
Create exactly five useful flashcards about {topic}.

Return only valid JSON in this format:

{{
    "topic": "{topic}",
    "flashcards": [
        {{
            "question": "What is a neural network?",
            "answer": "A computing model inspired by the human brain."
        }}
    ]
}}

Requirements:
- Exactly five flashcards.
- Each flashcard must have a question and answer.
- Return JSON only.
"""

    response = llm.generate(
        prompt,
        "You are an educational flashcard generator. Return valid JSON only."
    )

    cleaned_response = clean_json_response(response)

    return FlashcardSet.model_validate_json(cleaned_response)


def make_quiz(topic):
    prompt = f"""
Create exactly three multiple-choice questions about {topic}.

Each question must have exactly four options.

correct_index must be:
0 = first option
1 = second option
2 = third option
3 = fourth option

Return only valid JSON in this format:

{{
    "questions": [
        {{
            "question": "What is a neural network?",
            "options": [
                "A computing model",
                "An operating system",
                "A database",
                "A programming language"
            ],
            "correct_index": 0
        }}
    ]
}}

Requirements:
- Exactly three questions.
- Exactly four options per question.
- Only one correct answer per question.
- correct_index must be between 0 and 3.
- Return JSON only.
"""

    response = llm.generate(
        prompt,
        "You are a quiz generator. Return valid JSON only."
    )

    cleaned_response = clean_json_response(response)

    return QuizQuestionSet.model_validate_json(cleaned_response)


# DAY 6

def summarize_text(text):
    prompt = f"""
Summarize the following document.

Include:
1. Main topic
2. Important points
3. Key takeaways

Use only the information in the document.
Do not add unsupported facts.

Document:
{text}
"""

    return llm.generate(
        prompt,
        "You are a helpful document summarization assistant."
    )


# DAY 8

def summarise_chain(documents):
    if not documents:
        return "No documents found to summarize."

    content = "\n\n".join(
        document.page_content for document in documents
    )

    prompt = f"""
Summarize the following study notes.

Include:
1. Main topic
2. Important concepts
3. Key points
4. Final takeaways

Use only the information provided.
Do not invent facts.
Avoid unnecessary repetition.

STUDY NOTES:
{content[:6000]}
"""

    return llm.generate(
        prompt,
        "You are an accurate study notes summarization assistant."
    )
