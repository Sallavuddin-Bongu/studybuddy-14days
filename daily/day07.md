# Day 7 – Build StudyBuddy Streamlit UI

## Objective
Build an interactive web application for StudyBuddy using Streamlit and connect the existing AI features.

## Features Implemented

1. **Interactive Chat**
   - Chat with StudyBuddy.
   - Maintain conversation history using Streamlit session state.

2. **AI Personalities**
   - Patient Teacher
   - Strict Examiner
   - Cricket Friend

3. **AI Topic Explanation**
   - Enter a topic.
   - Generate an explanation using the existing LangChain study chain.
   - Display revision points.

4. **Flashcard Generation**
   - Generate flashcards for a selected topic.
   - Display each flashcard inside an expandable section.

5. **Performance Optimization**
   - Used Ollama with Qwen 2.5 1.5B.
   - Reduced output token limits.
   - Added Streamlit caching to avoid repeated LLM calls for identical requests.

6. **Chat Management**
   - Added a Clear Chat button.

## Technical Stack

- Python
- Streamlit
- LangChain
- Ollama
- Qwen 2.5 1.5B
- Pydantic

## Challenges Faced

- Streamlit was initially installed in the wrong Python environment.
- Fixed missing package dependencies.
- Groq returned a 403 access error, so continued using Ollama.
- Optimized the Ollama configuration to reduce response time.
- Implemented caching to avoid unnecessary repeated API/model calls.

## What I Learned

- Building interactive applications using Streamlit.
- Connecting an LLM to a web interface.
- Managing chat history with session state.
- Using caching to improve application performance.
- Integrating existing AI chains into a web application.

## Outcome

Successfully developed a Streamlit-based interface for StudyBuddy with AI-powered explanations, flashcards, and interactive chat.

**Project:** [StudyBuddy – GitHub](https://github.com/Sallavuddin-Bongu/studybuddy-14days)