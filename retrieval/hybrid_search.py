def hybrid_search(vectorstore, query):
    # Extend later with BM25
    return vectorstore.similarity_search(query, k=10)