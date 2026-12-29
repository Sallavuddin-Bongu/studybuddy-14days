# Day 9 – Text Splitting and Embeddings

## 1. Document Chunking Experiment

Tested three different chunk sizes using `RecursiveCharacterTextSplitter`.

| Chunk Size | Number of Chunks | Sentence Cuts |
|---|---:|---|
| 300 | 5 | No |
| 1000 | 2 | No |
| 2000 | 2 | No |

### Observation
- Chunk size 300 created more fragmented chunks.
- Chunk size 1000 created 2 chunks.
- Chunk size 2000 also created 2 chunks.
- No sentence cuts were observed at the chunk endings in this experiment.

**Selected chunk size: 1000 characters.**

Reason: It provides a reasonable balance between chunk size and document fragmentation.

## 2. Sentence Embedding Experiment

Used the `all-MiniLM-L6-v2` Sentence Transformer model to generate embeddings for six sentences.

- Total sentences: 6
- Related AI sentences: 3
- Unrelated sentences: 3
- Embedding dimensions: 384

### Cosine Similarity Results

| Sentence Pair | Similarity |
|---|---:|
| 1 vs 2 | 0.5964 |
| 1 vs 3 | 0.4796 |
| 1 vs 4 | 0.0396 |
| 1 vs 5 | 0.1174 |
| 1 vs 6 | -0.0323 |
| 2 vs 3 | 0.6323 |
| 2 vs 4 | 0.0901 |
| 2 vs 5 | 0.1021 |
| 2 vs 6 | 0.0188 |
| 3 vs 4 | 0.0589 |
| 3 vs 5 | 0.0216 |
| 3 vs 6 | 0.0752 |
| 4 vs 5 | 0.0073 |
| 4 vs 6 | -0.0328 |
| 5 vs 6 | 0.0459 |

### Observation

Related AI sentences generally received higher similarity scores than unrelated sentences.

The highest similarity was 0.6323 between the Machine Learning and Deep Learning sentences.

### Surprising Pair

Sentence 1 vs 5 (AI and football) scored 0.1174, which was slightly higher than some other unrelated pairs.

This demonstrates that embeddings measure semantic similarity rather than simply checking whether two sentences discuss the same topic.

## 3. Project Implementation

Created `studybuddy/kb.py` with:

- `split_docs(docs)` – splits documents into chunks of 1000 characters.
- `get_embeddings()` – loads the `all-MiniLM-L6-v2` embedding model.

### Testing

Created and executed `day09_kb_test.py`.

Output:
- Documents loaded: 2
- Chunks created: 2
- Embedding dimensions: 384
- Knowledge base test successful!

## 4. Technologies Used

- Python
- LangChain Text Splitters
- Sentence Transformers
- NumPy
- Hugging Face

**Day 9 Status: Completed**