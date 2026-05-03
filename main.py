from ingestion.chunker import chunk_documents
from ingestion.embedder import (
    build_vectorstore,
    save_vectorstore,
    load_vectorstore
)
from ingestion.pipeline import ingest_all
from graph.workflow import build_graph


def initialize_system():

    print("\n🧠 Initializing Multi-Agent Hybrid RAG System...\n")

    # 1. Load existing vector DB if available
    vectorstore = load_vectorstore()

    if vectorstore:
        print("✅ Loaded existing FAISS vector database")
    else:
        print("⚠️ No vector DB found. Building new knowledge base...")

        # 2. Ingest real data (PDFs, markdown, web)
        chunks = ingest_all(
            web_urls=[
                "https://pytorch.org/docs/stable/index.html"
            ]
        )

        # 3. Build vector DB
        vectorstore = build_vectorstore(chunks)

        # 4. Persist it
        save_vectorstore(vectorstore)

        print("💾 Vector database created and saved")

    # 5. Build LangGraph app
    app = build_graph(vectorstore)

    print("🚀 System ready!\n")

    return app


def run():
    app = initialize_system()

    print("===================================")
    print("🧠 Multi-Agent RAG System (Local)")
    print("Type 'exit' or 'quit' to stop")
    print("===================================\n")

    while True:

        query = input("👉 You: ").strip()

        if query.lower() in ["exit", "quit"]:
            print("\n👋 Shutting down system...")
            break

        if not query:
            print("⚠️ Please enter a valid query\n")
            continue

        try:
            result = app.invoke({
                "query": query,
                "retry_count": 0,
                "thoughts": [],
                "action": {},
                "tool_results": {},
                "answer": "",
                "is_valid": True
            })

            print("\n🧠 Assistant:\n")
            print(result.get("answer", "No response generated"))

            print("\n-----------------------------------")
            print("🔧 Tool:", result.get("action"))
            print("⚖️ Valid:", result.get("is_valid"))
            print("-----------------------------------\n")

        except Exception as e:
            print(f"\n❌ Error: {str(e)}\n")


if __name__ == "__main__":
    run()