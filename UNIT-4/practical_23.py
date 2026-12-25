
# Practical 23: Tic-Tac-Toe Using Minimax Algorithm

# Initial game board
board = [
    'X', 'O', 'X',
    'X', 'O', ' ',
    ' ', ' ', ' '
]

# Check winning condition
def check_winner(b):
    winning_positions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b1, c in winning_positions:
        if b[a] == b[b1] == b[c] and b[a] != ' ':
            return b[a]

    return None

# Minimax algorithm
def minimax(b, is_maximizing):

    winner = check_winner(b)

    if winner == 'O':
        return 1
    if winner == 'X':
        return -1
    if ' ' not in b:
        return 0

    if is_maximizing:
        best_score = -float('inf')

        for i in range(9):
            if b[i] == ' ':
                b[i] = 'O'
                score = minimax(b, False)
                b[i] = ' '
                best_score = max(best_score, score)

        return best_score

    else:
        best_score = float('inf')

        for i in range(9):
            if b[i] == ' ':
                b[i] = 'X'
                score = minimax(b, True)
                b[i] = ' '
                best_score = min(best_score, score)

        return best_score

# Find best move for AI
def best_move():
    best_score = -float('inf')
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'O'
            score = minimax(board, False)
            board[i] = ' '

            if score > best_score:
                best_score = score
                move = i

    return move

# Display board
print("Tic-Tac-Toe Using Minimax")

print("Before AI Move:")
for i in range(0, 9, 3):
    print(board[i], "|", board[i+1], "|", board[i+2])

move = best_move()
board[move] = 'O'

print("\nAI Chooses Position:", move + 1)
print("After AI Move:")

for i in range(0, 9, 3):
    print(board[i], "|", board[i+1], "|", board[i+2])

print("Winner:", check_winner(board))

# Output:
# Tic-Tac-Toe Using Minimax
# Before AI Move:
# X | O | X
# X | O |
#   |   |
#
# AI Chooses Position: 8
# After AI Move:
# X | O | X
# X | O |
#   | O |
# Winner: O

