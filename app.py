from studybuddy.rag import rag_chain
import streamlit as st

from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain,
    llm
)

from studybuddy.loaders import load_all


st.set_page_config(
    page_title="StudyBuddy AI",
    page_icon="📚",
    layout="wide"
)


# ---------- CACHED FUNCTIONS ----------

@st.cache_data(show_spinner=False, ttl=3600)
def cached_explanation(topic):
    return study_chain.invoke({
        "topic": topic,
        "level": "college"
    })


@st.cache_data(show_spinner=False, ttl=3600)
def cached_flashcards(topic):
    return make_flashcards(topic)


@st.cache_data(show_spinner=False, ttl=3600)
def cached_chat_response(prompt, system_message):
    return llm.generate(prompt, system_message)


# ---------- PAGE HEADER ----------

st.title("📚 StudyBuddy – AI Learning Assistant")
st.write("Your personal AI-powered study companion.")


# ---------- PERSONAS ----------

personas = {
    "Patient Teacher": (
        "You are a patient teacher. "
        "Explain everything step by step using simple words."
    ),
    "Strict Examiner": (
        "You are a strict examiner. "
        "Ask challenging questions and give precise answers."
    ),
    "Cricket Friend": (
        "You are a friendly cricket fan. "
        "Explain concepts using cricket examples."
    )
}


# ---------- CHAT HISTORY ----------

if "messages" not in st.session_state:
    st.session_state.messages = []


# ---------- SIDEBAR ----------

# Day 8 - Summarise Notes

if st.sidebar.button("📚 Summarise my notes", use_container_width=True):
    try:
        with st.spinner("Loading and summarising your notes..."):
            documents = load_all("data")
            summary = summarise_chain(documents)

        st.subheader("📚 Your Notes Summary")
        st.write(f"Documents loaded: {len(documents)}")
        st.write(summary)

    except Exception as e:
        st.error(f"Summarization failed: {e}")
persona = st.sidebar.selectbox(
    "Choose AI Personality",
    list(personas.keys())
)

topic = st.sidebar.text_input("Enter a topic")
# Day 11 - Ask My Notes
mode = st.sidebar.radio(
    "Choose Study Mode",
    ["Study Chat", "Ask My Notes"]
)

if mode == "Ask My Notes":
    st.subheader("Ask My Notes")
    st.write("Ask questions based on your uploaded study notes.")

    question = st.text_input("Enter your question")

    if st.button("Find Answer"):
        if question.strip():
            try:
                with st.spinner("Searching your notes..."):
                    result = rag_chain(question.strip())

                st.subheader("Answer")
                st.write(result["answer"])

                with st.expander("View Sources"):
                    for source in result["sources"]:
                        st.write(
                            f"File: {source['source']} | "
                            f"Page: {source['page']}"
                        )

            except Exception as e:
                st.error(f"RAG failed: {e}")

    st.stop()


# ---------- EXPLAIN BUTTON ----------

if st.sidebar.button("Explain", use_container_width=True):

    if topic.strip():

        try:
            with st.spinner("Generating explanation..."):
                result = cached_explanation(topic.strip())

            st.subheader("📖 Explanation")
            st.write(result["explanation"])

            st.subheader("📝 Revision Points")
            st.write(result["revision_points"])

        except Exception as e:
            st.error(f"Explanation failed: {e}")

    else:
        st.sidebar.warning("Please enter a topic.")


# ---------- FLASHCARDS BUTTON ----------

if st.sidebar.button("Flashcards", use_container_width=True):

    if topic.strip():

        try:
            with st.spinner("Creating flashcards..."):
                flashcard_set = cached_flashcards(topic.strip())

            st.subheader("🎴 Your Flashcards")

            for index, card in enumerate(
                flashcard_set.flashcards,
                start=1
            ):
                with st.expander(
                    f"Flashcard {index}: {card.question}"
                ):
                    st.write(card.answer)

        except Exception as e:
            st.error(f"Flashcard generation failed: {e}")

    else:
        st.sidebar.warning("Please enter a topic.")


# ---------- CHAT SECTION ----------

st.subheader("💬 Chat with StudyBuddy")


# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input
user_input = st.chat_input(
    "Ask me anything about your studies..."
)


if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Build conversation history
    history = "\n".join(
        f'{message["role"]}: {message["content"]}'
        for message in st.session_state.messages[:-1]
    )

    prompt = f"""
Previous conversation:
{history}

Student's question:
{user_input}

Answer using the conversation context.
Keep the answer clear and concise.
"""


    # Generate response
    try:

        with st.spinner("StudyBuddy is thinking..."):

            response = cached_chat_response(
                prompt,
                personas[persona]
            )

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

    except Exception as e:

        st.error(f"Chat failed: {e}")

    st.rerun()
