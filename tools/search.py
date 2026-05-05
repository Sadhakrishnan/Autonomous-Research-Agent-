from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper

def get_web_search_tool():
    """
    Returns a tool for performing web searches using DuckDuckGo.
    """
    wrapper = DuckDuckGoSearchAPIWrapper(max_results=5)
    search = DuckDuckGoSearchRun(api_wrapper=wrapper)
    return search

def search_web(query: str):
    """
    Perform a web search and return the results as a string.
    """
    search = get_web_search_tool()
    return search.run(query)

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        print(f"Searching for: {query}")
        print(search_web(query))
    else:
        print("Please provide a search query.")
