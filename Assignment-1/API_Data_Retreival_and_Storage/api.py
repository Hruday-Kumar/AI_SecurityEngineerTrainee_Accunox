import requests

def fetch_books():
    url = "https://openlibrary.org/subjects/space.json?limit=7"
    res = requests.get(url)
    if res.status_code == 200:
        data = res.json()
        books = []
        for book in data["works"]:
            title = book.get("title", "Untitled")
            authors = book.get("authors", [])
            author = authors[0]["name"] 
            if authors else "Unknown"
            year = book.get("first_publish_year", 0)
            books.append((title, author, year))
        return books

    else:
        print("Error:", res.status_code)
        return []