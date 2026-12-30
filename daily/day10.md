# Day 10 – Vector Database and Semantic Search

## Objective

Build a persistent vector database using ChromaDB and perform semantic search on study documents.

## 1. ChromaDB Integration

- Integrated ChromaDB with LangChain.
- Used Sentence Transformers for text embeddings.
- Embedding model: `all-MiniLM-L6-v2`.
- Embedding dimensions: 384.
- Persistence directory: `chroma_db/`.
- Implemented `build_index()` and `get_retriever()` in `studybuddy/kb.py`.

## 2. Duplicate Prevention Test

| Test | Chunks |
|---|---:|
| First index creation | 2 |
| Second index creation | 2 |

Result: SUCCESS. Running the indexing function again did not add duplicate chunks.

## 3. Five Semantic Search Questions

| Question | Retrieved sources |
|---|---|
| What is Artificial Intelligence? | ai_notes.txt, sample.pdf |
| What is Machine Learning? | ai_notes.txt, sample.pdf |
| What is Deep Learning? | ai_notes.txt, sample.pdf |
| What are Large Language Models? | ai_notes.txt, sample.pdf |
| What are the applications of Artificial Intelligence? | ai_notes.txt, sample.pdf |

PDF results showed page 1. Text files do not have page numbers.

The retrieved passages contained information about AI and related concepts. However, the current database has only two large chunks, so the same passages were returned for all five questions. Individual answer correctness needs further evaluation with a larger, more detailed knowledge base.

## 4. k=2 vs k=6 Comparison

| Setting | Results returned |
|---|---:|
| k=2 | 2 |
| k=6 | 2 |

Observation: Both searches returned two results because only two chunks were stored in the database.

## 5. Similarity Search vs MMR

| Search method | Sources returned |
|---|---|
| Similarity Search | sample.pdf, ai_notes.txt |
| MMR Search | sample.pdf, ai_notes.txt |

Observation:

- Similarity search retrieves the most relevant chunks.
- MMR attempts to balance relevance and diversity.
- Both methods returned the same sources because the database contains only two chunks.

## 6. Duplicate Prevention

The index was built twice.

The chunk count remained 2 after both runs.

This confirms that the current implementation avoids adding documents again when the collection is already populated.

## 7. Technologies Used

- Python
- LangChain
- ChromaDB
- Sentence Transformers
- Hugging Face

## 8. Key Learning

Learned how to create persistent vector databases, generate embeddings, retrieve relevant documents through semantic search, compare retrieval strategies, and prevent duplicate indexing.

## Day 10 Status

Completed – ChromaDB integration, persistent storage, duplicate prevention, five-question search test, k comparison, and MMR experiment.