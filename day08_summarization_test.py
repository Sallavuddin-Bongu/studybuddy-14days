import time

from langchain_community.document_loaders import (
    PyPDFLoader,
    WebBaseLoader
)

from studybuddy.chains import llm


# Load PDF
pdf_docs = PyPDFLoader("data/pdfs/sample.pdf").load()

# Load web page
web_docs = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
).load()


# Stuff method: summarize all web content in one call
def stuff_summary(documents):
    content = "\n".join(doc.page_content for doc in documents)

    prompt = f"""
Summarize the following web page.

Use only the information provided.
Include the main ideas and important details.
Avoid adding unsupported information.

WEB PAGE:
{content[:6000]}
"""

    return llm.generate(prompt)


# Map-Reduce method: summarize chunks, then combine
def map_reduce_summary(documents):
    content = "\n".join(doc.page_content for doc in documents)

    chunks = [
        content[i:i + 1200]
        for i in range(0, len(content), 1200)
    ]

    summaries = []

    for index, chunk in enumerate(chunks, start=1):
        print(f"Summarizing PDF chunk {index}/{len(chunks)}...")

        prompt = f"""
Summarize this part of a PDF.
Keep all important facts and concepts.

TEXT:
{chunk}
"""
        summaries.append(llm.generate(prompt))

    reduce_prompt = f"""
Combine these summaries into one complete summary.
Remove repetition and preserve all important information.

SUMMARIES:
{" ".join(summaries)}
"""

    return llm.generate(reduce_prompt)


# Stuff summarization
print("\n========== STUFF SUMMARY ==========")

start = time.perf_counter()
web_summary = stuff_summary(web_docs)
stuff_time = time.perf_counter() - start

print(web_summary)
print(f"\nStuff time: {stuff_time:.2f} seconds")


# Map-Reduce summarization
print("\n========== MAP-REDUCE SUMMARY ==========")

start = time.perf_counter()
pdf_summary = map_reduce_summary(pdf_docs)
map_reduce_time = time.perf_counter() - start

print(pdf_summary)
print(f"\nMap-Reduce time: {map_reduce_time:.2f} seconds")


# Comparison
print("\n========== COMPARISON ==========")
print(f"Stuff time: {stuff_time:.2f} seconds")
print(f"Map-Reduce time: {map_reduce_time:.2f} seconds")