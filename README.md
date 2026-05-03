# 📄 `README.md`

```markdown
# 🧠 Multi-Agent Hybrid RAG System (LangGraph + Local LLM)

A **production-style multi-agent Retrieval-Augmented Generation (RAG) system** built using **LangGraph**, supporting:

- Hybrid retrieval (RAG + Web Search)
- Cross-source reranking
- Rule-based + LLM-based tool routing
- Local LLM support (Ollama / Llama3)
- Modular agent architecture

---

# 🚀 Key Features

## 🧩 Multi-Agent Architecture
- 🧭 Pre-router (rule-based overrides)
- 🔀 Tool Router / Fusion layer
- 📚 RAG retrieval (FAISS vector DB)
- 🌐 Web search integration
- 🧠 Generator agent (LLM reasoning)
- ⚖️ Critic agent (validation loop)

---

## 🔥 Hybrid Knowledge System

This system combines:

### 📌 Internal Knowledge (RAG)
- PDF documents
- Markdown files
- Text files
- Website content

### 🌐 External Knowledge (Web Search)
- Real-time web results
- DuckDuckGo integration

### 🔁 Fusion Layer
- Combines RAG + Web results
- Reranks results using LLM scoring

---

## ⚡ Smart Tool Routing

The system uses a **multi-layer decision system**:

1. Rule-based pre-router (fast path)
   - Math → calculator
   - Python/code → code executor

2. Fusion retrieval layer
   - RAG + Web always combined

3. LLM reasoning layer
   - Final answer generation

---

# 🧠 System Architecture

```

User Query
↓
Pre-Router (rules)
↓
Fusion Tool Node
├── RAG (FAISS vector DB)
├── Web Search (DuckDuckGo)
↓
Reranker (LLM-based scoring)
↓
Top-K Context Selection
↓
Generator (Local LLM / Ollama)
↓
Critic (validation loop)
↓
Final Answer

```

---

# 📁 Project Structure

```

multi_agent_rag/
│
├── data/
│   ├── raw/                 # PDFs, markdown, text files
│   ├── processed/
│   └── vectorstore/        # FAISS persistent index
│
├── ingestion/
│   ├── loaders.py          # PDF, web, markdown loaders
│   ├── pipeline.py         # ingestion pipeline
│   ├── chunker.py
│   ├── embedder.py
│
├── retrieval/
│   ├── retriever.py
│   ├── reranker.py         # cross-source ranking
│
├── tools/
│   ├── rag_tool.py
│   ├── web_search_tool.py
│   ├── calculator_tool.py
│   ├── code_exec_tool.py
│   ├── hybrid_tool.py      # RAG + Web fusion
│   ├── fusion_rerank_tool.py
│
├── agents/
│   ├── pre_router.py       # rule-based overrides
│   ├── tool_router.py
│   ├── generator.py
│   ├── critic.py
│
├── graph/
│   ├── state.py
│   ├── workflow.py         # LangGraph orchestration
│
├── evaluation/
│   ├── metrics.py
│   ├── test_queries.json
│
├── api/
│   ├── server.py
│
├── configs/
│   ├── settings.py
│
└── main.py                 # CLI entry point

````

---

# ⚙️ Installation

## 1. Clone repository
```bash
git clone https://github.com/your-username/multi-agent-rag.git
cd multi-agent-rag
````

---

## 2. Create environment

```bash
python -m venv venv
source venv/bin/activate  # mac/linux
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Install local LLM (Ollama)

```bash
brew install ollama
ollama serve
ollama pull llama3
```

---

## 5. Install web search dependency

```bash
pip install duckduckgo-search
```

---

# 🧪 How to Run

## CLI Mode

```bash
python main.py
```

---

## Example

```
👉 Enter your query: What is PyTorch?

=== ANSWER ===
PyTorch is a deep learning framework used for building neural networks...

Tool Used: fusion
Valid: True
```

---

# 🧠 Key Design Principles

## 1. Hybrid Intelligence

Combines:

* Retrieval-based memory (RAG)
* Real-time web knowledge
* LLM reasoning

---

## 2. Deterministic + Probabilistic Routing

* Rule-based fast path (math, code)
* LLM-based reasoning path

---

## 3. Fusion over Selection

Instead of choosing between tools:

> we combine and rerank all sources

---

## 4. Local-first LLM support

* Runs on Ollama (Llama3 / Mistral)
* No API dependency required

---

# ⚡ Performance Characteristics

| Component | Behavior                 |
| --------- | ------------------------ |
| RAG       | Fast, internal knowledge |
| Web       | Slower, real-time info   |
| Reranker  | Improves accuracy        |
| Local LLM | Fully offline capable    |

---

# 🔧 Future Improvements

* [ ] Replace LLM reranker with cross-encoder model
* [ ] Add streaming responses (FastAPI SSE)
* [ ] Add memory layer (conversation + long-term cache)
* [ ] Add multi-tool parallel execution
* [ ] Add evaluation dashboard (LangSmith / custom UI)

---

# 📜 License

MIT License

---

# 👨‍💻 Author

Built as a multi-agent AI reasoning system using:

* LangGraph
* Local LLMs (Ollama)
* Hybrid retrieval architecture