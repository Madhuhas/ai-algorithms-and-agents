"""
Test mazes for Assignment 1 - Search Algorithms
These mazes test different aspects of search algorithms.
"""

# Test Case 1: Simple 5x5 maze with clear path
MAZE_SIMPLE = {
    'maze': [
        [2, 0, 0, 0, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 3]
    ],
    'start': (0, 0),
    'goal': (4, 4),
    'optimal_path_length': 8,
    'description': 'Simple maze with walls'
}

# Test Case 2: Maze with no path
MAZE_NO_PATH = {
    'maze': [
        [2, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [1, 1, 1, 1, 1],
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 3]
    ],
    'start': (0, 0),
    'goal': (4, 4),
    'optimal_path_length': -1,
    'description': 'Maze with no valid path'
}

# Test Case 3: Open field (multiple optimal paths)
MAZE_OPEN = {
    'maze': [
        [2, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 0, 0, 0, 3]
    ],
    'start': (0, 0),
    'goal': (4, 4),
    'optimal_path_length': 8,
    'description': 'Open field with multiple optimal paths'
}

# Test Case 4: Spiral maze (DFS vs BFS behavior)
MAZE_SPIRAL = {
    'maze': [
        [2, 0, 0, 0, 0, 0, 0],
        [1, 1, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 1, 0],
        [0, 1, 1, 0, 0, 1, 0],
        [0, 0, 0, 0, 3, 1, 0],
        [0, 1, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0]
    ],
    'start': (0, 0),
    'goal': (4, 4),
    'optimal_path_length': 24,
    'description': 'Spiral maze to test algorithm efficiency'
}

# Test Case 5: Large maze (performance test)
MAZE_LARGE = {
    'maze': [
        [2, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 1, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
        [0, 1, 1, 1, 1, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 1, 0],
        [1, 1, 1, 1, 1, 0, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 1, 0, 1, 0],
        [0, 1, 1, 1, 1, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 3]
    ],
    'start': (0, 0),
    'goal': (9, 9),
    'optimal_path_length': 18,
    'description': 'Large maze for performance testing'
}

# Test Case 6: Narrow corridor (all algorithms should perform similarly)
MAZE_CORRIDOR = {
    'maze': [
        [2, 0, 1, 1, 1],
        [1, 0, 1, 1, 1],
        [1, 0, 1, 1, 1],
        [1, 0, 0, 0, 3],
        [1, 1, 1, 1, 1]
    ],
    'start': (0, 0),
    'goal': (3, 4),
    'optimal_path_length': 7,
    'description': 'Narrow corridor maze'
}

# Test Case 7: Start equals goal
MAZE_START_EQUALS_GOAL = {
    'maze': [
        [0, 0, 0],
        [0, 0, 0],
        [0, 0, 0]
    ],
    'start': (0, 0),
    'goal': (0, 0),
    'optimal_path_length': 0,
    'description': 'Start position equals goal position'
}

# Test Case 8: Complex maze with multiple dead ends
MAZE_COMPLEX = {
    'maze': [
        [2, 0, 1, 0, 0, 0, 1, 0],
        [1, 0, 1, 0, 1, 0, 1, 0],
        [0, 0, 0, 0, 1, 0, 0, 0],
        [0, 1, 1, 1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0],
        [1, 1, 0, 1, 1, 1, 1, 1],
        [0, 0, 0, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1, 1, 1, 3]
    ],
    'start': (0, 0),
    'goal': (7, 7),
    'optimal_path_length': 16,
    'description': 'Complex maze with multiple dead ends'
}

# Test Case 9: Diagonal preference test (for heuristic comparison)
MAZE_DIAGONAL = {
    'maze': [
        [2, 0, 0, 0, 0, 0],
        [0, 1, 1, 1, 1, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 1, 0, 1, 1, 1],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 0, 1, 1, 3]
    ],
    'start': (0, 0),
    'goal': (5, 5),
    'optimal_path_length': 12,
    'description': 'Maze to test heuristic effectiveness'
}

# Test Case 10: Weighted maze (for UCS testing)
# Note: In this implementation, all moves have cost 1
# But this maze structure tests path choice
MAZE_WEIGHTED = {
    'maze': [
        [2, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0],
        [1, 1, 1, 1, 0],
        [3, 0, 0, 0, 0]
    ],
    'start': (0, 0),
    'goal': (4, 0),
    'optimal_path_length': 12,
    'description': 'Maze with longer but unobstructed path'
}

# Collect all test cases
ALL_TEST_CASES = [
    MAZE_SIMPLE,
    MAZE_NO_PATH,
    MAZE_OPEN,
    MAZE_SPIRAL,
    MAZE_LARGE,
    MAZE_CORRIDOR,
    MAZE_START_EQUALS_GOAL,
    MAZE_COMPLEX,
    MAZE_DIAGONAL,
    MAZE_WEIGHTED
]

def print_maze(maze_dict):
    """Helper function to visualize a maze."""
    maze = maze_dict['maze']
    symbols = {0: ' ', 1: '█', 2: 'S', 3: 'G'}
    
    print(f"\n{maze_dict['description']}")
    print(f"Size: {len(maze)}x{len(maze[0])}")
    print(f"Optimal path length: {maze_dict['optimal_path_length']}")
    print()
    
    for row in maze:
        print(''.join(symbols[cell] for cell in row))
    print()

if __name__ == "__main__":
    # Print all test mazes for visualization
    for i, test_case in enumerate(ALL_TEST_CASES):
        print(f"Test Case {i + 1}:")
        print_maze(test_case)
