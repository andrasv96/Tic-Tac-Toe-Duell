# Tic-Tac-Toe-Duell

A two-player, command-line Tic-Tac-Toe game written in Python.

## Requirements

- Python 3
- No third-party packages are required.

## Run the game

Open a terminal in the project directory and run:

```shell
python main.py
```

## How to play

1. Player **x** goes first. Players then alternate between **x** and **o**.
2. At each turn, enter a row and a column when prompted. Both values must be between `0` and `2`.
   - Row `0` is the top row; row `2` is the bottom row.
   - Column `0` is the left column; column `2` is the right column.
3. If an entry is not a number or is outside the allowed range, the game asks you to enter a selection again.
4. If the selected square is already occupied, choose another square.
5. The first player to make a complete row, column, or diagonal wins. If the board fills with no winner, the game ends in a draw.

## Run the tests

Run the unit tests from the project directory:

```shell
python -m unittest -v
```

The tests use Python's built-in `unittest` framework and cover board creation, alternating markers, wins in rows, columns, and both diagonals, draws, occupied squares, and input handling. Input tests include non-numeric row and column values, out-of-range values (`-1` and `3`), and a console game flow that retries an invalid or occupied selection.

## Activity diagram

Open [tictactoeduell_activity.uxf](./tictactoeduell_activity.uxf) in VS Code with the UMLET extension to view the activity diagram.
