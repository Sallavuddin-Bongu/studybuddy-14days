
from studybuddy.rag import rag_chain

questions = [
    "What is Artificial Intelligence?",
    "What is Machine Learning?",
    "What is Deep Learning?",
    "What are Large Language Models?",
    "What are the applications of Artificial Intelligence?",
    "What is the capital of France?",
    "Who won the 2022 FIFA World Cup?"
]

for i, question in enumerate(questions, 1):
    print("\n" + "=" * 60)
    print(f"QUESTION {i}: {question}")

    result = rag_chain(question)

    print("\nANSWER:")
    print(result["answer"])

    print("\nSOURCES:")

    for source in result["sources"]:
        print(
            f"File: {source['source']} | "
            f"Page: {source['page']}"
        )
