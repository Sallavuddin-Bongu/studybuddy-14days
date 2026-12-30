
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.embeddings import Embeddings
from langchain_chroma import Chroma
from sentence_transformers import SentenceTransformer


def split_docs(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0
    )

    return splitter.split_documents(docs)


def get_embeddings():
    return SentenceTransformer("all-MiniLM-L6-v2")


class SentenceTransformerEmbeddings(Embeddings):

    def __init__(self):
        self.model = get_embeddings()

    def embed_documents(self, texts):
        return self.model.encode(
            texts,
            normalize_embeddings=True
        ).tolist()

    def embed_query(self, text):
        return self.model.encode(
            [text],
            normalize_embeddings=True
        )[0].tolist()


def build_index(docs, persist_directory="chroma_db"):
    embeddings = SentenceTransformerEmbeddings()

    vector_store = Chroma(
        collection_name="studybuddy",
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    if vector_store._collection.count() == 0:
        chunks = split_docs(docs)

        if chunks:
            vector_store.add_documents(chunks)

    return vector_store


def get_retriever(
    persist_directory="chroma_db",
    k=4,
    search_type="similarity"
):
    embeddings = SentenceTransformerEmbeddings()

    vector_store = Chroma(
        collection_name="studybuddy",
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    if search_type == "mmr":
        return vector_store.as_retriever(
            search_type="mmr",
            search_kwargs={
                "k": k,
                "fetch_k": 10
            }
        )

    return vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={
            "k": k
        }
    )

    embeddings = SentenceTransformerEmbeddings()

    vector_store = Chroma(
        collection_name="studybuddy",
        persist_directory=persist_directory,
        embedding_function=embeddings
    )

    return vector_store.as_retriever(
        search_type=search_type,
        search_kwargs={
            "k": k,
            "fetch_k": 10
        }
    )
