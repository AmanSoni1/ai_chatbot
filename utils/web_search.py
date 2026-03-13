from langchain_community.tools import DuckDuckGoSearchRun

def web_search(query: str):
    """Perform a web search using DuckDuckGo"""

    try:
        search = DuckDuckGoSearchRun()
        results = search.run(query)
        return results

    except Exception as e:
        return f"Web search error: {str(e)}"