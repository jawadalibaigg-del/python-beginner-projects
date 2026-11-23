"""Quiz Game - a multiple-choice quiz with score tracking.

Run it and answer 10 questions on science, history, geography and
general knowledge. Your score is shown at the end, and you can play
again as many times as you like.

Usage:
    python quiz_game.py            # interactive quiz
    python quiz_game.py --demo     # auto-plays with correct answers (demo)
"""

import random
import sys

QUESTIONS = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["Lahore", "Karachi", "Islamabad", "Peshawar"],
        "answer": 2,
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Venus", "Jupiter", "Saturn", "Mars"],
        "answer": 3,
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["CO2", "H2O", "O2", "NaCl"],
        "answer": 1,
    },
    {
        "question": "Who wrote the play Romeo and Juliet?",
        "options": ["Charles Dickens", "William Shakespeare", "Jane Austen", "Mark Twain"],
        "answer": 1,
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic Ocean", "Indian Ocean", "Arctic Ocean", "Pacific Ocean"],
        "answer": 3,
    },
    {
        "question": "How many sides does a hexagon have?",
        "options": ["5", "6", "7", "8"],
        "answer": 1,
    },
    {
        "question": "Which organ pumps blood around the human body?",
        "options": ["Liver", "Brain", "Heart", "Lung"],
        "answer": 2,
    },
    {
        "question": "In which year did humans first land on the Moon?",
        "options": ["1959", "1969", "1975", "1981"],
        "answer": 1,
    },
    {
        "question": "What is the longest river in the world?",
        "options": ["Amazon", "Yangtze", "Nile", "Mississippi"],
        "answer": 2,
    },
    {
        "question": "Which gas do plants absorb from the air for photosynthesis?",
        "options": ["Oxygen", "Nitrogen", "Hydrogen", "Carbon dioxide"],
        "answer": 3,
    },
    {
        "question": "What is 15 x 4?",
        "options": ["45", "50", "60", "75"],
        "answer": 2,
    },
    {
        "question": "Which country is home to the kangaroo?",
        "options": ["India", "Brazil", "Australia", "South Africa"],
        "answer": 2,
    },
]

LETTERS = ["A", "B", "C", "D"]


def ask_question(question_data, number, total, demo=False):
    """Ask one question and return True if the answer was correct."""
    print(f"\nQuestion {number}/{total}: {question_data['question']}")
    for letter, option in zip(LETTERS, question_data["options"]):
        print(f"  {letter}. {option}")

    correct_letter = LETTERS[question_data["answer"]]

    if demo:
        # Demo mode: answer correctly on purpose, no input needed.
        user_letter = correct_letter
        print(f"Your answer: {user_letter} (demo)")
    else:
        while True:
            user_letter = input("Your answer (A-D): ").strip().upper()
            if user_letter in LETTERS:
                break
            print("Please type A, B, C or D.")

    if user_letter == correct_letter:
        print("Correct!")
        return True

    print(f"Wrong! The correct answer was {correct_letter}. "
          f"{question_data['options'][question_data['answer']]}")
    return False


def grade(score, total):
    """Return a short message based on the score."""
    percentage = score / total * 100
    if percentage == 100:
        return "Perfect score! You are a quiz champion!"
    if percentage >= 80:
        return "Excellent work!"
    if percentage >= 60:
        return "Good job!"
    if percentage >= 40:
        return "Not bad - keep practising!"
    return "Better luck next time - try again!"


def play_round(demo=False):
    """Play one full round of the quiz and return the score."""
    questions = random.sample(QUESTIONS, 10)
    score = 0
    for number, question_data in enumerate(questions, start=1):
        if ask_question(question_data, number, len(questions), demo=demo):
            score += 1
    print(f"\nYour final score: {score}/{len(questions)}")
    print(grade(score, len(questions)))
    return score


def main():
    demo = "--demo" in sys.argv
    print("=== Welcome to the Quiz Game! ===")
    print("Answer 10 multiple-choice questions (A, B, C or D).")

    while True:
        play_round(demo=demo)
        if demo:
            break
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing! Goodbye.")
            break


if __name__ == "__main__":
    main()
