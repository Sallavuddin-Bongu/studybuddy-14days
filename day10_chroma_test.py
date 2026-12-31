from studybuddy.loaders import load_all
from studybuddy.kb import build_index

docs = load_all("data")

print("Documents loaded:", len(docs))

vector_store = build_index(docs)

print("Chunks stored:", vector_store._collection.count())

print("ChromaDB index created successfully!")
