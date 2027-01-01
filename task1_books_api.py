import requests
import sqlite3

# STEP 1: API URL
url = "https://openlibrary.org/search.json?q=python"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

    data = response.json()
    books = data["docs"]

    print("API connection successful!")

    # STEP 2: Connect to SQLite
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    # STEP 3: Create table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            author TEXT,
            publication_year INTEGER
        )
    """)

    # STEP 4: Clear previous records
    cursor.execute("DELETE FROM books")

    # STEP 5: Insert books
    for book in books[:10]:

        title = book.get("title", "Unknown")

        author_list = book.get("author_name", ["Unknown"])
        author = author_list[0] if author_list else "Unknown"

        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT INTO books (title, author, publication_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    # STEP 6: Save records
    connection.commit()

    print("Books successfully stored!")

    # STEP 7: Retrieve records
    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    for record in records:
        print(record)

    connection.close()

except requests.exceptions.ConnectionError:
    print("Internet or DNS connection problem. Cannot reach API.")

except requests.exceptions.Timeout:
    print("API request timed out.")

except requests.exceptions.RequestException as error:
    print("API error:", error)