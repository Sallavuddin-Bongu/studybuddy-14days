# Day 11 – RAG (Retrieval-Augmented Generation)

## 🎯 Objective

Build a Retrieval-Augmented Generation (RAG) system that answers questions using personal study notes and provides source information.

## 🛠️ Technologies Used

- Python
- LangChain
- ChromaDB
- Sentence Transformers
- Ollama (Qwen 2.5 1.5B)
- Streamlit

## 📚 Implementation

Created `studybuddy/rag.py` with a `rag_chain()` function.

The RAG workflow:

1. Accept a student's question.
2. Retrieve relevant document chunks from ChromaDB.
3. Build a context using the retrieved passages.
4. Send the context and question to the Ollama LLM.
5. Generate an answer using only the retrieved context.
6. Return source filenames and page numbers.

## 🧪 Testing – Seven Questions

### Five answerable questions

| Question | Result |
|---|---|
| What is Artificial Intelligence? | Answer generated |
| What is Machine Learning? | Answer generated |
| What is Deep Learning? | Answer generated |
| What are Large Language Models? | Answer generated |
| What are the applications of Artificial Intelligence? | Answer generated |

### Two unanswerable questions

| Question | Result |
|---|---|
| What is the capital of France? | I don't know. |
| Who won the 2022 FIFA World Cup? | I don't know. |

All seven tests produced the expected answer behaviour.

## 📄 Source Verification

Retrieved source information included:

- `data\ai_notes.txt` – Page N/A
- `data\pdfs\sample.pdf` – Page 1

The application displays retrieved sources inside an expandable **View Sources** section.

## 🖥️ Streamlit Integration

Added a new **Ask My Notes** mode to the StudyBuddy application.

Features:
- Ask questions based on study notes.
- Retrieve relevant information from ChromaDB.
- Generate context-based answers.
- Display source filenames and page numbers.
- Respond with "I don't know." when the answer is not supported by the context.

## 💡 Key Learnings

- Understood Retrieval-Augmented Generation (RAG).
- Connected vector database retrieval with an LLM.
- Learned how to provide source information with generated answers.
- Implemented basic protection against unsupported answers.
- Integrated RAG into a Streamlit application.

## ✅ Day 11 Status

Completed StudyBuddy v0.2 – Ask My Notes.

**Build • Learn • Grow 🚀**