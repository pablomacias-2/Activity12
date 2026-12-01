from player import Player
from board import Board

def main():
    board = Board()

    player_X = Player("X")
    player_O = Player("O")

    current = player_X

    while True:
        board.display()
        move = current.get_move()

        if board.make_move(move, current.symbol):
            winner = board.check_winner()
            if winner:
                board.display()
                print(f"Player {winner} wins!")
                break

            if " " not in board.cells:
                board.display()
                print("Draw!")
                break

            current = player_O if current == player_X else player_X
        else:
            print("Spot taken, try again.")

if __name__ == "__main__":
    main()