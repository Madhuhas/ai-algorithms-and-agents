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
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 30
    },
    {
        'name': 'Easy 2',
        'puzzle': [
            [0, 0, 4, 0, 5, 0, 0, 0, 0],
            [9, 0, 0, 7, 3, 4, 6, 0, 0],
            [0, 0, 3, 0, 2, 1, 0, 4, 9],
            [0, 3, 5, 0, 9, 0, 4, 8, 0],
            [0, 9, 0, 0, 0, 0, 0, 3, 0],
            [0, 7, 6, 0, 1, 0, 9, 2, 0],
            [3, 1, 0, 9, 7, 0, 2, 0, 0],
            [0, 0, 9, 1, 8, 2, 0, 0, 3],
            [0, 0, 0, 0, 6, 0, 1, 0, 0]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 36
    },
    {
        'name': 'Easy 3',
        'puzzle': [
            [1, 0, 0, 4, 8, 9, 0, 0, 6],
            [7, 3, 0, 0, 0, 0, 0, 4, 0],
            [0, 0, 0, 0, 0, 1, 2, 9, 5],
            [0, 0, 7, 1, 2, 0, 6, 0, 0],
            [5, 0, 0, 7, 0, 3, 0, 0, 8],
            [0, 0, 6, 0, 9, 5, 7, 0, 0],
            [9, 1, 4, 6, 0, 0, 0, 0, 0],
            [0, 2, 0, 0, 0, 0, 0, 3, 7],
            [8, 0, 0, 5, 1, 2, 0, 0, 4]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 36
    }
]

# Medium puzzles - Benefit from heuristics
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
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 22
    },
    {
        'name': 'Medium 2',
        'puzzle': [
            [0, 2, 0, 6, 0, 8, 0, 0, 0],
            [5, 8, 0, 0, 0, 9, 7, 0, 0],
            [0, 0, 0, 0, 4, 0, 0, 0, 0],
            [3, 7, 0, 0, 0, 0, 5, 0, 0],
            [6, 0, 0, 0, 0, 0, 0, 0, 4],
            [0, 0, 8, 0, 0, 0, 0, 1, 3],
            [0, 0, 0, 0, 2, 0, 0, 0, 0],
            [0, 0, 9, 8, 0, 0, 0, 3, 6],
            [0, 0, 0, 3, 0, 6, 0, 9, 0]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 24
    },
    {
        'name': 'Medium 3',
        'puzzle': [
            [0, 0, 0, 0, 0, 0, 0, 1, 2],
            [0, 0, 0, 0, 3, 5, 0, 0, 0],
            [0, 0, 0, 6, 0, 0, 0, 7, 0],
            [7, 0, 0, 0, 0, 0, 3, 0, 0],
            [0, 0, 0, 4, 0, 0, 8, 0, 0],
            [1, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 1, 2, 0, 0, 0, 0],
            [0, 8, 0, 0, 0, 0, 0, 4, 0],
            [2, 0, 0, 0, 0, 0, 0, 0, 0]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 16
    }
]

# Hard puzzles - Require advanced techniques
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
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 17
    },
    {
        'name': 'Hard 2 (17 clues)',
        'puzzle': [
            [0, 0, 0, 0, 0, 0, 0, 1, 0],
            [4, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 6, 0, 2],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [3, 0, 5, 4, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 8, 0, 0, 0, 0],
            [0, 7, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 5, 0, 0]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 10
    },
    {
        'name': 'Hard 3 (Evil)',
        'puzzle': [
            [0, 0, 0, 0, 0, 6, 0, 0, 0],
            [0, 5, 9, 0, 0, 0, 0, 0, 8],
            [2, 0, 0, 0, 0, 8, 0, 0, 0],
            [0, 4, 5, 0, 0, 0, 0, 0, 0],
            [0, 0, 3, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 3, 8, 0, 0],
            [0, 0, 0, 3, 0, 0, 0, 0, 6],
            [0, 0, 0, 0, 0, 0, 0, 9, 0],
            [6, 0, 0, 0, 8, 0, 0, 0, 0]
        ],
        # Solution removed for academic integrity - will be validated by test system
        'given_count': 16
    }
]

# World's hardest Sudoku (optional challenge)
EXTREME_PUZZLE = {
    'name': 'World\'s Hardest',
    'puzzle': [
        [8, 0, 0, 0, 0, 0, 0, 0, 0],
        [0, 0, 3, 6, 0, 0, 0, 0, 0],
        [0, 7, 0, 0, 9, 0, 2, 0, 0],
        [0, 5, 0, 0, 0, 7, 0, 0, 0],
        [0, 0, 0, 0, 4, 5, 7, 0, 0],
        [0, 0, 0, 1, 0, 0, 0, 3, 0],
        [0, 0, 1, 0, 0, 0, 0, 6, 8],
        [0, 0, 8, 5, 0, 0, 0, 1, 0],
        [0, 9, 0, 0, 0, 0, 4, 0, 0]
    ],
    # Solution removed for academic integrity - will be validated by test system
    'given_count': 21
}

