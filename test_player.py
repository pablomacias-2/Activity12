import unittest
from player import Player
from unittest.mock import patch

class TestPlayer(unittest.TestCase):
    def setUp(self):
        self.player = Player("X")

    #Statement
    def test_player_symbol(self):
        self.assertEqual(self.player.symbol, "X")

    #Function
    @patch('builtins.input', return_value = '5')
    def test_valid_integer_input(self, mock_input):
        result = self.player.get_move()

        self.assertEqual(result, 5)
        self.assertIsInstance(result, int)