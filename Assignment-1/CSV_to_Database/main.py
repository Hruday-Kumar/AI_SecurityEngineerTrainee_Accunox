
import csv
import sqlite3

db = sqlite3.connect("users.db")
cursor = db.cursor()
cursor.execute("""CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,email TEXT)""")

with open("users.csv", "r") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
        name = row[0]
        email = row[1]
        cursor.execute("INSERT INTO users (name, email) VALUES (?, ?)",(name, email))
db.commit()
print("User Details:")
cursor.execute("SELECT * FROM users")
for user in cursor.fetchall():
    print(user)
db.close()
print("Data stored successfully!")
