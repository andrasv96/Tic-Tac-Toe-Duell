import unittest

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


if __name__ == "__main__":
    unittest.main()
