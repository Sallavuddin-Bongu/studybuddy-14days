from studybuddy.loaders import load_all
from studybuddy.kb import build_index, get_retriever

docs = load_all("data")
build_index(docs)

questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What are Large Language Models?",
    "What are the applications of Artificial Intelligence?"
]


def show_results(question, retriever):
    print("\nQuestion:", question)

    results = retriever.invoke(question)

    for i, doc in enumerate(results, 1):
        print(f"\nResult {i}")
        print("Source:", doc.metadata.get("source", "Unknown"))

        page = doc.metadata.get("page")
        if page is not None:
            print("Page:", page + 1)
        else:
            print("Page: N/A")

        print("Content:", doc.page_content[:300])


retriever = get_retriever(k=2, search_type="similarity")

for question in questions:
    show_results(question, retriever)
