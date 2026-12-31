
from studybuddy.kb import get_retriever
from studybuddy.llm import get_llm


def rag_chain(question):
    retriever = get_retriever(k=4)
    documents = retriever.invoke(question)

    if not documents:
        return {
            "answer": "I don't know.",
            "sources": []
        }

    context_parts = []
    sources = []

    for doc in documents:
        source = doc.metadata.get("source", "Unknown")
        page = doc.metadata.get("page")

        if page is not None:
            page = page + 1
            page_text = str(page)
        else:
            page_text = "N/A"

        context_parts.append(
            f"Source: {source}\n"
            f"Page: {page_text}\n"
            f"Content: {doc.page_content}"
        )

        sources.append({
            "source": source,
            "page": page_text
        })

    context = "\n\n".join(context_parts)

    prompt = f"""
You are StudyBuddy, an accurate study assistant.

Answer using ONLY the context below.

Rules:
1. If the answer is not present in the context,
   reply exactly: I don't know.
2. Never invent facts.
3. Give a simple and clear answer.
4. For an answer, mention the actual source filename
   and page number from the context.
5. If the source has no page number, say Page N/A.

Context:
{context}

Question:
{question}

Answer:
"""

    llm = get_llm()

    answer = llm.generate(
        prompt,
        system_message="You are a careful study assistant. Use only the supplied context."
    )

    if answer.strip().lower() == "i don't know.":
        answer = "I don't know."

    if answer.strip() != "I don't know.":
        citation_text = "\n\nSources:\n"

        for source in sources:
            citation_text += (
                f"- {source['source']}, "
                f"Page {source['page']}\n"
        )

        answer += citation_text

    return {
    "answer": answer,
    "sources": sources
}
