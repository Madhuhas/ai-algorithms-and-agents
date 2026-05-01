"""
CS5700 - Assignment 2: Sudoku Solver Student Testing Script

This script helps you test your Sudoku solver implementation before submission.
It provides feedback on correctness and performance without revealing 
the exact grading criteria.

Usage: python test_solution.py your_solution.py
"""

import sys
sys.path.insert(0, './test_puzzles')
import importlib.util
import time
import copy
from test_puzzles.puzzles import EASY_PUZZLES, MEDIUM_PUZZLES, HARD_PUZZLES, EDGE_CASE_PUZZLES, MALFORMED_INPUTS, verify_solution, print_puzzle
ALL_PUZZLES = {}




class StudentTester:
    def __init__(self, solution_file):
        """Initialize tester with student's solution file."""
        self.solution_file = solution_file
        self.feedback = []
        self.warnings = []
        
    def load_solution(self):
        """Load the student's solution module."""
        try:
            spec = importlib.util.spec_from_file_location("solution", self.solution_file)
            solution_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(solution_module)
            
            if not hasattr(solution_module, 'SudokuSolver'):
                print("❌ ERROR: SudokuSolver class not found!")
                return None
                
            return solution_module.SudokuSolver()
        except Exception as e:
            print(f"❌ ERROR loading solution: {str(e)}")
            return None
    
    def check_implementation_completeness(self, solver):
        """Check if all required methods are implemented."""
        print("Checking Implementation Completeness:")
        print("-" * 40)
        
        required_methods = [
            'solve', 'is_valid_move', 'get_candidates', 
            'select_unassigned_variable', 'forward_check', 'ac3'
        ]
        
        implemented = []
        missing = []
        
        for method in required_methods:
            if hasattr(solver, method):
                print(f"✅ {method} method found")
                implemented.append(method)
            else:
                print(f"❌ {method} method missing")
                missing.append(method)
        
        if missing:
            print(f"\n⚠️ Missing methods: {missing}")
            print("Some tests may fail without these methods.")
            return False
        else:
            print("🎉 All required methods implemented!")
            return True
    
    def test_basic_solving(self, solver):
        """Test basic solving capability."""
        print("\nTesting Basic Solving (No Optimizations):")
        print("-" * 40)
        
        results = {'solved': 0, 'total': 0, 'times': []}
        
        # Test on easy puzzles first
        test_puzzles = EASY_PUZZLES[:2]  # First 2 easy puzzles
        
        for i, puzzle_data in enumerate(test_puzzles, 1):
            puzzle = copy.deepcopy(puzzle_data['puzzle'])
            
            try:
                start_time = time.time()
                result = solver.solve(
                    puzzle, 
                    use_mrv=False, 
                    use_forward_checking=False, 
                    use_ac3=False
                )
                end_time = time.time()
                
                results['total'] += 1
                time_taken = end_time - start_time
                results['times'].append(time_taken)
                
                # Check result format
                required_keys = ['solution', 'is_valid', 'backtracks', 'time_taken']
                missing_keys = [key for key in required_keys if key not in result]
                
                if missing_keys:
                    print(f"  Puzzle {i}: ❌ Missing result keys: {missing_keys}")
                    continue
                
                # Check if solved
                if not result['is_valid']:
                    print(f"  Puzzle {i}: ❌ Solver reported failure")
                elif result['solution'] is None:
                    print(f"  Puzzle {i}: ❌ Solution is None")
                elif not verify_solution(puzzle_data['puzzle'], result['solution']):
                    print(f"  Puzzle {i}: ❌ Invalid solution")
                else:
                    results['solved'] += 1
                    print(f"  Puzzle {i}: ✅ Solved! "
                          f"Time: {time_taken:.3f}s, "
                          f"Backtracks: {result['backtracks']}")
                    
                    # Performance feedback
                    if time_taken > 5.0:
                        print(f"           ⚠️ Slow solving time (>{time_taken:.1f}s)")
                    if result['backtracks'] > 10000:
                        print(f"           ⚠️ High backtrack count ({result['backtracks']})")
                
            except Exception as e:
                print(f"  Puzzle {i}: ❌ ERROR - {str(e)}")
                results['total'] += 1
        
        # Summary
        success_rate = (results['solved'] / results['total']) * 100 if results['total'] > 0 else 0
        print(f"\nBasic Solving: {results['solved']}/{results['total']} puzzles solved ({success_rate:.0f}%)")
        
        if success_rate == 100:
            print("🎉 Excellent! Basic backtracking works perfectly!")
        elif success_rate >= 50:
            print("👍 Good start! Basic solving works but may need optimization.")
        else:
            print("❌ Issues with basic solving. Check your backtracking logic.")
            
        return results
    
    def test_optimizations(self, solver):
        """Test optimization techniques."""
        print("\nTesting Optimization Techniques:")
        print("-" * 40)
        
        # Use a medium puzzle for testing optimizations
        test_puzzle = MEDIUM_PUZZLES[0]
        baseline_result = None
        
        optimizations = [
            ("No optimizations", {'use_mrv': False, 'use_forward_checking': False, 'use_ac3': False}),
            ("MRV only", {'use_mrv': True, 'use_forward_checking': False, 'use_ac3': False}),
            ("Forward checking only", {'use_mrv': False, 'use_forward_checking': True, 'use_ac3': False}),
            ("AC-3 only", {'use_mrv': False, 'use_forward_checking': False, 'use_ac3': True}),
            ("All optimizations", {'use_mrv': True, 'use_forward_checking': True, 'use_ac3': True})
        ]
        
        results = {}
        
        for name, config in optimizations:
            try:
                start_time = time.time()
                result = solver.solve(copy.deepcopy(test_puzzle['puzzle']), **config)
                end_time = time.time()
                
                if result['is_valid'] and verify_solution(test_puzzle['puzzle'], result['solution']):
                    time_taken = end_time - start_time
                    backtracks = result['backtracks']
                    
                    results[name] = {'backtracks': backtracks, 'time': time_taken}
                    
                    if name == "No optimizations":
                        baseline_result = result
                        print(f"  {name:20}: ✅ {backtracks:5d} backtracks, {time_taken:.3f}s")
                    else:
                        # Compare to baseline
                        improvement = ""
                        if baseline_result and backtracks < baseline_result['backtracks']:
                            reduction = ((baseline_result['backtracks'] - backtracks) / baseline_result['backtracks']) * 100
                            improvement = f" ({reduction:.0f}% fewer backtracks)"
                        
                        print(f"  {name:20}: ✅ {backtracks:5d} backtracks, {time_taken:.3f}s{improvement}")
                else:
                    print(f"  {name:20}: ❌ Failed to solve")
                    
            except Exception as e:
                print(f"  {name:20}: ❌ ERROR - {str(e)}")
        
        # Optimization analysis
        if len(results) >= 2:
            print("\nOptimization Analysis:")
            best_technique = min(results.keys(), key=lambda x: results[x]['backtracks'])
            print(f"✅ Best performing technique: {best_technique}")
            
            if "All optimizations" in results and "No optimizations" in results:
                all_opt = results["All optimizations"]
                no_opt = results["No optimizations"]
                if all_opt['backtracks'] < no_opt['backtracks']:
                    print("✅ Optimizations are working correctly!")
                else:
                    print("⚠️ Optimizations may not be implemented correctly")
        
        return results
    
    def test_difficulty_progression(self, solver):
        """Test on different difficulty levels."""
        print("\nTesting Difficulty Progression:")
        print("-" * 40)
        
        difficulty_tests = [
            ("Easy", EASY_PUZZLES[0], 1.0),
            ("Medium", MEDIUM_PUZZLES[0], 3.0),
            ("Hard", HARD_PUZZLES[0], 10.0)
        ]
        
        results = {}
        
        for difficulty, puzzle_data, time_limit in difficulty_tests:
            try:
                start_time = time.time()
                result = solver.solve(
                    copy.deepcopy(puzzle_data['puzzle']),
                    use_mrv=True,
                    use_forward_checking=True,
                    use_ac3=True
                )
                end_time = time.time()
                
                time_taken = end_time - start_time
                
                if result['is_valid'] and verify_solution(puzzle_data['puzzle'], result['solution']):
                    results[difficulty] = {
                        'solved': True,
                        'time': time_taken,
                        'backtracks': result['backtracks']
                    }
                    
                    status = "✅"
                    notes = ""
                    if time_taken > time_limit:
                        status = "⚠️"
                        notes = f" (slow: {time_taken:.1f}s > {time_limit}s limit)"
                    
                    print(f"  {difficulty:6}: {status} Solved in {time_taken:.3f}s, "
                          f"{result['backtracks']} backtracks{notes}")
                else:
                    results[difficulty] = {'solved': False}
                    print(f"  {difficulty:6}: ❌ Failed to solve")
                    
            except Exception as e:
                results[difficulty] = {'solved': False}
                print(f"  {difficulty:6}: ❌ ERROR - {str(e)}")
        
        return results
    
    def test_edge_cases(self, solver):
        """Test edge cases and error handling."""
        print("\nTesting Edge Cases and Error Handling:")
        print("-" * 40)
        
        edge_results = {}
        
        # Test edge case puzzles
        for puzzle_data in EDGE_CASE_PUZZLES:
            puzzle_name = puzzle_data['name']
            try:
                result = solver.solve(puzzle_data['puzzle'])
                
                if puzzle_name == "Unsolvable Puzzle":
                    if not result['is_valid']:
                        print(f"  {puzzle_name}: ✓ Correctly identified as unsolvable")
                        edge_results[puzzle_name] = True
                    else:
                        print(f"  {puzzle_name}: ❌ Should be unsolvable but solver found solution")
                        edge_results[puzzle_name] = False
                        
                elif puzzle_name == "Already Solved":
                    if result['is_valid'] and result['backtracks'] == 0:
                        print(f"  {puzzle_name}: ✓ Handled correctly (0 backtracks)")
                        edge_results[puzzle_name] = True
                    else:
                        print(f"  {puzzle_name}: ⚠️ Should require 0 backtracks")
                        edge_results[puzzle_name] = False
                        
                elif puzzle_name == "Empty Puzzle":
                    if result['is_valid']:
                        print(f"  {puzzle_name}: ✓ Found a solution")
                        edge_results[puzzle_name] = True
                    else:
                        print(f"  {puzzle_name}: ❌ Should be solvable")
                        edge_results[puzzle_name] = False
                        
            except Exception as e:
                print(f"  {puzzle_name}: ❌ ERROR - {str(e)}")
                edge_results[puzzle_name] = False
        
        # Test malformed inputs
        for test_case in MALFORMED_INPUTS:
            test_name = test_case['name']
            try:
                result = solver.solve(test_case['input'])
                
                # Should handle gracefully (not crash)
                if 'error' in result or not result['is_valid']:
                    print(f"  {test_name}: ✓ Handled gracefully")
                    edge_results[test_name] = True
                else:
                    print(f"  {test_name}: ⚠️ Should reject invalid input")
                    edge_results[test_name] = False
                    
            except Exception as e:
                print(f"  {test_name}: ⚠️ Crashed - {str(e)}")
                edge_results[test_name] = False
        
        return edge_results
    
    def run_tests(self):
        """Run all tests and provide comprehensive feedback."""
        print("🧩 CS5700 Assignment 2 - Sudoku Solver Tester")
        print("=" * 50)
        print(f"Testing: {self.solution_file}")
        print("=" * 50)
        
        # Load solution
        solver = self.load_solution()
        if not solver:
            return
        
        # Check completeness
        is_complete = self.check_implementation_completeness(solver)
        
        # Test basic solving
        basic_results = self.test_basic_solving(solver)
        
        # Test optimizations (if basic solving works)
        optimization_results = {}
        if basic_results['solved'] > 0:
            optimization_results = self.test_optimizations(solver)
        else:
            print("\n⚠️ Skipping optimization tests due to basic solving issues.")
        
        # Test difficulty progression
        difficulty_results = {}
        if basic_results['solved'] > 0:
            difficulty_results = self.test_difficulty_progression(solver)
        else:
            print("\n⚠️ Skipping difficulty tests due to basic solving issues.")
        
        # Test edge cases
        edge_results = {}
        if basic_results['solved'] > 0:
            edge_results = self.test_edge_cases(solver)
        else:
            print("\n⚠️ Skipping edge case tests due to basic solving issues.")
        
        # Final assessment
        print("\n" + "=" * 50)
        print("FINAL ASSESSMENT")
        print("=" * 50)
        
        # Calculate overall score estimate
        score_estimate = 0
        max_score = 100
        
        # Basic functionality (40 points)
        if basic_results['total'] > 0:
            basic_score = (basic_results['solved'] / basic_results['total']) * 40
            score_estimate += basic_score
            print(f"Basic Solving: {basic_score:.0f}/40 points")
        
        # Optimizations (50 points)
        if optimization_results:
            opt_working = len([r for r in optimization_results.values() if 'backtracks' in r])
            opt_score = min(opt_working * 10, 50)
            score_estimate += opt_score
            print(f"Optimizations: {opt_score:.0f}/50 points")
        
        # Performance (10 points)
        if difficulty_results:
            perf_score = len([r for r in difficulty_results.values() if r.get('solved', False)]) * 3
            perf_score = min(perf_score, 10)
            score_estimate += perf_score
            print(f"Performance: {perf_score:.0f}/10 points")
        
        # Edge case handling (bonus feedback)
        if edge_results:
            edge_success = len([r for r in edge_results.values() if r]) / len(edge_results) * 100
            print(f"Edge Case Handling: {edge_success:.0f}% ({len([r for r in edge_results.values() if r])}/{len(edge_results)})")
        
        print(f"\nEstimated Score: {score_estimate:.0f}/{max_score}")
        
        # Final recommendations
        if score_estimate >= 90:
            print("🎉 EXCELLENT! Your solver looks ready for submission!")
        elif score_estimate >= 80:
            print("👍 GOOD! Minor optimizations could improve your score.")
        elif score_estimate >= 70:
            print("⚠️ DECENT. Focus on implementing optimization techniques.")
        elif score_estimate >= 60:
            print("⚠️ NEEDS WORK. Make sure basic solving is robust.")
        else:
            print("❌ MAJOR ISSUES. Focus on basic backtracking first.")
        
        print("\n💡 Tips:")
        print("- Implement basic backtracking first, then add optimizations")
        print("- Test on easy puzzles before moving to harder ones")
        print("- Make sure your constraint checking is correct")
        print("- Use the Sudoku visualizer to debug your logic")


def main():
    if len(sys.argv) != 2:
        print("Usage: python test_solution.py your_solution.py")
        print("Example: python test_solution.py 700762718_pa2.py")
        sys.exit(1)
    
    solution_file = sys.argv[1]
    tester = StudentTester(solution_file)
    tester.run_tests()


if __name__ == "__main__":
    main()