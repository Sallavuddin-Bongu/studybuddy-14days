# Day 8 – Document Loaders and Summarization

## Objective
Learn how to load PDF, text and web documents, inspect metadata, and summarize study materials using Stuff and Map-Reduce methods.

## 1. Document Loading

Used the following LangChain document loaders:

- PyPDFLoader – loads PDF documents.
- TextLoader – loads text files.
- WebBaseLoader – loads web pages.

### Results

| Document | Documents Loaded |
|---|---:|
| PDF | 1 |
| Text file | 1 |
| Web page | 1 |

Metadata was successfully extracted, including document source, page information and web page title.

## 2. Stuff vs Map-Reduce

Tested both summarization methods using Ollama.

| Method | Input | Time |
|---|---|---:|
| Stuff | AI Wikipedia page | 38.85 seconds |
| Map-Reduce | Sample PDF | 16.12 seconds |

### Stuff Method
Combines document content into one prompt and generates a summary.

### Map-Reduce Method
Splits content into chunks, summarizes each chunk, and combines the results.

**Observation:** Stuff produced a broader summary, while Map-Reduce generated a concise summary of the PDF. Since different documents were used, this was not a controlled speed comparison.

## 3. Reusable Document Loader

Created `studybuddy/loaders.py`.

Implemented `load_all(folder)` to recursively load PDF and TXT files from the data folder.

Successfully loaded two documents.

## 4. Summarization Chain

Added `summarise_chain(documents)` to `studybuddy/chains.py`.

It generates summaries containing:
- Main topic
- Important concepts
- Key points
- Final takeaways

## 5. Streamlit Integration

Added the **Summarise my notes** button to the StudyBuddy application.

Successfully tested the feature. The application loaded two documents and displayed their AI-generated summary.

## Technologies Used
- Python
- LangChain
- Ollama
- PyPDF
- Streamlit
- BeautifulSoup
- Requests

## Day 8 Outcome

Successfully implemented document loading, metadata extraction, document summarization and Streamlit integration in StudyBuddy.