from langchain_core.tools import Tool
from langchain_tavily import TavilySearch
from dotenv import load_dotenv

load_dotenv()

def get_tavily_tool():
    """
    Get Tavily search tool for web search capabilities
    Requires TAVILY_API_KEY in environment or .env file
    """
    try:
        tavily_search = TavilySearch(
            max_results=5,
            include_answer=True
        )
        
        def tavily_search_wrapper(query: str) -> str:
            """Search the web for information"""
            try:
                results = tavily_search.invoke({"query": query})
                if isinstance(results, list):
                    return "\n".join([str(r) for r in results])
                return str(results)
            except Exception as e:
                return f"Search error: {str(e)}"
        
        return Tool(
            name="web_search",
            func=tavily_search_wrapper,
            description="Search the web for current information, news, and facts"
        )
    except Exception as e:
        print(f"Warning: Tavily tool initialization failed. Make sure TAVILY_API_KEY is set. Error: {e}")
        
        def fallback_search(query: str) -> str:
            return "Web search is not configured. Please set TAVILY_API_KEY environment variable."
        
        return Tool(
            name="web_search",
            func=fallback_search,
            description="Web search tool (requires TAVILY_API_KEY configuration)"
        )
