# 📚 StudyBuddy – AI-Powered Learning Assistant

An AI-powered learning assistant built as part of a 14-Day AI Challenge. StudyBuddy helps students understand concepts, summarize study materials, generate flashcards, create quizzes, and retrieve relevant information from documents.

**Progress: 10/14 Days Completed 🚀**

## 🎯 Project Goal

Build an intelligent learning assistant using Python, LangChain, LLMs, embeddings, and vector databases.

## 📅 14-Day Challenge Progress

| Day | Topic | Status |
|---|---|---|
| Day 01 | AI, ML, DL, GenAI Fundamentals and Hallucinations | ✅ Completed |
| Day 02 | Gemini API and System Prompts | ✅ Completed |
| Day 03 | LLM Providers – Ollama and Groq | ✅ Completed |
| Day 04 | LangChain and Chains | ✅ Completed |
| Day 05 | Structured Outputs using Pydantic | ✅ Completed |
| Day 06 | PDF Reading and Summarization | ✅ Completed |
| Day 07 | Streamlit Application | ✅ Completed |
| Day 08 | Document Loaders – PDF, TXT and Web | ✅ Completed |
| Day 09 | Text Splitting and Embeddings | ✅ Completed |
| Day 10 | ChromaDB and Semantic Search | ✅ Completed |
| Day 11 | Coming Soon | ⏳ Pending |
| Day 12 | Coming Soon | ⏳ Pending |
| Day 13 | Coming Soon | ⏳ Pending |
| Day 14 | Final Project | ⏳ Pending |

## ✨ Features

- AI-powered concept explanations.
- Multiple AI personalities.
- Study notes summarization.
- Flashcard generation.
- Quiz generation.
- PDF document reading.
- TXT and web document loading.
- Text splitting and chunking.
- Semantic embeddings.
- Persistent ChromaDB vector storage.
- Semantic document retrieval.
- Similarity search and MMR retrieval.
- Streamlit-based user interface.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Ollama | Local LLM execution |
| Qwen 2.5 1.5B | Language model |
| Gemini API | Cloud LLM experimentation |
| LangChain | LLM application development |
| Pydantic | Structured outputs |
| Streamlit | Web application |
| PyPDF | PDF processing |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Hugging Face | Pretrained model access |
| Git and GitHub | Version control |

## 📂 Project Structure

```text
studybuddy-14days/
│
├── app.py
├── main.py
├── day06_main.py
│
├── day08_loader_test.py
├── day08_chain_test.py
├── day09_embedding_test.py
├── day09_kb_test.py
├── day10_chroma_test.py
├── day10_duplicate_test.py
├── day10_search_test.py
├── day10_k_comparison.py
├── day10_mmr_test.py
│
├── studybuddy/
│   ├── __init__.py
│   ├── llm.py
│   ├── chains.py
│   ├── schemas.py
│   ├── pdf_reader.py
│   ├── loaders.py
│   └── kb.py
│
├── data/
│   ├── ai_notes.txt
│   ├── sources.md
│   └── pdfs/
│       └── sample.pdf
│
├── daily/
│   ├── day01.md
│   ├── day02.md
│   ├── day03.md
│   ├── day04.md
│   ├── day05.md
│   ├── day06.md
│   ├── day07.md
│   ├── day08.md
│   ├── day09.md
│   └── day10.md
│
├── chroma_db/
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

Note: `chroma_db/` is generated locally and excluded from GitHub through `.gitignore`.

## 🧠 Day 09 – Text Splitting and Embeddings

Implemented text splitting using `RecursiveCharacterTextSplitter`.

Experimented with chunk sizes:

| Chunk Size | Chunks Created |
|---|---:|
| 300 | 5 |
| 1000 | 2 |
| 2000 | 2 |

Used `all-MiniLM-L6-v2` to generate 384-dimensional embeddings.

Compared cosine similarity between related AI sentences and unrelated topics to understand semantic similarity.

## 🗄️ Day 10 – ChromaDB and Semantic Search

Integrated ChromaDB with LangChain to store document embeddings persistently.

Implemented:

- `split_docs()` – splits documents into chunks.
- `get_embeddings()` – loads the embedding model.
- `build_index()` – creates the vector database and avoids duplicate indexing when the collection is already populated.
- `get_retriever()` – retrieves relevant documents.

### Experiments

**Duplicate prevention**

| Test | Stored Chunks |
|---|---:|
| First run | 2 |
| Second run | 2 |

**k comparison**

| Setting | Results |
|---|---:|
| k=2 | 2 |
| k=6 | 2 |

Only two chunks were available in the current collection.

**Similarity vs MMR**

Both retrieval methods returned the PDF and TXT source documents in this experiment.

Learned how semantic retrieval works and how MMR attempts to improve result diversity.

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sallavuddin-Bongu/studybuddy-14days.git
cd studybuddy-14days
```

