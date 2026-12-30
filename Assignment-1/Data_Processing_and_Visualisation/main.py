import requests
import pandas as pd
import matplotlib.pyplot as plt

url="https://api.slingacademy.com/v1/sample-data/files/student-scores.json"
response=requests.get(url, timeout=30)

if response.status_code == 200:
    data = response.json()
    df = pd.DataFrame(data)
    df = df[["first_name","math_score","physics_score","chemistry_score"]]
    df["average"] = df[["math_score", "physics_score", "chemistry_score"]].mean(axis=1)
    print("\nSTUDENT TEST SCORES")
    print(df.head(10))
    overall_average = df["average"].mean()
    print("\nOverall Average Score:", round(overall_average, 2))
    chart_data = df.head(10)
    plt.figure(figsize=(12, 6))
    plt.bar(
        chart_data["first_name"],
        chart_data["average"],
        color="red"
    )
    plt.axhline(
        y=overall_average,
        color="red",
        linestyle="--",
        label=f"Overall Average: {overall_average:.2f}"
    )
    plt.xlabel("Student Names")
    plt.ylabel("Average Scores")
    plt.title("Student Performance Analysis")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()

else:
    print("Error:", response.status_code)