from langchain_ollama import ChatOllama
from langchain_huggingface import HuggingFaceEmbeddings

LLM = ChatOllama(
    model="llama3.2:1b",
    temperature=0,
    format='json'
)

EMBEDDINGS = HuggingFaceEmbeddings(
    model_name="./models/all-MiniLM-L6-v2"
)

TOP_K = 20
FINAL_K = 6
MAX_RETRIES = 1

