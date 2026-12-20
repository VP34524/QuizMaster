# Quiz Game

questions=(
    "What is the capital of France?",
    "What is 2 + 2?",
    "What is the largest ocean on Earth?",
    "What is the largest planet in our solar system?"
)

options = (
    ("A. London", "B. Berlin", "C. Paris", "D. Madrid"),
    ("A. 3", "B. 4", "C. 5", "D. 6"),
    ("A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"),
    ("A. Jupiter", "B. Saturn", "C. Mars", "D. Venus")
)

answers = ("C", "B", "D", "A")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-------------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter your answer (A, B, C, or D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score +=1
        print("CORRECT!")
        question_num += 1
    else:
        print("WRONG!")
        print(f"{answers[question_num]} is the correct answer.")
        question_num += 1

print("-------------------------")
print("Quiz completed!")
print(f"Your score is: {score}/{len(questions)}")