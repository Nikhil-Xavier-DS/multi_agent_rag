from configs.settings import LLM


def rerank(query, documents, top_k=6):

    scored_docs = []

    for doc in documents:
        prompt = f"""
Score relevance between query and document.

Query:
{query}

Document:
{doc['text']}

Return ONLY a number between 0 and 1.
"""

        try:
            score = float(LLM.invoke(prompt).content.strip())
        except:
            score = 0.0

        scored_docs.append({
            "text": doc["text"],
            "source": doc.get("source", "unknown"),
            "score": score
        })

    # Sort by score
    ranked = sorted(scored_docs, key=lambda x: x["score"], reverse=True)

    return ranked[:top_k]