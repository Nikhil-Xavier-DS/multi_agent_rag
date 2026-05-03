def rule_based_router(query: str):
    q = query.lower()

    if any(x in q for x in ["calculate", "sum", "add", "+", "-", "*", "/"]):
        return {"tool": "calc", "input": query}

    if any(x in q for x in ["code", "python", "script"]):
        return {"tool": "code", "input": query}

    if any(x in q for x in ["latest", "news", "today", "current", "2025", "2026"]):
        return {"tool": "web", "input": query}

    return {"tool": "rag", "input": query}
