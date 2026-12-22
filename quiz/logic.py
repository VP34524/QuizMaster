import html
import random

def prepare_questions(raw_questions):
    prepared_questions = []
    for item in raw_questions:
        question = {
            "question": html.unescape(item['question']),
            "options": [html.unescape(item["correct_answer"]), *[html.unescape(option) for option in item["incorrect_answers"]]],
            "correct_answer": html.unescape(item['correct_answer']),
        }
        random.shuffle(question["options"])
        prepared_questions.append(question)
    return prepared_questions