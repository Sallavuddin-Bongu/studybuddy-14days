from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    WebBaseLoader
)

# 1. Load PDF
pdf_loader = PyPDFLoader("data/pdfs/sample.pdf")
pdf_docs = pdf_loader.load()

# 2. Load text file
text_loader = TextLoader("data/ai_notes.txt", encoding="utf-8")
text_docs = text_loader.load()

# 3. Load web page
web_loader = WebBaseLoader(
    "https://en.wikipedia.org/wiki/Artificial_intelligence"
)
web_docs = web_loader.load()

# Print document counts
print("\n========== DOCUMENT COUNTS ==========")
print("PDF documents:", len(pdf_docs))
print("Text documents:", len(text_docs))
print("Web documents:", len(web_docs))

# Print metadata
print("\n========== PDF METADATA ==========")
for doc in pdf_docs:
    print(doc.metadata)

print("\n========== TEXT METADATA ==========")
for doc in text_docs:
    print(doc.metadata)

print("\n========== WEB METADATA ==========")
for doc in web_docs:
    print(doc.metadata)
from studybuddy.loaders import load_all

print("\n========== LOAD ALL DOCUMENTS ==========")

documents = load_all("data")

print("Total documents loaded:", len(documents))

for document in documents:
    print(document.metadata)