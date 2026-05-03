from tools.calculator_tool import calculator_tool
from tools.code_exec_tool import code_exec_tool


def pre_router(query: str):

    q = query.lower()

    # 🧮 Calculator override
    if any(op in q for op in ["+", "-", "*", "/"]):
        return {
            "tool_results": {
                "calc": calculator_tool(query)
            }
        }

    # 💻 Code override
    if "python" in q or "code" in q:
        return {
            "tool_results": {
                "code": code_exec_tool(query)
            }
        }

    return None