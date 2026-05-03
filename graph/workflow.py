from langgraph.graph import StateGraph, END

from agents.planner import planner
from agents.tool_router import tool_router
from agents.generator import generator
from agents.critic import critic

from tools.rag_tool import rag_tool
from tools.web_search_tool import web_search_tool
from tools.calculator_tool import calculator_tool
from tools.code_exec_tool import code_exec_tool
from graph.state import AgentState

from tools.rag_tool import rag_tool
from tools.web_search_tool import web_search_tool
from retrieval.reranker import rerank
from agents.pre_router import pre_router
from tools.fusion_rerank_tool import fusion_rerank_tool


def build_graph(vectorstore):

    def tool_node(state):

        query = state["query"]

        # 1. PRE-RULE OVERRIDE (IMPORTANT)
        override = pre_router(query)

        if override:
            print("⚡ Pre-router triggered")
            return override

        # 2. fallback → fusion system
        try:
            result = fusion_rerank_tool(query, vectorstore)

        except Exception as e:
            result = [{"error": str(e)}]

        print("\n🔧 TOOL NODE OUTPUT:")
        print(result)

        return {
            "tool_results": {
                "fusion": result
            }
        }
    


        query = state["query"]

        try:
            # 1. Get RAG results
            rag_results = rag_tool(query, vectorstore)

            # 2. Get Web results
            web_results = web_search_tool(query)

            # Normalize web results
            formatted_web = [
                {
                    "text": r.get("snippet", ""),
                    "source": r.get("url", "web")
                }
                for r in web_results
            ]

            # 3. Combine
            combined = rag_results + formatted_web

            # 4. Rerank
            reranked = rerank(query, combined, top_k=6)

        except Exception as e:
            reranked = [{"error": str(e)}]

        print("\n🔧 TOOL NODE OUTPUT (RERANKED):")
        for r in reranked:
            print(r)

        return {
            "tool_results": {
                "fusion": reranked
            }
        }
    
    def should_retry(state):
        is_valid = state.get("is_valid", True)
        confidence = state.get("confidence", 1.0)

        # retry if:
        # - invalid OR
        # - low confidence
        if (not is_valid or confidence < 0.6) and state["retry_count"] < 1:
            return "retry"

        return "end"

    def retry_node(state):
        print("retry node o/p")
        print(state["retry_count"] + 1)
        return {"retry_count": state["retry_count"] + 1}

    graph = StateGraph(AgentState)

    graph.add_node("planner", planner)
    graph.add_node("router", tool_router)
    graph.add_node("tools", tool_node)
    graph.add_node("generator", generator)
    graph.add_node("critic", critic)
    graph.add_node("retry", retry_node)

    graph.set_entry_point("planner")

    graph.add_edge("planner", "router")
    graph.add_edge("router", "tools")
    graph.add_edge("tools", "generator")
    graph.add_edge("generator", "critic")

    graph.add_conditional_edges(
        "critic",
        should_retry,
        {
            "retry": "retry",
            "end": END
        }
    )

    graph.add_edge("retry", "planner")

    return graph.compile()