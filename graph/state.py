from typing import TypedDict, Dict, List, Any

class AgentState(TypedDict):
    query: str
    thoughts: List[str]
    action: Dict[str, Any]
    tool_results: Dict[str, Any]
    answer: str
    is_valid: bool
    confidence: float
    issues: List[str]
    retry_count: int