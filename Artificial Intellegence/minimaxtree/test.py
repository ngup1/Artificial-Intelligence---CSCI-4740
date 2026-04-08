from minimax import *

# Usage: python "test minimax tree.py"

if __name__ == '__main__':

    # Minimax with alpha-beta pruning

    tree = MinimaxTree({'A': ['B', 'C'], 'B': [8, 6], 'C': [9, 2, 1]})

    print("Minimax tree", tree)

    (value, explored) = tree.minimax_min()

    print("optimal value for min:", value, "after exporing nodes:", explored)

    (value, explored) = tree.minimax_max()

    print("optimal value for max:", value, "after exporing nodes:", explored)

    