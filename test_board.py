import unittest 
from board import Board
from unittest.mock import patch
from io import StringIO

class TestBoard(unittest.TestCase):
    def setUp(self):
        self.board = Board()

    #Function
    def test_board_starts_empty(self):
        self.assertEqual(self.board.cells, [" "] * 9)

    #Condition
    def test_make_move_valid(self):
        result = self.board.make_move(0, "X")
        self.assertTrue(result)
        self.assertEqual(self.board.cells[0], "X")

    #Conditional
    def test_check_winner_row(self):
        self.board.cells = ["X", "X", "X",
                            " ", " ", " ",
                            " ", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")

    #Conditional
    def test_check_winner_diagonal(self):
        self.board.cells = ["X", " ", " ",
                            " ", "X", " ",
                            " ", " ", "X"]
        self.assertEqual(self.board.check_winner(), "X")

    #Conditional
    def test_check_winner_column(self):
        self.board.cells = ["X", " ", " ",
                            "X", " ", " ",
                            "X", " ", " "]
        self.assertEqual(self.board.check_winner(), "X")