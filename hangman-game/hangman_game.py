"""Hangman Game — a classic word-guessing game.

The computer picks a secret word and you have to guess it one letter
at a time. Every wrong guess draws one more part of the hangman — run
out of lives and the game is over.

Run normally for an interactive game, or with --demo to watch a full
round play itself (useful for testing).
"""

import random
import sys

# Word bank grouped by category.
WORDS = {
    "animals": [
        "elephant", "giraffe", "penguin", "dolphin", "kangaroo",
        "crocodile", "butterfly", "octopus", "leopard", "hamster",
    ],
    "programming": [
        "python", "variable", "function", "compiler", "keyboard",
        "database", "algorithm", "internet", "software", "debugging",
    ],
    "food": [
        "pizza", "chocolate", "sandwich", "spaghetti", "pancakes",
        "popcorn", "avocado", "biscuit", "noodles", "cupcake",
    ],
    "countries": [
        "pakistan", "canada", "brazil", "japan", "egypt",
        "turkey", "france", "australia", "norway", "mexico",
    ],
}

# Hangman drawings: index = number of wrong guesses so far.
STAGES = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========""",
]

MAX_WRONG = len(STAGES) - 1


def pick_word():
    """Pick a random category and word."""
    category = random.choice(list(WORDS))
    word = random.choice(WORDS[category])
    return category, word


def display_word(word, guessed):
    """Show the word with unguessed letters as underscores."""
    return " ".join(letter if letter in guessed else "_" for letter in word)


def play_round(word, category, input_func=input, print_func=print):
    """Play one round. Returns True if the player won."""
    guessed = set()
    wrong = 0

    print_func(f"\nCategory: {category}")
    print_func(f"The word has {len(word)} letters. You have {MAX_WRONG} lives.")
    print_func(STAGES[0])

    while wrong < MAX_WRONG:
        print_func(f"\nWord: {display_word(word, guessed)}")
        print_func(f"Guessed letters: {', '.join(sorted(guessed)) or 'none'}")
        print_func(f"Lives left: {MAX_WRONG - wrong}")

        guess = input_func("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print_func("Please enter a single letter (a-z).")
            continue
        if guess in guessed:
            print_func(f"You already guessed '{guess}'. Try another letter.")
            continue

        guessed.add(guess)

        if guess in word:
            print_func(f"Good guess! '{guess}' is in the word.")
            if all(letter in guessed for letter in word):
                print_func(f"\nWord: {display_word(word, guessed)}")
                print_func(f"You WIN! The word was '{word}'.")
                return True
        else:
            wrong += 1
            print_func(f"Sorry, '{guess}' is not in the word.")
            print_func(STAGES[wrong])

    print_func(f"\nGame over! The word was '{word}'.")
    return False


def demo_round():
    """Play a full round automatically with scripted guesses."""
    category, word = "animals", "elephant"
    print("=== Hangman Game (demo mode) ===")
    print("Playing an automatic round so you can see how it works.")
    guesses = iter(["e", "x", "l", "p", "h", "a", "n", "t"])
    return play_round(
        word, category, input_func=lambda prompt="": next(guesses)
    )


def main():
    print("=== Welcome to Hangman! ===")
    print("Guess the secret word one letter at a time before the hangman is complete.")

    if "--demo" in sys.argv:
        demo_round()
        return

    wins = 0
    games = 0
    while True:
        games += 1
        category, word = pick_word()
        if play_round(word, category):
            wins += 1
        print(f"\nScore: {wins} win(s) out of {games} game(s).")
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing Hangman. Goodbye!")
            break


if __name__ == "__main__":
    main()
