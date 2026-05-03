def tool_router(state):
    return {
        "action": {
            "tool": "fusion",
            "input": state["query"]
        }
    }