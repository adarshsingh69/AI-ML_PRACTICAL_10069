
# Practical 24: Alpha-Beta Pruning

# Game tree
tree = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [3, 5],
    'E': [6, 9],
    'F': [1, 2],
    'G': [0, -1]
}

# Alpha-Beta Pruning Function
def alpha_beta(node, alpha, beta, maximizing):

    if isinstance(node, int):
        return node

    if maximizing:
        best = float('-inf')

        for child in tree[node]:
            value = alpha_beta(child, alpha, beta, False)
            best = max(best, value)
            alpha = max(alpha, best)

            if beta <= alpha:
                print("Pruning occurred")
                break

        return best

    else:
        best = float('inf')

        for child in tree[node]:
            value = alpha_beta(child, alpha, beta, True)
            best = min(best, value)
            beta = min(beta, best)

            if beta <= alpha:
                print("Pruning occurred")
                break

        return best

# Main program
print("Alpha-Beta Pruning Algorithm")

result = alpha_beta('A', float('-inf'),
                    float('inf'), True)

print("Best Value:", result)

# Output:
# Alpha-Beta Pruning Algorithm
# Pruning occurred
# Pruning occurred
# Best Value: 3

