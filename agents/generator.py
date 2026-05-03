from configs.settings import LLM

def generator(state):

    query = state["query"]

    context = state.get("tool_results", {}).get("fusion", [])

    prompt = f"""
You are a strict grounded QA system.

RULES:
- Use ONLY the provided context
- If context is insufficient, say "Not enough information"
- Do NOT add external knowledge
- Do NOT format creatively
- Answer must be factual and short

QUESTION:
{query}

CONTEXT:
{context}

ANSWER:
"""

    res = LLM.invoke(prompt)

    return {"answer": res.content.strip()}