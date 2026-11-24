# Hangman Game

The classic word-guessing game, written in Python. The computer picks a secret word from one of four categories — animals, programming, food or countries — and you guess it one letter at a time. Every wrong guess draws another part of the hangman. Guess the whole word before the drawing is complete and you win!

## Features

- 40 secret words across 4 categories, picked at random each round
- ASCII-art hangman that grows with every wrong guess (6 lives)
- Input validation: rejects anything that is not a single letter, and warns you about repeated guesses
- Live display of the word's progress, your guessed letters and lives left
- Win/loss score kept across rounds, with a play-again prompt
- `--demo` mode that plays a full round automatically (useful for testing)

## How to run

```bash
python hangman_game.py
```

For an automatic demo round:

```bash
python hangman_game.py --demo
```

No extra packages are needed — the game uses only the Python standard library.

## Example

```
=== Welcome to Hangman! ===
Guess the secret word one letter at a time before the hangman is complete.

Category: animals
The word has 8 letters. You have 6 lives.

Word: _ _ _ _ _ _ _ _
Guessed letters: none
Lives left: 6
Guess a letter: e
Good guess! 'e' is in the word.

Word: e _ e _ _ _ _ _
...
You WIN! The word was 'elephant'.
```

## What I learned

- Using `random.choice` to pick words and categories
- Tracking game state with sets (`guessed` letters) and counters (`wrong` guesses)
- Validating user input with `str.isalpha()` and length checks
- Building ASCII art with multi-line strings and indexing a list of stages
- Writing functions that take `input`/`print` as arguments so the game can be tested automatically in demo mode
