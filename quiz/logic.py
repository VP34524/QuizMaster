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


def calculate_score(user_answers, correct_answers):
    score = 0
    total_questions = len(correct_answers)

    #compare user answers with correct answers and calculate score
    for index in range(total_questions):

        correct_answer = correct_answers[index]
        user_answer = user_answers.get(f"question_{index}")

        if user_answer == correct_answer:
            score += 1

    incorrect_answers = total_questions - score

    if total_questions >0:
        percentage = (score / total_questions) * 100
    else:
        percentage = 0

    return{
        "score": score,
        "incorrect_answers": incorrect_answers,
        "total_questions": total_questions,
        "percentage": round(percentage, 2)
    }