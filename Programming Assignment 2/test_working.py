import sys
import importlib.util
import time
import copy

# Import puzzles directly
from puzzles import EASY_PUZZLES, MEDIUM_PUZZLES, HARD_PUZZLES, EDGE_CASE_PUZZLES, MALFORMED_INPUTS, verify_solution

def load_solution(solution_file):
    spec = importlib.util.spec_from_file_location("solution", solution_file)
    solution_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(solution_module)
    return solution_module.SudokuSolver()

def test_solver(solution_file):
    solver = load_solution(solution_file)
    print(f"🧩 Testing {solution_file}")
    print("=" * 50)
    
    # Test easy puzzle
    print("\n✅ EASY PUZZLE TEST:")
    puzzle = copy.deepcopy(EASY_PUZZLES[0]['puzzle'])
    start = time.time()
    result = solver.solve(puzzle)
    end = time.time()
    
    print(f"Solved: {result['is_valid']}")
    print(f"Backtracks: {result['backtracks']}")
    print(f"Time: {end-start:.3f}s")
    print(f"Techniques: {result['techniques_used']}")
    
    if result['is_valid'] and verify_solution(EASY_PUZZLES[0]['puzzle'], result['solution']):
        print("🎉 EASY PUZZLE VERIFIED ✓")
    else:
        print("❌ EASY PUZZLE FAILED")
    
    # Test medium puzzle
    print("\n✅ MEDIUM PUZZLE TEST:")
    puzzle = copy.deepcopy(MEDIUM_PUZZLES[0]['puzzle'])
    start = time.time()
    result = solver.solve(puzzle)
    end = time.time()
    
    print(f"Solved: {result['is_valid']}")
    print(f"Backtracks: {result['backtracks']}")
    print(f"Time: {end-start:.3f}s")
    
    if result['is_valid'] and verify_solution(MEDIUM_PUZZLES[0]['puzzle'], result['solution']):
        print("🎉 MEDIUM PUZZLE VERIFIED ✓")
    else:
        print("❌ MEDIUM PUZZLE FAILED")
    
    print("\n✅ ALL TESTS COMPLETE")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python test_working.py 700762696_pa2.py")
        sys.exit(1)
    test_solver(sys.argv[1])
