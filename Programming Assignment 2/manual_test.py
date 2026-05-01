import sys
sys.path.append('.')
#from 700762696_pa2 import SudokuSolver
import time
import copy

# Easy puzzle for testing
easy_puzzle = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9]
]

# Hard puzzle for testing
hard_puzzle = [
    [0, 0, 0, 6, 0, 0, 4, 0, 0],
    [7, 0, 0, 0, 0, 3, 6, 0, 0],
    [0, 0, 0, 0, 9, 1, 0, 8, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 5, 0, 0, 0, 0, 0, 0, 0],
    [4, 0, 0, 3, 0, 0, 2, 5, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 3, 0, 0, 0, 0, 0, 7],
    [0, 0, 0, 5, 0, 0, 0, 3, 0]
]

def print_puzzle(puzzle):
    """Print puzzle in readable format."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("------+-------+------")
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(puzzle[i][j] if puzzle[i][j] != 0 else ".", end=" ")
        print()

def verify_solution(original, solution):
    """Verify solution is correct."""
    if solution is None:
        return False
    for i in range(9):
        for j in range(9):
            if original[i][j] != 0 and original[i][j] != solution[i][j]:
                return False
    # Check rows
    for i in range(9):
        if len(set(solution[i])) != 9:
            return False
    # Check columns
    for j in range(9):
        col = set(solution[i][j] for i in range(9))
        if len(col) != 9:
            return False
    # Check boxes
    for bi in range(0, 9, 3):
        for bj in range(0, 9, 3):
            box = set(solution[i][j] for i in range(bi, bi+3) for j in range(bj, bj+3))
            if len(box) != 9:
                return False
    return True

if __name__ == "__main__":
    solver = SudokuSolver()
    
    print("=== Testing Sudoku Solver ===\n")
    
    # Test easy puzzle
    print("Testing EASY puzzle:")
    print("Original puzzle:")
    print_puzzle(easy_puzzle)
    
    puzzle = copy.deepcopy(easy_puzzle)
    start = time.time()
    result = solver.solve(puzzle)
    end = time.time()
    
    if result['is_valid']:
        print("\nSolution found!")
        print_puzzle(result['solution'])
        print(f"\nTime: {end-start:.3f}s")
        print(f"Backtracks: {result['backtracks']}")
        print(f"Techniques: {result['techniques_used']}")
    else:
        print("\nNo solution found!")
    
    print("\n" + "="*50 + "\n")
    
    # Test hard puzzle
    print("Testing HARD puzzle:")
    print("Original puzzle:")
    print_puzzle(hard_puzzle)
    
    puzzle = copy.deepcopy(hard_puzzle)
    start = time.time()
    result = solver.solve(puzzle)
    end = time.time()
    
    if result['is_valid']:
        print("\nSolution found!")
        print_puzzle(result['solution'])
        print(f"\nTime: {end-start:.3f}s")
        print(f"Backtracks: {result['backtracks']}")
        print(f"Techniques: {result['techniques_used']}")
    else:
        print("\nNo solution found!")
    
    print("\n=== All tests complete ===")
