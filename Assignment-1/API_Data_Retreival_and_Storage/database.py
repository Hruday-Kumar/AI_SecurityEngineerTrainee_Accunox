import sqlite3

def create_database():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS books (id INTEGER PRIMARY KEY AUTOINCREMENT,title TEXT,author TEXT,year INTEGER)""")
    conn.commit()
    conn.close()

def insert_books(books):
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.executemany("""
        INSERT INTO books (title, author, year)VALUES (?, ?, ?)""", books)
    conn.commit()
    conn.close()

def display_books():
    conn = sqlite3.connect("books.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()
    print("\n========== BOOK DETAILS ==========")
    for book in records:
        print("ID:", book[0])
        print("Title:", book[1])
        print("Author:", book[2])
        print("Publication Year:", book[3])
    conn.close()