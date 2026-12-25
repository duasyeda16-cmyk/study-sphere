
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/subjects")
def subjects():
    return render_template("subjects.html")

@app.route("/notes")
def notes():
    return render_template("notes.html")

@app.route("/assignments")
def assignment():
    return render_template("assignment.html")

@app.route("/quiz")
def quiz():
    return render_template("quiz.html")

@app.route("/studyplanner")
def studyplanner():
    return render_template("studyplanner.html")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
