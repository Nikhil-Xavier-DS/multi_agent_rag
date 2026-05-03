from ddgs import DDGS


def web_search_tool(query, max_results=5):

    results = []

    with DDGS() as ddgs:
        for r in ddgs.text(query, max_results=max_results):

            title = r.get("title", "")
            snippet = r.get("body", "")
            url = r.get("href", "")

            # ❌ HARD FILTER junk results
            if not snippet:
                continue

            if len(snippet) < 40:
                continue

            if "redirect" in snippet.lower():
                continue

            if "../" in snippet:
                continue

            results.append({
                "text": f"{title}. {snippet}",
                "source": url
            })

    return results