"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    numX = numO = 0
    for row in board:
        for cell in row:
            if cell == X:
                numX += 1
            elif cell == O:
                numO += 1
    return X if numX == numO else O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                actions.add((i, j))
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    # Checking if the current action is invalid
    if i < 0 or j < 0 or i > 2 or j > 2 or board[i][j] != EMPTY:
        raise ValueError("Invalid action")
    new_board = [row[:] for row in board]
    new_board[i][j] = player(new_board)
    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    rows = [0, 0, 0]
    cols = [0, 0, 0]
    dias = [0, 0]
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                continue
            score = 1 if board[i][j] == X else -1
            rows[i] += score
            cols[j] += score
            if i == j:
                dias[0] += score
            if i + j == 2:
                dias[1] += score
    for row in rows:
        if row == 3:
            return X
        if row == -3:
            return O
    for col in cols:
        if col == 3:
            return X
        if col == -3:
            return O
    for dia in dias:
        if dia == 3:
            return X
        if dia == -3:
            return O
    return None


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board):
        return True
    for row in board:
        for cell in row:
            if cell == EMPTY:
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    winning_player = winner(board)
    if not winning_player:
        return 0
    return 1 if winning_player == X else -1


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    maxing = True if player(board) == X else False
    if maxing:
        max_score = -float("inf")
        for action in actions(board):
            curr_action_score = score(result(board, action), False)
            if max_score < curr_action_score:
                max_score = curr_action_score
                opt_action = action
    else:
        min_score = float("inf")
        for action in actions(board):
            curr_action_score = score(result(board, action), True)
            if min_score > curr_action_score:
                max_score = curr_action_score
                opt_action = action
    return opt_action


def score(board, maxing):
    """
    Returns the optimal score of the current board from the perspective of the current player (min or max)
    """
    if terminal(board):
        return utility(board)
    if maxing:
        return max(score(result(board, action), False) for action in actions(board))
    else:
        return min(score(result(board, action), True) for action in actions(board))