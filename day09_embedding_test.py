
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
from studybuddy.loaders import load_all
from itertools import combinations
import numpy as np

# Load documents
docs = load_all("data")

print("Documents loaded:", len(docs))

# Test different chunk sizes
for size in [300, 1000, 2000]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=0
    )

    chunks = splitter.split_documents(docs)

    print(f"\n========== CHUNK SIZE: {size} ==========")
    print("Total chunks:", len(chunks))

    for i, chunk in enumerate(chunks):
        ending = chunk.page_content[-100:].replace("\n", " ")
        sentence_cut = not ending.rstrip().endswith((".", "!", "?"))

        print(f"\nChunk {i + 1} ending: {ending}")
        print("Possible sentence cut:", sentence_cut)


# Six sentences for similarity testing
sentences = [
    "Artificial intelligence enables computers to perform tasks that usually require human intelligence.",
    "Machine learning allows computers to learn patterns from data.",
    "Deep learning uses neural networks to learn complex patterns.",
    "Fresh apples are rich in fiber and vitamins.",
    "The football team won the championship after a difficult season.",
    "Heavy rainfall caused flooding across several roads."
]

print("\n========== SENTENCE EMBEDDINGS ==========")

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(
    sentences,
    normalize_embeddings=True
)

print("\n========== COSINE SIMILARITY ==========")

for i, j in combinations(range(len(sentences)), 2):
    score = np.dot(embeddings[i], embeddings[j])

    print(f"\nSentence {i + 1} vs Sentence {j + 1}")
    print(f"Similarity: {score:.4f}")
    print(f"{sentences[i]}")
    print(f"{sentences[j]}")
