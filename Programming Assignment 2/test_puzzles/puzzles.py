"""
Test puzzles for Assignment 2 - Sudoku Solver
These puzzles test different aspects of CSP solving techniques.
"""

# Easy puzzles - Can be solved with basic backtracking
EASY_PUZZLES = [
    {
        'name': 'Easy 1',
        'puzzle': [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ],
        'given_count': 30
    }
]

MEDIUM_PUZZLES = [
    {
        'name': 'Medium 1',
        'puzzle': [
            [0, 0, 0, 0, 0, 0, 6, 8, 0],
            [0, 0, 0, 0, 7, 3, 0, 0, 0],
            [0, 7, 0, 0, 9, 0, 2, 0, 0],
            [5, 0, 0, 0, 0, 7, 0, 0, 0],
            [0, 0, 0, 0, 4, 5, 7, 0, 0],
            [0, 0, 0, 1, 0, 0, 0, 3, 0],
            [0, 0, 1, 0, 0, 0, 0, 6, 8],
            [0, 0, 8, 5, 0, 0, 0, 1, 0],
            [0, 9, 0, 0, 0, 0, 4, 0, 0]
        ],
        'given_count': 22
    }
]

HARD_PUZZLES = [
    {
        'name': 'Hard 1',
        'puzzle': [
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 3, 0, 8, 5],
            [0, 0, 1, 0, 2, 0, 0, 0, 0],
            [0, 0, 0, 5, 0, 7, 0, 0, 0],
            [0, 0, 4, 0, 0, 0, 1, 0, 0],
            [0, 9, 0, 0, 0, 0, 0, 0, 0],
            [5, 0, 0, 0, 0, 0, 0, 7, 3],
            [0, 0, 2, 0, 1, 0, 0, 0, 0],
            [0, 0, 0, 0, 4, 0, 0, 0, 9]
        ],
        'given_count': 17
    }
]

EDGE_CASE_PUZZLES = [
    {
        'name': 'Unsolvable',
        'puzzle': [
            [1, 2, 3, 4, 5, 6, 7, 8, 9],
            [2, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
    },
    {
        'name': 'Empty',
        'puzzle': [[0] * 9 for _ in range(9)]
    }
]

MALFORMED_INPUTS = [
    {'name': 'Wrong Size', 'input': [[1]*8 for _ in range(8)]},
    {'name': 'Strings', 'input': [['a']*9 for _ in range(9)]}
]

def verify_solution(original, solution):
    if not solution or not all(all(cell != 0 for cell in row) for row in solution):
        return False
    # Basic Sudoku check (rows, cols, boxes)
    for i in range(9):
        row = solution[i]
        if sorted(row) != list(range(1,10)):
            return False
        col = [solution[j][i] for j in range(9)]
        if sorted(col) != list(range(1,10)):
            return False
    for box_i in range(3):
        for box_j in range(3):
            box = [solution[i][j] for i in range(box_i*3, box_i*3+3) for j in range(box_j*3, box_j*3+3)]
            if sorted(box) != list(range(1,10)):
                return False
    return True

def print_puzzle(puzzle, name="Puzzle"):
    """Helper function to print a puzzle in a nice format."""
    print(f"\n{name}:")
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            value = puzzle[i][j]
            print(value if value != 0 else ".", end=" ")
        print()
    print()

