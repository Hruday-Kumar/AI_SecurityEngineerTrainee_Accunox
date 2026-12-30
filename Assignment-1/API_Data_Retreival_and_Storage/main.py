from api import fetch_books
from database import (create_database,insert_books,display_books)

def main():
    print("API Data Retrieval and Storage")
    create_database()
    print("\nFetching books from API...")
    books = fetch_books()
    if books:
        print("Books fetched successfully!")
        # Store books in SQLite
        insert_books(books)
        print("Books stored in database!")
        # Display stored books
        display_books()
    else:
        print("No books retrieved from API.")
        
if __name__ == "__main__":

    main()