# Edge case puzzles for testing robustness
EDGE_CASE_PUZZLES = [
    {
        'name': 'Unsolvable Puzzle',
        'puzzle': [
            [1, 2, 3, 4, 5, 6, 7, 8, 9],
            [2, 0, 0, 0, 0, 0, 0, 0, 0],
            [3, 0, 0, 0, 0, 0, 0, 0, 0],
            [4, 0, 0, 0, 0, 0, 0, 0, 0],
            [5, 0, 0, 0, 0, 0, 0, 0, 0],
            [6, 0, 0, 0, 0, 0, 0, 0, 0],
            [7, 0, 0, 0, 0, 0, 0, 0, 0],
            [8, 0, 0, 0, 0, 0, 0, 0, 0],
            [9, 0, 0, 0, 0, 0, 0, 0, 1]
        ],
        # Unsolvable puzzle - no valid solution exists
        'solvable': False
    },
    {
        'name': 'Empty Puzzle',
        'puzzle': [
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0]
        ],
        # Empty puzzle - multiple solutions exist
        'solvable': True
    },
    {
        'name': 'Already Solved',
        # Test case removed to maintain academic integrity
        # This test verified handling of already-complete puzzles
        'test_description': 'Pre-solved puzzle should return immediately with 0 backtracks',
        'solvable': True,
        'note': 'Implementation should detect complete puzzle and return without search'
    }
]

# Malformed input test cases
MALFORMED_INPUTS = [
    {
        'name': 'Wrong Size (8x8)',
        'input': [
            [1, 2, 3, 4, 5, 6, 7, 8],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0]
        ]
    },
    {
        'name': 'Not a List',
        'input': "not a list"
    },
    {
        'name': 'Contains Invalid Numbers',
        'input': [
            [1, 2, 3, 4, 5, 6, 7, 8, 10],  # 10 is invalid
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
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
        'name': 'Contains Strings',
        'input': [
            ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i'],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0, 0]
        ]
    }
]

# Collect all test cases by difficulty
ALL_PUZZLES = {
    'easy': EASY_PUZZLES,
    'medium': MEDIUM_PUZZLES,
    'hard': HARD_PUZZLES,
    'extreme': [EXTREME_PUZZLE],
    'edge_cases': EDGE_CASE_PUZZLES,
    'malformed': MALFORMED_INPUTS
}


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


def verify_solution(puzzle, solution):
    """Verify that a solution is correct for a given puzzle."""
    # Check that solution matches puzzle where numbers are given
    for i in range(9):
        for j in range(9):
            if puzzle[i][j] != 0 and puzzle[i][j] != solution[i][j]:
                return False
    
    # Check all constraints
    for i in range(9):
        # Check rows
        if len(set(solution[i])) != 9 or set(solution[i]) != set(range(1, 10)):
            return False
        
        # Check columns
        column = [solution[row][i] for row in range(9)]
        if len(set(column)) != 9 or set(column) != set(range(1, 10)):
            return False
    
    # Check 3x3 boxes
    for box_row in range(3):
        for box_col in range(3):
            box = []
            for i in range(3):
                for j in range(3):
                    box.append(solution[box_row * 3 + i][box_col * 3 + j])
            if len(set(box)) != 9 or set(box) != set(range(1, 10)):
                return False
    
    return True


if __name__ == "__main__":
    # Display sample puzzles
    print("Sample Sudoku Puzzles for Testing")
    print("=" * 40)
    
    # Show one puzzle from each difficulty
    print_puzzle(EASY_PUZZLES[0]['puzzle'], "Easy Puzzle")
    print_puzzle(MEDIUM_PUZZLES[0]['puzzle'], "Medium Puzzle")
    print_puzzle(HARD_PUZZLES[0]['puzzle'], "Hard Puzzle")
    
    # Note: Solutions removed from student files for academic integrity
    print("\nPuzzle verification:")
    for difficulty, puzzles in ALL_PUZZLES.items():
        if difficulty in ['malformed']:  # Skip malformed inputs
            continue
        for puzzle_data in puzzles:
            if 'solvable' in puzzle_data:
                if puzzle_data['solvable']:
                    print(f"✓ {puzzle_data['name']}: Marked as solvable")
                else:
                    print(f"✓ {puzzle_data['name']}: Marked as unsolvable")
            else:
                print(f"✓ {puzzle_data['name']}: Standard puzzle (solutions will be validated by test system)")