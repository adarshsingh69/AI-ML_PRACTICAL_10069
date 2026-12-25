
# Practical 13: Blocks World Problem

# Initial State
initial_state = ['A', 'B', 'C']

# Goal State
goal_state = ['C', 'B', 'A']

# Function to move blocks
def move_block(state):
    print("Initial State:", state)

    while state != goal_state:
        state.reverse()
        print("After Moving Blocks:", state)

    print("Goal State Reached:", state)


# Main Program
print("Blocks World Problem")

move_block(initial_state.copy())


# Output

# Blocks World Problem
# Initial State: ['A', 'B', 'C']
# After Moving Blocks: ['C', 'B', 'A']
# Goal State Reached: ['C', 'B', 'A']

