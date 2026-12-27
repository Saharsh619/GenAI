
from langchain_core.tools import tool
from book_search import search_books


@tool
def search_google_books(topic: str) -> list[dict]:
    """Search Google Books API for books related to a given topic.

    Use this tool when the user wants to find, discover, or get
    recommendations for books on a particular subject.
    """
    books = search_books(topic)
    return books

if __name__ == "__main__":
    result = search_google_books.invoke({"topic": "Machine Learning"})
    print(result)
