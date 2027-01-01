import csv
import sqlite3

# Step 1: Connect to the SQLite database
connection = sqlite3.connect("books.db")
cursor = connection.cursor()

print("Database connected successfully!")

# Step 2: Create a users table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
)
""")

print("Users table created successfully!")

# Step 3: Open and read the CSV file
with open("users.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    # Step 4: Insert CSV records into SQLite
    for row in reader:
        cursor.execute(
            "INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

# Step 5: Save changes
connection.commit()

print("CSV data inserted successfully!")

# Step 6: Display stored records
cursor.execute("SELECT * FROM users")

records = cursor.fetchall()

print("\nUser Information Stored in Database:\n")

for record in records:
    print(record)

# Step 7: Close database connection
connection.close()

print("\nDatabase connection closed.")