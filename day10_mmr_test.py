from studybuddy.kb import get_retriever

question = "Explain Artificial Intelligence and its related concepts."

print("\n========== NORMAL SIMILARITY SEARCH ==========")

normal_retriever = get_retriever(
    k=2,
    search_type="similarity"
)

normal_results = normal_retriever.invoke(question)

for i, doc in enumerate(normal_results, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source", "Unknown"))
    print("Content:", doc.page_content[:300])


print("\n========== MMR SEARCH ==========")

mmr_retriever = get_retriever(
    k=2,
    search_type="mmr"
)

mmr_results = mmr_retriever.invoke(question)

for i, doc in enumerate(mmr_results, 1):
    print(f"\nResult {i}")
    print("Source:", doc.metadata.get("source", "Unknown"))
    print("Content:", doc.page_content[:300])


print("\n========== COMPARISON ==========")

print("Similarity results:", len(normal_results))
print("MMR results:", len(mmr_results))
