class Board:
    def __init__(self):
        self.cells = [" "] * 9 

    def display(self):
        print(self.cells[0], "|", self.cells[1], "|", self.cells[2])
        print("--+---+--")
        print(self.cells[3], "|", self.cells[4], "|", self.cells[5])
        print("--+---+--")
        print(self.cells[6], "|", self.cells[7], "|", self.cells[8])
        print()

    def make_move(self, pos, symbol):
        if self.cells[pos] == " ":
            self.cells[pos] = symbol
            return True
        return False

    def check_winner(self):
        wins = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for a,b,c in wins:
            if self.cells[a] == self.cells[b] == self.cells[c] != " ":
                return self.cells[a]
        return None