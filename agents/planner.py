from configs.settings import LLM
import json

def planner(state):
    prompt = f"""
You are a reasoning planner.

Query: {state['query']}

Decide what to do next.

Return JSON:
{{
  "thought": "...",
  "action": "route"
}}
"""
    res = LLM.invoke(prompt)
    print("planner node o/p")
    print(res)
    return {"thoughts": [res.content]}