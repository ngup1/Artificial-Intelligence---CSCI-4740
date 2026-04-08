
"""

Tic-Tac-Toe Minimax optimal: self.__infinity = 10, since the max depth of the search tree is 9. Scores are calculated considering the depth of the node.

"""

class TicTacToe():
    def __init__(self, board=[['_','_','_'],['_','_','_'],['_','_','_']]):
        self.__board = board
        self.__player_turn = 'X'
        self.__infinity = 10
        self.__games_evaluated = 0
        self.__total_games_evalutated = 0
        self.__pruning = True

    def __show_board(self):
        print ("")

        for row in range(0, 3):
            for col in range(0, 3):
                print ("{}|".format(self.__board[row][col]), end="")

            print ("")

        print ("")

    def __valid_coordinates(self, row, col):
        if row < 0 or row > 2 or col < 0 or col > 2:
            return False
        elif self.__board[row][col] != '_':
            return False
        else:
            return True

    def __game_over(self):
        # horizontal win: X player wins when ['X', 'X', 'X'] in rows 0 to 2

        for row in range(0, 3):
            if (self.__board[row] == ['X', 'X', 'X']):
                return 'X'

        # horizontal win: O player wins when ['X', 'X', 'X'] in rows 0 to 2

        for row in range(0, 3):
            if (self.__board[row] == ['O', 'O', 'O']):
                return 'O'

        # vertical win: for i=0 to 2 board positions [0][col], [1][col], and [2][col] are not '_' and have the same value

        for col in range(0, 3):
            if (self.__board[0][col] != '_' and self.__board[0][col] == self.__board[1][col] and self.__board[1][col] == self.__board[2][col]):
                return self.__board[0][col]

        # main diagonal win: board positions [0][0], [1][1], and [2][2] have the same value

        if (self.__board[0][0] != '_' and self.__board[0][0] == self.__board[1][1] and self.__board[0][0] == self.__board[2][2]):
            return self.__board[0][0]

        # second diagonal win: board positions [0][2], [1][1], and [2][0] have the same value

        if (self.__board[0][2] != '_' and self.__board[0][2] == self.__board[1][1] and self.__board[0][2] == self.__board[2][0]):
            return self.__board[0][2]

        # if the board is full, the game ends in a tie

        for row in range(0, 3):
            for col in range(0, 3):
                # if there is an empty position '_', the game is not over

                if (self.__board[row][col] == '_'):
                    return None

        # the game ends in a tie

        return '_'

    def __minimax_max(self, depth, alpha, beta):
        # the AI (O) is a Max player, possible scores are: negative (X wins), positive (O wins), or zero (tie)
        # the initial max value is -self.__infinity, since the depth of the search tree is 9 the value of alpha will be greater or equal than +1
        # scores are calculated considering the depth of the node to favor shallower scores

        max_score = -self.__infinity

        # max_row, max_col are the coordinates of the optimal move

        max_row = -1
        max_col = -1

        winner = self.__game_over()
        if winner != None: self.__games_evaluated+=1

        # if the game is over, return the score

        if winner == 'X':
            return (-self.__infinity + depth, 0, 0)  # X is a Min player, its best score is the lowest score
        elif winner == 'O':
            return (self.__infinity - depth, 0, 0)   # O is a Max player, its best score is the highest score
        elif winner == '_':
            return (0, 0, 0)                         # the game ends in a tie

        # evaluate all possible moves
        prune = False
        for row in range(0, 3):
            for col in range(0, 3):
                if self.__board[row][col] == '_':
                    self.__board[row][col] = 'O'

                    # minimax_min returns a tuple with the score and the coordinates of the optimal move: (min_score, min_row, min_col)

                    (score, min_row, min_col) = self.__minimax_min(depth + 1, alpha, beta)

                    # if score is greater than max_score, update max_score and coordinates max_row and max_col

                    if score > max_score:
                        max_score = score
                        max_row = row
                        max_col = col

                    # restore board[row][col] when the recursive calls terminate

                    self.__board[row][col] = '_'

                    # if max_score is greater than alpha, update alpha

                    if max_score > alpha:
                        alpha = max_score

                    if self.__pruning and (alpha >= beta):
                        return (max_score, max_row, max_col)


        # minimax_max returns a tuple with the score and the coordinates of the optimal move: (max_score, max_row, max_col)

        return (max_score, max_row, max_col)

    def __minimax_min(self, depth, alpha, beta):
        # the human player (X) is a Min player, possible scores are: negative (X wins), positive (O wins), or zero (tie)
        # the initial min value is +self.__infinity, since the depth of the search tree is 9 the value of beta will be less or equal than -1
        # scores are calculated considering the depth of the node to favor shallower scores

        min_score = self.__infinity

        # min_row, min_col are the coordinates of the optimal move

        min_row = -1
        min_col = -1
        
        winner = self.__game_over()
        if winner != None: self.__games_evaluated +=1

        # if the game is over, return the score

        if winner == 'X':
            return (-self.__infinity + depth, 0, 0)  # X is a Min player, its best score is the lowest score
        elif winner == 'O':
            return (self.__infinity - depth, 0, 0)   # O is a Max player, its best score is the highest score
        elif winner == '_':
            return (0, 0, 0)                         # the game ends in a tie
    
        # evaluate all possible moves
        prune = False
        for row in range(0, 3):
            for col in range(0, 3):
                if self.__board[row][col] == '_':
                    self.__board[row][col] = 'X'

                    # minimax_max returns a tuple with the score and the coordinates of the optimal move: (max_score, max_row, max_col)

                    (score, max_row, max_col) = self.__minimax_max(depth + 1, alpha, beta)

                    # if score is less than min_score, update min_score and coordinates min_row and min_col

                    if score < min_score:
                        min_score = score
                        min_row = row
                        min_col = col

                    # restore board[row][col] when the recursive calls terminate

                    self.__board[row][col] = '_'

                    # if min_score is less than beta, update beta

                    if min_score < beta:
                        beta = min_score

                    if self.__pruning and (alpha >= beta):
                        return (min_score, min_row, min_col)

        # minimax_min returns a tuple with the score and the coordinates of the optimal move: (min_score, min_row, min_col)

        return (min_score, min_row, min_col)

    def play(self, pruning=True):
        self.__pruning = pruning
        while True:
            self.__show_board()

            winner = self.__game_over()

            # if the game is over

            if winner != None:
                if winner == 'X':
                    print ("X wins!")
                elif winner == 'O':
                    print ("O wins!")
                elif winner == '_':
                    print ("The game ends in a tie!")

                print('total games evaluated: ', self.__total_games_evalutated)

                return

            if self.__player_turn == 'X':
                # X player moves

                while True:
                    print("X moves at coordinates ", end="")

                    row, col = map(int, input().split())

                    if self.__valid_coordinates(row, col):
                        self.__board[row][col] = 'X'
                        self.__player_turn = 'O'
                        break
                    else:
                        print("Move is not valid!")
            else:
                # O player moves

                (score, max_row, max_col) = self.__minimax_max(0, -self.__infinity, self.__infinity)

                self.__board[max_row][max_col] = 'O'
                self.__player_turn = 'X'

                print('games evaluated by max player: ', self.__games_evaluated)

            self.__total_games_evalutated += self.__games_evaluated
            self.__games_evaluated = 0
