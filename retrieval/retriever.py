def retrieve(vectorstore, query, k=10):
    docs = vectorstore.similarity_search(query, k=k)

    return [
        {
            "id": f"chunk_{i}",
            "text": d.page_content,
            "source": d.metadata.get("source", "unknown")
        }
        for i, d in enumerate(docs)
    ]