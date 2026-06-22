"""
Live research tool.

This grounds the council's debate in real information instead of pure
LLM speculation -- e.g. if the decision mentions a company, city, or
salary figure, a quick search can surface something genuinely relevant.

Uses DuckDuckGo via the `ddgs` package because it needs no API key,
which keeps this project runnable without yet another signup. Swap in
Tavily or SerpAPI here if you want more reliable, structured results
for a production version -- the rest of the graph doesn't care.
"""

from ddgs import DDGS


def research_topic(query: str, max_results: int = 4) -> str:
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
    except Exception as exc:  
        return f"(web research unavailable right now: {exc})"

    if not results:
        return "(no relevant results found)"

    notes = [f"- {r.get('title', '')}: {r.get('body', '')}" for r in results]
    return "\n".join(notes)
