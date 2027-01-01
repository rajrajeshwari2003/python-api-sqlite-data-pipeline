import os
import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "https://api.mockapi.com/students"
headers = {
    "x-api-key": os.environ["API_KEY"]

}
try:
    response = requests.get(url, headers=headers, timeout=20)
    response.raise_for_status()
    students = response.json()["data"]
    
    print("API connection successful!")
    print("\nStudent Test Scores:\n")
    
    df = pd.DataFrame(students)
    print(df[["student_name", "score"]])
    
    average_score = df["score"].mean()
    print("\nAverage Student Score:", round(average_score, 2))

    plt.figure(figsize=(10, 6))
    plt.bar(df["student_name"], df["score"])
    plt.xlabel("Student Name")
    plt.ylabel("Test Score")
    plt.title("Student Test Scores")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()

except requests.exceptions.RequestException as error:
    print("API connection failed:", error)

except (KeyError, TypeError) as error:
    print("Unexpected API response format:", error)
