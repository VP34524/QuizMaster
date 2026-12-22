# Quiz Game

from quiz.api import fetch_questions
from quiz.logic import prepare_questions
from flask import Flask, render_template, Request

raw_questions = fetch_questions()
questions = prepare_questions(raw_questions)

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")
if __name__ == "__main__":
    app.run(debug = True)