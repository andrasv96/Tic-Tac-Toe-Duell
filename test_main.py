import io
import runpy
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import main


class TicTacToeTests(unittest.TestCase):
    def test_create_board(self):
        board = main.create_board()
        self.assertEqual(board, [
            ["_", "_", "_"],
            ["_", "_", "_"],
            ["_", "_", "_"],
        ])

    def test_select_marker(self):
        self.assertEqual(main.select_marker(0), "x")
        self.assertEqual(main.select_marker(1), "o")
        self.assertEqual(main.select_marker(2), "x")

    def test_row_winner(self):
        board = [
            ["x", "x", "x"],
            ["_", "o", "o"],
            ["_", "_", "o"],
        ]
        self.assertEqual(main.check_for_winner(board), ("x has won!", True))

    def test_column_winner(self):
        board = [
            ["o", "x", "_"],
            ["o", "x", "_"],
            ["o", "_", "x"],
        ]
        self.assertEqual(main.check_for_winner(board), ("o has won!", True))

    def test_both_diagonals(self):
        descending = [
            ["x", "o", "_"],
            ["_", "x", "o"],
            ["_", "_", "x"],
        ]
        ascending = [
            ["_", "o", "x"],
            ["_", "x", "o"],
            ["x", "_", "o"],
        ]
        self.assertEqual(main.check_for_winner(descending), ("x has won!", True))
        self.assertEqual(main.check_for_winner(ascending), ("x has won!", True))

    def test_draw_is_based_on_full_board(self):
        board = [
            ["x", "o", "x"],
            ["x", "o", "o"],
            ["o", "x", "x"],
        ]
        self.assertEqual(main.check_for_winner(board, round=0), ("It's a draw!", True))

    def test_empty_board_is_not_finished(self):
        self.assertEqual(main.check_for_winner(main.create_board()), (None, False))

    def test_place_marker_and_occupied_field(self):
        board = main.create_board()
        main.place_marker((1, 2), "x", board)
        self.assertEqual(board[1][2], "x")
        self.assertFalse(main.check_if_field_is_empty((1, 2), board))

    def test_select_field_rejects_out_of_range_rows(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["3", "0", "-1", "1", "1", "2"]):
            with redirect_stdout(output):
                field = main.select_field()

        self.assertEqual(field, (1, 2))
        self.assertEqual(output.getvalue().count("Invalid selection"), 2)

    def test_select_field_rejects_out_of_range_columns(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["0", "3", "1", "-1", "1", "2"]):
            with redirect_stdout(output):
                field = main.select_field()

        self.assertEqual(field, (1, 2))
        self.assertEqual(output.getvalue().count("Invalid selection"), 2)

    def test_select_field_rejects_non_numeric_row(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["abc", "0", "1", "2"]):
            with redirect_stdout(output):
                field = main.select_field()

        self.assertEqual(field, (0, 1))
        self.assertIn("Invalid input. Please enter numeric values.", output.getvalue())

    def test_select_field_rejects_non_numeric_column(self):
        output = io.StringIO()
        with patch("builtins.input", side_effect=["0", "abc", "1", "2"]):
            with redirect_stdout(output):
                field = main.select_field()

        self.assertEqual(field, (1, 2))
        self.assertIn("Invalid input. Please enter numeric values.", output.getvalue())

    def test_game_reprompts_after_invalid_and_occupied_selections(self):
        output = io.StringIO()
        inputs = [
            "3", "0", "0", "3", "0", "0",
            "0", "0", "1", "1",
            "0", "1", "1", "0", "0", "2",
        ]
        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                runpy.run_path(main.__file__, run_name="__main__")

        game_output = output.getvalue()
        self.assertIn("Invalid selection", game_output)
        self.assertIn("Please select other field", game_output)
        self.assertIn("x has won!", game_output)


if __name__ == "__main__":
    unittest.main()
