import json
import re

def safe_json_parse(text: str):
    try:
        return json.loads(text)
    except:
        # Extract JSON block
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            try:
                return json.loads(match.group())
            except:
                pass
    return {}