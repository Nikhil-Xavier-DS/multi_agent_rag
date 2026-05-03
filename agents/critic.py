from configs.settings import LLM
from utils.json_utils import safe_json_parse

def critic(state):

    prompt = f"""
You are a strict verification system.

Your job:
Check if the answer is fully supported by the tool results.

Answer:
{state['answer']}

Tool Results:
{state.get('tool_results', {})}

Rules:
- If ANY part of the answer is not supported → is_valid = false
- confidence = how certain you are (0 to 1)
- issues = list of unsupported or weak claims
- Be strict. Do NOT assume facts not present in tool results.

Return ONLY valid JSON in this format:
{{
  "is_valid": true or false,
  "confidence": number between 0 and 1,
  "issues": ["..."]
}}
"""

    res = LLM.invoke(prompt)

    parsed = safe_json_parse(res.content)
    print("critic o/p")
    print(parsed)

    # 🛡️ HARD FALLBACK (critical for local models)
    return {
        "is_valid": parsed.get("is_valid", True),
        "confidence": float(parsed.get("confidence", 0.5)),
        "issues": parsed.get("issues", [])
    }