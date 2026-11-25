# Tic Tac Toe Game

A classic two-player Tic Tac Toe game that runs in the terminal. Players take turns placing **X** and **O** on a 3×3 board. The first player to get three marks in a row, column, or diagonal wins — if the board fills up with no winner, it is a draw.

## Features

- Two-player game (X vs O) with names
- Board positions numbered 1–9 like a phone keypad
- Input validation: rejects letters, out-of-range numbers, and taken spots
- Automatic win detection for all 8 winning lines
- Draw detection when the board is full
- Clean board display after every move

## How to Run

```bash
python tic_tac_toe.py
```

Then type a number from 1 to 9 to place your mark. The board layout is:

```
 7 | 8 | 9
 4 | 5 | 6
 1 | 2 | 3
```

## Example

```
        TIC TAC TOE
========================================
Player 1, enter your name (you are X): Jawad
Player 2, enter your name (you are O): Ali

   |   |
---+---+---
   | X |
---+---+---
   |   |
```

## What Was Learned

- **Lists** — the board is a list of 9 strings, one per square
- **Tuples** — the 8 winning lines are stored as tuples of positions
- **Functions** — each job (printing, checking a win, reading a move) is its own function
- **Loops** — `while True` keeps the game going until someone wins or the board is full
- **Input validation** — checking the player's input before using it
- **`if __name__ == "__main__"`** — runs the game only when the file is run directly
