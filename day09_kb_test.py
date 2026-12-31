
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs, get_embeddings

docs = load_all("data")

chunks = split_docs(docs)

print("Documents loaded:", len(docs))
print("Chunks created:", len(chunks))

model = get_embeddings()

print("Embedding model:", model.get_sentence_embedding_dimension())
print("Knowledge base test successful!")
