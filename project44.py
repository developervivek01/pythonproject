"""DAY 44 - Flask To-Do List"""

from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)
tasks = []

# the top part of the page
PAGE = """
<h1>My To-Do List</h1>
<form method="post" action="/add">
    <input name="task">
    <button>Add</button>
</form>
"""


@app.route("/")
def home():
    html = PAGE
    for i in range(len(tasks)):
        link = f"/delete/{i}"
        html += f"<p>{tasks[i]} "
        html += f"<a href='{link}'>X</a></p>"
    return html


@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    if task != "":
        tasks.append(escape(task))
    return redirect("/")


@app.route("/delete/<int:i>")
def delete(i):
    if i < len(tasks):
        tasks.pop(i)
    return redirect("/")


app.run(debug=True)