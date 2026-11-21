# Rock Paper Scissors Game

A classic Rock Paper Scissors game against the computer, written in pure
Python (standard library only — nothing to install).

## Features

- Play as many rounds as you like
- Live score tracking (wins, losses, draws)
- Input validation — typos and shortcuts (`r` / `p` / `s`) are handled
- A `--simulate` mode that auto-plays rounds, handy for testing
- A final summary that tells you who won overall

## How to run

Interactive game:

```bash
python rock_paper_scissors.py
```

Auto-play 5 rounds (no input needed):

```bash
python rock_paper_scissors.py --simulate 5
```

## How to play

Type `rock`, `paper` or `scissors` (or just `r`, `p` or `s`) each round.
Type `quit` when you want to stop and see the final score.

The rules are the usual ones:

- Rock beats scissors
- Scissors beats paper
- Paper beats rock
- Same choice is a draw

## What was learned

- Dictionaries for game rules (`BEATS` maps each choice to the one it beats)
- Functions that return values, so the game logic can be tested without input
- Input validation with `.strip()` and `.lower()`
- `random.choice()` and `random.seed()` for the computer's moves
- Command-line arguments with `sys.argv`
