"""DAY 43 - Student Marks Board"""

from flask import Flask
import pandas as pd

app = Flask(__name__)

# make the table
data = {
    "Name": ["Amit", "Priya", "Rahul",
             "Sneha", "Karan", "Neha"],
    "Maths": [85, 92, 45, 78, 33, 88],
    "Science": [78, 88, 52, 81, 40, 91],
    "English": [90, 85, 60, 74, 55, 79]
}
df = pd.DataFrame(data)

# add Total and Percent columns
subs = ["Maths", "Science", "English"]
df["Total"] = df[subs].sum(axis=1)
df["Percent"] = (df["Total"] / 3).round(2)


@app.route("/")
def home():
    return df.to_html(index=False)


@app.route("/toppers")
def toppers():
    top = df[df["Percent"] >= 80]
    return top.to_html(index=False)


@app.route("/stats")
def stats():
    avg = df[subs].mean().round(2)
    return avg.to_frame("Avg").to_html()


@app.route("/student/<name>")
def student(name):
    row = df[df["Name"] == name.title()]
    if row.empty:
        return "Student not found"
    return row.to_html(index=False)


app.run(debug=True)