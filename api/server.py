from fastapi import FastAPI
from graph.workflow import build_graph

app = FastAPI()

graph = None

@app.post("/query")
def query_api(input: dict):
    result = graph.invoke({
        "query": input["query"],
        "retry_count": 0
    })
    return result