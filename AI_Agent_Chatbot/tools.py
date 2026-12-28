
from langchain.tools import tool
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools import DuckDuckGoSearchRun


@tool
def calculator(expression: str) -> str:
    """Calculate a mathematical expression."""
    try:
        return str(eval(expression))
    except Exception:
        return "Invalid mathematical expression."


wikipedia = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper()
)


@tool
def wikipedia_search(query: str) -> str:
    """Search Wikipedia for information about a person, place, or topic."""
    return wikipedia.run(query)


search = DuckDuckGoSearchRun()


@tool
def web_search(query: str) -> str:
    """Search the internet for recent information, news, websites, and general queries."""
    return search.run(query)


tools = [
    calculator,
    wikipedia_search,
    web_search
]

