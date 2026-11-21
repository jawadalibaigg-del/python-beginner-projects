"""
Rock Paper Scissors Game
========================
A classic Rock Paper Scissors game against the computer.

Features:
- Play as many rounds as you like
- Score tracking (wins, losses, draws)
- Input validation so typos don't crash the game
- A --simulate mode that plays rounds automatically (useful for testing)

How to run:
    python rock_paper_scissors.py            # interactive game
    python rock_paper_scissors.py --simulate 5   # auto-play 5 rounds
"""

import random
import sys

CHOICES = ("rock", "paper", "scissors")

# What beats what: the key beats the value.
BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}

# Shortcuts so the player can type "r", "p" or "s".
SHORTCUTS = {"r": "rock", "p": "paper", "s": "scissors"}


def decide_winner(player, computer):
    """Return 'win', 'lose' or 'draw' for the player's choice."""
    if player == computer:
        return "draw"
    if BEATS[player] == computer:
        return "win"
    return "lose"


def normalise_choice(raw):
    """Turn raw user input into a valid choice, or None if invalid."""
    text = raw.strip().lower()
    if text in CHOICES:
        return text
    return SHORTCUTS.get(text)


def play_round(player_choice, computer_choice=None):
    """Play one round and return (result, computer_choice)."""
    if computer_choice is None:
        computer_choice = random.choice(CHOICES)
    return decide_winner(player_choice, computer_choice), computer_choice


def simulate(rounds, seed=42):
    """Play a number of rounds automatically and print the results."""
    random.seed(seed)
    score = {"win": 0, "lose": 0, "draw": 0}
    for number in range(1, rounds + 1):
        player = random.choice(CHOICES)
        result, computer = play_round(player)
        score[result] += 1
        print(f"Round {number}: you chose {player}, computer chose {computer} -> {result}")
    print(f"\nFinal score after {rounds} rounds: {score}")
    return score


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--simulate":
        try:
            rounds = int(sys.argv[2]) if len(sys.argv) > 2 else 5
        except ValueError:
            print("Usage: python rock_paper_scissors.py --simulate <number of rounds>")
            return
        simulate(rounds)
        return

    print("Welcome to Rock Paper Scissors!")
    print("Type rock, paper or scissors (or r / p / s). Type 'quit' to stop.\n")

    score = {"win": 0, "lose": 0, "draw": 0}
    round_number = 0

    while True:
        raw = input(f"Round {round_number + 1} - your choice: ")
        if raw.strip().lower() in ("quit", "q", "exit"):
            break

        player = normalise_choice(raw)
        if player is None:
            print("Invalid choice. Please type rock, paper or scissors.\n")
            continue

        round_number += 1
        result, computer = play_round(player)
        score[result] += 1
        print(f"Computer chose {computer}. You {result}!")
        print(f"Score - You: {score['win']}  Computer: {score['lose']}  Draws: {score['draw']}\n")

    print("Thanks for playing!")
    print(f"Final score - You: {score['win']}  Computer: {score['lose']}  Draws: {score['draw']}")
    if score["win"] > score["lose"]:
        print("You won the game! Well played.")
    elif score["win"] < score["lose"]:
        print("The computer won this time. Try again!")
    else:
        print("It ended in a tie!")


if __name__ == "__main__":
    main()
