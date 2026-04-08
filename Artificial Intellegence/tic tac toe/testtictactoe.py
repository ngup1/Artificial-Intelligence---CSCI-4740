from tictactoe import *

# usage: python "test tic-tac-toe.py"

if __name__ == "__main__":
    text = input("enable pruning? [y/n]: ").strip().lower()
    prune = text in ["on", "true", "t", "y", "yes", "1"]

    print("minimax")


    game = TicTacToe()
    game.play(pruning=prune)
