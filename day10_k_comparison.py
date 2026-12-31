
from studybuddy.kb import get_retriever

question = "What is Artificial Intelligence?"

print("========== TOP 2 RESULTS ==========")

retriever_2 = get_retriever(k=2, search_type="similarity")

results_2 = retriever_2.invoke(question)

for i, doc in enumerate(results_2, 1):
    print(f"\nResult {i}:")
    print(doc.page_content[:250])


print("\n========== TOP 6 RESULTS ==========")

retriever_6 = get_retriever(k=6, search_type="similarity")

results_6 = retriever_6.invoke(question)

for i, doc in enumerate(results_6, 1):
    print(f"\nResult {i}:")
    print(doc.page_content[:250])

print("\nResults returned for k=2:", len(results_2))
print("Results returned for k=6:", len(results_6))
