# Python API & SQLite Data Pipeline

A Python-based data pipeline demonstrating REST API integration, data extraction, processing, visualization, and storage using SQLite.

This project focuses on working with external APIs, handling structured data, performing basic data analysis, and managing records in a relational database.

## Project Overview

The project consists of three tasks:

### 1. Book Data Extraction and Storage
- Retrieved book information from the Open Library REST API.
- Extracted book titles, authors, and publication years.
- Stored the retrieved records in an SQLite database.
- Retrieved and displayed stored book records using SQL queries.

### 2. Student Test Score Analysis
- Retrieved student test scores from a REST API.
- Processed API response data using Pandas.
- Calculated the average student score.
- Created a bar chart using Matplotlib to visualize individual student scores.

### 3. CSV Data Processing and SQLite Storage
- Read user information from a CSV file.
- Created a users table in SQLite.
- Inserted user names and email addresses into the database.
- Retrieved and displayed the stored records.

## Technologies Used

- **Programming Language:** Python
- **API Integration:** REST API, Requests
- **Data Processing:** Pandas, CSV
- **Database:** SQLite
- **Data Visualization:** Matplotlib

## Sample Outputs

### 1. Books API Integration

```text
API connection successful!

Books successfully stored!

Books Retrieved from Database:

(11, 'Learning Python', 'Mark Lutz', 1999)
(12, 'Python For Data Analysis', 'Wes McKinney', 2012)
(13, 'Fluent Python', 'Luciano Ramalho', 2015)
(14, 'Black Hat Python', ...)
```

### 2. Student Test Score Analysis

```text
API connection successful!

Student Test Scores:

          student_name  score
0          Kenton Conn    914
1        Kiara Schaden    563
2       Ardella Ruecker    128
3           Reta Olson    524
4  Brant Keeling-Thiel    965
5     Stephan Jenkins    414
6        Vinnie Larkin    446
7  Alexandria MacGyver    843
8          Willa Stark     84
9          Adele Jerde    353

Average Student Score: 523.4
```

A bar chart is also generated using Matplotlib to visualize individual student scores.

### 3. CSV to SQLite

```text
Database connected successfully!
Users table created successfully!
CSV data inserted successfully!

User Information Stored in Database:

(1, 'Rahul Sharma', 'rahul@gmail.com')
(2, 'Priya Patel', 'priya@gmail.com')
(3, 'Amit Kumar', 'amit@gmail.com')
(4, 'Sneha Rao', 'sneha@gmail.com')
(5, 'Ananya Singh', 'ananya@gmail.com')

Database connection closed.
```

**Note:** API-generated book and student records may vary between executions. The outputs above are examples from successful test runs.

## Project Structure

```text
python-api-sqlite-data-pipeline/
│
├── README.md
├── task1_books_api.py
├── task2_student_scores.py
├── task3_csv_to_sqlite.py
└── users.csv
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/rajrajeshwari2003/python-api-sqlite-data-pipeline.git
```

### 2. Navigate to the Project Directory

```bash
cd python-api-sqlite-data-pipeline
```

### 3. Install Dependencies

```bash
pip install requests pandas matplotlib
```

### 4. Run the Python Scripts

**Book API and SQLite:**

```bash
python task1_books_api.py
```

**Student Score Analysis:**

```bash
python task2_student_scores.py
```

**CSV to SQLite:**

```bash
python task3_csv_to_sqlite.py
```

## Database Operations

The project uses SQLite to store and retrieve structured information.

Two tables are created:

- `books` – Stores book titles, authors, and publication years.
- `users` – Stores user names and email addresses.

The database is created locally when the Python scripts are executed.

## Key Learning Outcomes

- Working with external REST APIs.
- Handling JSON responses in Python.
- Processing structured data using Pandas.
- Reading CSV files using Python.
- Performing SQLite database operations.
- Executing SQL queries to retrieve records.
- Visualizing data using Matplotlib.

## Author

**Rajrajeshwari Khatawate**

- GitHub: https://github.com/rajrajeshwari2003
- LinkedIn: https://www.linkedin.com/in/rajrajeshwari-khatawate/
- Portfolio: https://rajrajeshwari2003.github.io

---

*This project was developed as a hands-on exercise in Python programming, API integration, data processing, and database management.*
