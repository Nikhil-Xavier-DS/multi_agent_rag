def code_exec_tool(code):
    local_env = {}
    try:
        exec(code, {"__builtins__": {}}, local_env)
        return {"output": local_env}
    except Exception as e:
        return {"error": str(e)}