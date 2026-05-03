from retrieval.retriever import retrieve

def rag_tool(query, vectorstore):
    return retrieve(vectorstore, query, k=8)