class Player:
    def __init__(self, symbol):
        self.symbol = symbol

    def get_move(self):
        return int(input(f"Player {self.symbol}, choose a spot (0-8): "))