### 2. Create virtual environment

```bash
python -m venv .venv
```

### 3. Activate virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Add the required API keys and provider settings.

Never upload `.env` to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

## 📈 Learning Outcomes

Through this challenge, I am learning:

- Working with Large Language Models.
- Prompt engineering and system prompts.
- Building reusable LangChain pipelines.
- Generating structured AI outputs.
- Loading and processing documents.
- Text chunking and embedding generation.
- Building persistent vector databases.
- Performing semantic search and retrieval.
- Developing AI applications using Streamlit.

## 🚀 Future Improvements

- Improve document retrieval accuracy.
- Add more study materials to the knowledge base.
- Experiment with larger document collections.
- Improve MMR retrieval diversity.
- Integrate document-based question answering.
- Complete the remaining four challenge days.

## 👨‍💻 Author

**B. Sallavuddin**

B.Tech – Computer Science and Engineering (Data Science)

[GitHub Profile](https://github.com/Sallavuddin-Bongu)

---

⭐ If you find this project interesting, consider giving it a star!


## Day 11 – RAG (Retrieval-Augmented Generation)

- Built `studybuddy/rag.py` with a RAG chain.
- Connected ChromaDB retrieval with the Ollama LLM.
- Retrieved relevant study-note passages.
- Added source filenames and page information.
- Tested five answerable and two unanswerable questions.
- Confirmed unsupported questions return "I don't know."
- Added Ask My Notes mode to the Streamlit application.

### Day 11 Features
- Context-based question answering
- Semantic retrieval using ChromaDB
- Source and page information
- Honest unknown-answer handling
- Streamlit Ask My Notes interface

**StudyBuddy v0.2 completed!**


## Day 12 – n8n Workflow Automation

### Objective
Learn visual workflow automation using n8n and integrate an AI model.

### Workflow
Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

### Tools Used
- n8n Cloud
- Wikipedia REST API
- Google Gemini
- JSON

### Implementation
- Created a manual workflow trigger.
- Fetched Artificial Intelligence information using the Wikipedia API.
- Extracted the title and content using Edit Fields.
- Used n8n expressions: `{{ $json.title }}` and `{{ $json.extract }}`.
- Connected Google Gemini to Basic LLM Chain.
- Generated exactly 3 study bullet points from the extracted content.
- Exported the workflow as JSON.

### Concepts Learned
- **Trigger:** Starts a workflow.
- **Node:** Performs an individual workflow task.
- **JSON Item:** Transfers structured data between nodes.
- **Expression:** Dynamically accesses data from previous nodes.

### Project Files
- `n8n/day12-intro-workflow.json`
- `daily/day12.md`

### Outcome
Successfully built and executed a four-node AI automation workflow using n8n and Google Gemini.

**Status: Completed**

## Day 13 – StudyBuddy AI Agent (v0.3)

Built an AI-powered StudyBuddy Agent using n8n that can understand student messages, remember conversation context, and automatically select tools.

### Features
- Chat Trigger to start conversations.
- Google Gemini Chat Model for AI responses.
- Simple Memory with context window length of 5.
- Calculator tool for mathematical calculations.
- Wikipedia tool for factual information.
- Custom StudyBuddy system message with a friendly teaching personality.
- Automatically selects tools based on user requests.

### Workflow Architecture

Chat Trigger → AI Agent

AI Agent connections:
- Google Gemini Chat Model
- Simple Memory
- Calculator
- Wikipedia

### Testing
| Test | Expected Result | Status |
|---|---|---|
| Study topic | Data Structures | Completed |
| Wikipedia search | Alan Turing facts | Tested |
| Calculator | 245 × 18 + 120 = 4530 | Successful |
| Memory | Recall Data Structures | Successful |

### Key Learnings
- Understanding AI Agents and tool selection.
- Connecting tools to an AI Agent.
- Maintaining conversation context with Simple Memory.
- Difference between fixed workflows and AI Agents.

### Project Version
**StudyBuddy v0.3 – AI Agent with Memory and Tools**

Workflow: `n8n/day13-studybuddy-agent.json`

Documentation: `daily/day13.md`

**#14DaysAIChallenge #StudyBuddy #ArtificialIntelligence #LangChain #Python #GenAI**