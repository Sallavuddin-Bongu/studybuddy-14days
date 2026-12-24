
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough

from studybuddy.llm import get_llm

llm = get_llm()


def call_llm(prompt_value):
    messages = prompt_value.to_messages()

    system_message = messages[0].content
    user_message = messages[1].content

    return llm.generate(
        user_message,
        system_message
    )


# Chain 1: Explain a topic

explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful teacher. Explain topics clearly "
        "at the requested learning level: school, college, or professional."
    ),
    (
        "human",
        "Explain this topic at {level} level: {topic}"
    )
])

explain_chain = explain_prompt | RunnableLambda(call_llm)


# Chain 2: Convert the explanation into revision points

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


# Two-step study workflow

study_chain = (
    RunnablePassthrough.assign(
        explanation=explain_chain
    )
    .assign(
        revision_points=revision_chain
    )
)
