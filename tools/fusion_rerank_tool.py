from tools.hybrid_tool import rag_tool, web_search_tool
from retrieval.reranker import rerank


def fusion_rerank_tool(query, vectorstore):

    rag_results = rag_tool(query, vectorstore)
    web_results = web_search_tool(query)

    # filter empty
    web_results = [
        r for r in web_results
        if r.get("text") and len(r["text"]) > 30
    ]

    combined = rag_results + web_results

    # remove empty RAG entries too
    combined = [
        c for c in combined
        if c.get("text") and len(c["text"]) > 20
    ]

    return rerank(query, combined, top_k=6)