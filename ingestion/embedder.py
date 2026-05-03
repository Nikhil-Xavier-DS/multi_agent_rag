from langchain_community.vectorstores import FAISS
from configs.settings import EMBEDDINGS
import os

VECTOR_DB_PATH = "data/vectorstore/faiss_index"


def build_vectorstore(chunks):
    return FAISS.from_documents(chunks, EMBEDDINGS)


def save_vectorstore(vectorstore):
    os.makedirs("data/vectorstore", exist_ok=True)
    vectorstore.save_local(VECTOR_DB_PATH)


def load_vectorstore():
    if os.path.exists(VECTOR_DB_PATH):
        return FAISS.load_local(
            VECTOR_DB_PATH,
            EMBEDDINGS,
            allow_dangerous_deserialization=True
        )
    return None