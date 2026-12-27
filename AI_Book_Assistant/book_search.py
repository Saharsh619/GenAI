
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GOOGLE_BOOKS_API_KEY")


def search_books(topic: str):
    if not API_KEY:
        print("Error: Google Books API key not found in .env file.")
        return []

    url = "https://www.googleapis.com/books/v1/volumes"

    params = {
        "q": topic,
        "maxResults": 10,
        "printType": "books",
        "key": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=15)

        if response.status_code == 429:
            print("Error: API rate limit exceeded.")
            print("Please check your Google Books API quota.")
            return []

        response.raise_for_status()

        data = response.json()
        books = []

        for item in data.get("items", []):
            volume_info = item.get("volumeInfo", {})

            book = {
                "title": volume_info.get("title", "Unknown Title"),
                "authors": volume_info.get("authors", ["Unknown Author"]),
                "description": volume_info.get(
                    "description",
                    "No description available"
                ),
                "rating": volume_info.get("averageRating", "Not rated"),
                "link": volume_info.get("infoLink", "")
            }

            books.append(book)

        return books

    except requests.exceptions.RequestException as error:
        print("API Error:", error)
        return []


if __name__ == "__main__":
    print("Google Books API Key Loaded:", bool(API_KEY))

    results = search_books("Python programming")

    if results:
        for index, book in enumerate(results[:3], start=1):
            print(f"\n{'=' * 40}")
            print(f"Book {index}")
            print(f"{'=' * 40}")
            print("Title:", book["title"])
            print("Author:", book["authors"])
            print("Rating:", book["rating"])
            print("Description:", book["description"][:200])
            print("Link:", book["link"])
    else:
        print("\nNo books found.")
