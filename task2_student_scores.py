import os
import requests
import pandas as pd
import matplotlib.pyplot as plt

# API endpoint
url = "https://api.mockapi.com/students"

# API key is read from an environment variable
headers = {
    "x-api-key": os.environ["API_KEY"]

}

try:
    # Fetch student data from API
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()

    # Extract student records
    students = response.json()["data"]

    print("API connection successful!")
    print("\nStudent Test Scores:\n")

    # Convert API data into DataFrame
    df = pd.DataFrame(students)

    # Display student details
    print(df[["student_name", "score"]])

    # Calculate average score
    average_score = df["score"].mean()

    print("\nAverage Student Score:", round(average_score, 2))

        # Display average score
    print("\nAverage Student Score:", round(average_score, 2))

    # Create bar chart
    plt.figure(figsize=(10, 6))

    plt.bar(df["student_name"], df["score"])

    plt.xlabel("Student Name")
    plt.ylabel("Test Score")
    plt.title("Student Test Scores")

    plt.xticks(rotation=45, ha="right")

    plt.tight_layout()

    # Display chart
    plt.show()

except requests.exceptions.RequestException as error:
    print("API connection failed:", error)

except (KeyError, TypeError) as error:
    print("Unexpected API response format:", error)
