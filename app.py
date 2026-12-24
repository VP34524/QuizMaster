# Quiz Game

from quiz.api import fetch_questions
from quiz.logic import prepare_questions
from flask import Flask, render_template, Request, request, session
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

raw_questions = fetch_questions()
questions = prepare_questions(raw_questions)

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")  # Replace with a secure key

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/quiz")
def start_quiz():
    raw_questions = fetch_questions()
    questions = prepare_questions(raw_questions)

    #stores correct answers in session for later use
    session["correct_answers"] = [question["correct_answer"] for question in questions]

    #store total number of questions in session for later use
    session["total_questions"] = len(questions)

    return render_template("quiz.html", questions=questions)

@app.route("/submit", methods=["POST"])
def submit_answers():
    total_questions = session.get("total_questions", 0)
    if total_questions == 0:
        return "No active quiz session found. Please start a new quiz."

    user_answers= {}

    #Capture answers submitted by the user
    for index in range(total_questions):
        answer = request.form.get(f"question-{index}")
        if not answer:
            return f"Answer for question {index + 1} is missing. Please answer all questions."

        user_answers[f"question_{index}"] = answer

    #store submitted answers in session for later use
    session["user_answers"] = user_answers
    return render_template("answers_submitted.html",
                           user_answers=user_answers)
if __name__ == "__main__":
    app.run(debug = True)