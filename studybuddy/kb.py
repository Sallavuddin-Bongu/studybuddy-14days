
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0
    )

    return splitter.split_documents(docs)


def get_embeddings():
    return SentenceTransformer("all-MiniLM-L6-v2")
