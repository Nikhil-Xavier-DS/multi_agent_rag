from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
    DirectoryLoader,
    WebBaseLoader
)
import os


def load_pdfs(path="data/raw/"):
    docs = []
    for file in os.listdir(path):
        if file.endswith(".pdf"):
            loader = PyPDFLoader(os.path.join(path, file))
            docs.extend(loader.load())
    return docs


def load_markdown(path="data/raw/"):
    loader = DirectoryLoader(
        path,
        glob="**/*.md",
        loader_cls=TextLoader
    )
    return loader.load()


def load_text(path="data/raw/"):
    loader = DirectoryLoader(
        path,
        glob="**/*.txt",
        loader_cls=TextLoader
    )
    return loader.load()


def load_websites(urls):
    docs = []
    for url in urls:
        loader = WebBaseLoader(url)
        docs.extend(loader.load())
    return docs