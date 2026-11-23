# Quiz Game

A multiple-choice quiz game written in Python. Answer 10 questions on science, history, geography and general knowledge, get your score at the end, and play again as many times as you like.

## Features

- 12 questions in the question bank — 10 are picked at random each round, so no two games are the same
- Multiple-choice answers (A, B, C or D) with input validation
- Instant feedback after each answer, showing the correct answer when you get it wrong
- A final score with a message based on how well you did
- Play again as many times as you like
- `--demo` mode that plays a full round automatically (useful for testing)

## How to run

```bash
python quiz_game.py
```

## Example

```
=== Welcome to the Quiz Game! ===
Answer 10 multiple-choice questions (A, B, C or D).

Question 1/10: What is the capital of Pakistan?
  A. Lahore
  B. Karachi
  C. Islamabad
  D. Peshawar
Your answer (A-D): C
Correct!

...

Your final score: 8/10
Excellent work!

Play again? (y/n): n
Thanks for playing! Goodbye.
```

## What I learned

- Storing structured data in a list of dictionaries
- Picking random items without repeats using `random.sample`
- Using `while True` loops with `break` for input validation
- Splitting a program into functions (`ask_question`, `play_round`, `grade`)
- Reading command-line arguments with `sys.argv`
- Using `zip` to pair letters with answer options
