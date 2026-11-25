"""
Tic Tac Toe Game — a classic two-player game in the terminal.

Two players take turns placing X and O on a 3x3 grid.
The first player to get three of their marks in a row,
column, or diagonal wins. If the board fills up with no
winner, the game is a draw.
"""

# The board is a list of 9 strings: " " (empty), "X" or "O".
# Positions are numbered 1-9 like a phone keypad:
#   7 | 8 | 9
#   4 | 5 | 6
#   1 | 2 | 3
# Index 0 of the list is never used so that board[1] is position 1.
board = [" "] * 10

# The winning lines: every row, column and diagonal on the board.
WINNING_LINES = [
    (7, 8, 9),  # top row
    (4, 5, 6),  # middle row
    (1, 2, 3),  # bottom row
    (7, 4, 1),  # left column
    (8, 5, 2),  # middle column
    (9, 6, 3),  # right column
    (7, 5, 3),  # diagonal top-left to bottom-right
    (9, 5, 1),  # diagonal top-right to bottom-left
]


def print_board():
    """Draw the current board on the screen."""
    print()
    print(f" {board[7]} | {board[8]} | {board[9]} ")
    print("---+---+---")
    print(f" {board[4]} | {board[5]} | {board[6]} ")
    print("---+---+---")
    print(f" {board[1]} | {board[2]} | {board[3]} ")
    print()


def is_space_free(position):
    """Return True if nobody has played on this position yet."""
    return board[position] == " "


def check_winner(mark):
    """Return True if the player with this mark has three in a row."""
    for a, b, c in WINNING_LINES:
        if board[a] == mark and board[b] == mark and board[c] == mark:
            return True
    return False


def is_board_full():
    """Return True when every position from 1 to 9 is taken."""
    for position in range(1, 10):
        if is_space_free(position):
            return False
    return True


def get_player_move(player_name, mark):
    """Ask the player for a position until they give a valid, free one."""
    while True:
        choice = input(f"{player_name} ({mark}), choose a position (1-9): ").strip()
        if not choice.isdigit():
            print("Please type a number from 1 to 9.")
            continue
        position = int(choice)
        if position < 1 or position > 9:
            print("That number is not on the board. Pick 1 to 9.")
            continue
        if not is_space_free(position):
            print("That spot is already taken. Pick another one.")
            continue
        return position


def play_game():
    """Run one full game of Tic Tac Toe."""
    print("=" * 40)
    print("        TIC TAC TOE")
    print("=" * 40)
    print("Positions are numbered like a phone keypad:")
    print(" 7 | 8 | 9")
    print(" 4 | 5 | 6")
    print(" 1 | 2 | 3")

    player1 = input("\nPlayer 1, enter your name (you are X): ").strip() or "Player 1"
    player2 = input("Player 2, enter your name (you are O): ").strip() or "Player 2"

    current_player = player1
    current_mark = "X"

    while True:
        print_board()
        position = get_player_move(current_player, current_mark)
        board[position] = current_mark

        if check_winner(current_mark):
            print_board()
            print(f"🎉 {current_player} ({current_mark}) wins! Congratulations!")
            break

        if is_board_full():
            print_board()
            print("It's a draw! Nobody wins this time.")
            break

        # Switch turns: X becomes O and the other player plays next.
        if current_mark == "X":
            current_mark = "O"
            current_player = player2
        else:
            current_mark = "X"
            current_player = player1


if __name__ == "__main__":
    play_game()
