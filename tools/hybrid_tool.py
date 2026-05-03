from tools.rag_tool import rag_tool
from tools.web_search_tool import web_search_tool


def hybrid_tool(query, vectorstore):

    rag_results = rag_tool(query, vectorstore)
    web_results = web_search_tool(query)

    # Normalize format
    formatted_web = [
        {
            "text": r.get("snippet", ""),
            "source": r.get("url", "web")
        }
        for r in web_results
    ]

    return {
        "rag": rag_results,
        "web": formatted_web
    }