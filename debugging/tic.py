#!/usr/bin/python3


def print_board(board):
    """Print the 3x3 Tic-Tac-Toe board."""
    for i, row in enumerate(board):
        print(" | ".join(row))
        if i < len(board) - 1:
            print("-" * 9)


def check_winner(board):
    """Return 'X' or 'O' if there is a winner, otherwise None."""
    for row in board:
        if row[0] != " " and row.count(row[0]) == len(row):
            return row[0]

    for col in range(len(board[0])):
        if (
            board[0][col] != " "
            and board[0][col] == board[1][col] == board[2][col]
        ):
            return board[0][col]

    if board[0][0] != " " and board[0][0] == board[1][1] == board[2][2]:
        return board[0][0]

    if board[0][2] != " " and board[0][2] == board[1][1] == board[2][0]:
        return board[0][2]

    return None


def is_board_full(board):
    """Return True if no empty (' ') cells remain."""
    return all(cell != " " for row in board for cell in row)


def get_valid_index(prompt):
    """Read an integer index in range 0..2, re-prompting on invalid input."""
    while True:
        try:
            value = int(input(prompt))
            if value in (0, 1, 2):
                return value
            print("Invalid input. Enter 0, 1, or 2.")
        except ValueError:
            print("Invalid input. Please enter a number (0, 1, or 2).")


def tic_tac_toe():
    """Run an interactive two-player Tic-Tac-Toe game."""
    board = [[" " for _ in range(3)] for _ in range(3)]
    current_player = "X"

    while True:
        print_board(board)
        row = get_valid_index(
            "Enter row (0, 1, or 2) for player " + current_player + ": "
        )
        col = get_valid_index(
            "Enter column (0, 1, or 2) for player " + current_player + ": "
        )

        if board[row][col] != " ":
            print("That spot is already taken! Try again.")
            continue

        board[row][col] = current_player
        winner = check_winner(board)

        if winner is not None:
            print_board(board)
            print("Player " + winner + " wins!")
            break

        if is_board_full(board):
            print_board(board)
            print("It's a tie!")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    tic_tac_toe()
