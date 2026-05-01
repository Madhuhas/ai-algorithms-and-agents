"""
CS5700 - Assignment 1: Student Testing Script

This script helps you test your implementation before submission.
It provides feedback on correctness and performance without revealing 
the exact grading criteria.

Usage: python test_solution.py your_solution.py
"""

import sys
import importlib.util
import time
import os
import re
import ast
from test_cases.test_mazes import ALL_TEST_CASES


class StudentTester:
    def __init__(self, solution_file):
        """Initialize tester with student's solution file."""
        self.solution_file = solution_file
        self.feedback = []
        self.warnings = []
        self.pre_submission_errors = []
        self.filename = os.path.basename(solution_file)
        
    def validate_pre_submission(self):
        """Perform pre-submission validation checks."""
        print("🔍 Pre-Submission Validation")
        print("=" * 40)
        
        # Check filename format
        if not re.match(r'^\d{9}_pa1\.py$', self.filename):
            self.pre_submission_errors.append(
                f"❌ CRITICAL: Invalid filename '{self.filename}'\n"
                f"   Expected format: {{student_id}}_pa1.py (e.g., 700762718_pa1.py)"
            )
            print(f"❌ Invalid filename: {self.filename}")
        else:
            print(f"✅ Filename format correct: {self.filename}")
        
        # Check file exists and isn't empty
        if not os.path.exists(self.solution_file):
            self.pre_submission_errors.append("❌ CRITICAL: File does not exist")
            return False
        
        file_size = os.path.getsize(self.solution_file)
        if file_size == 0:
            self.pre_submission_errors.append("❌ CRITICAL: File is empty")
            return False
        
        # Read file content
        try:
            with open(self.solution_file, 'r') as f:
                content = f.read()
        except Exception as e:
            self.pre_submission_errors.append(f"❌ CRITICAL: Cannot read file: {e}")
            return False
        
        # Check for student ID in content
        student_id_match = re.search(r'(\d{9})', self.filename)
        if student_id_match:
            student_id = student_id_match.group(1)
            if student_id not in content:
                self.warnings.append(f"⚠️ Student ID {student_id} not found in file comments")
                print(f"⚠️ Student ID {student_id} not found in file")
            else:
                print(f"✅ Student ID {student_id} found in file")
        
        # Check syntax
        try:
            ast.parse(content)
            print("✅ Python syntax is valid")
        except SyntaxError as e:
            self.pre_submission_errors.append(
                f"❌ CRITICAL: Syntax error at line {e.lineno}: {e.msg}"
            )
            print(f"❌ Syntax error at line {e.lineno}: {e.msg}")
            return False
        
        # Check for required class
        if 'class SearchAlgorithms' not in content:
            self.pre_submission_errors.append("❌ CRITICAL: SearchAlgorithms class not found")
            print("❌ SearchAlgorithms class missing")
            return False
        else:
            print("✅ SearchAlgorithms class found")
        
        # Check for required methods
        required_methods = ['bfs', 'dfs', 'ucs', 'astar']
        missing_methods = []
        for method in required_methods:
            if f'def {method}(' not in content:
                missing_methods.append(method)
        
        if missing_methods:
            self.pre_submission_errors.append(
                f"❌ CRITICAL: Missing required methods: {', '.join(missing_methods)}"
            )
            print(f"❌ Missing methods: {', '.join(missing_methods)}")
            return False
        else:
            print("✅ All required methods found")
        
        # Check for problematic patterns
        if 'if __name__ == "__main__"' in content or "if __name__ == '__main__'" in content:
            self.warnings.append("⚠️ Main execution block found - should be removed for submission")
            print("⚠️ Main execution block should be removed")
        
        # Check imports
        prohibited_imports = ['sklearn', 'tensorflow', 'torch', 'scipy']
        for imp in prohibited_imports:
            if f'import {imp}' in content or f'from {imp}' in content:
                self.pre_submission_errors.append(f"❌ CRITICAL: Prohibited import '{imp}' found")
                print(f"❌ Prohibited import: {imp}")
        
        return len(self.pre_submission_errors) == 0

    def load_solution(self):
        """Load the student's solution module."""
        try:
            spec = importlib.util.spec_from_file_location("solution", self.solution_file)
            solution_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(solution_module)
            
            if not hasattr(solution_module, 'SearchAlgorithms'):
                print("❌ ERROR: SearchAlgorithms class not found!")
                return None
                
            return solution_module.SearchAlgorithms()
        except Exception as e:
            print(f"❌ ERROR loading solution: {str(e)}")
            if "No module named" in str(e):
                print("💡 TIP: Make sure all required libraries are installed")
            return None
    
    def check_algorithm(self, searcher, algorithm_name, algorithm_func, test_cases):
        """Test a single algorithm and provide feedback."""
        print(f"\nTesting {algorithm_name}:")
        print("-" * 40)
        
        results = {
            'correct': 0,
            'total': len(test_cases),
            'performance_good': 0,
            'errors': []
        }
        
        for i, test_case in enumerate(test_cases, 1):
            try:
                # Run the algorithm
                start_time = time.time()
                if algorithm_name == 'A*':
                    result = algorithm_func(test_case['maze'], test_case['start'], test_case['goal'], 'manhattan')
                else:
                    result = algorithm_func(test_case['maze'], test_case['start'], test_case['goal'])
                end_time = time.time()
                
                # Check required keys
                required_keys = ['path', 'cost', 'nodes_explored', 'max_frontier_size', 'found']
                missing_keys = [key for key in required_keys if key not in result]
                
                if missing_keys:
                    print(f"  Test {i}: ❌ Missing keys: {missing_keys}")
                    results['errors'].append(f"Missing keys: {missing_keys}")
                    continue
                
                # Check correctness
                if test_case['optimal_path_length'] == -1:
                    # No path should exist
                    if not result['found']:
                        print(f"  Test {i}: ✅ Correctly identified no path")
                        results['correct'] += 1
                    else:
                        print(f"  Test {i}: ❌ Found path when none should exist")
                else:
                    # Path should exist
                    if not result['found']:
                        print(f"  Test {i}: ❌ Failed to find existing path")
                    elif not self.validate_path(test_case['maze'], result['path'], test_case['start'], test_case['goal']):
                        print(f"  Test {i}: ❌ Invalid path returned")
                    else:
                        results['correct'] += 1
                        path_length = len(result['path']) - 1
                        
                        # Performance feedback
                        performance_msg = ""
                        
                        # Check if optimal for algorithms that should be
                        if algorithm_name in ['BFS', 'UCS', 'A*']:
                            if path_length == test_case['optimal_path_length']:
                                performance_msg = " (optimal path ✅)"
                            elif path_length > test_case['optimal_path_length']:
                                performance_msg = f" (⚠️ path length {path_length} > optimal {test_case['optimal_path_length']})"
                                
                        # Check time performance
                        time_taken = end_time - start_time
                        if time_taken > 1.0:
                            performance_msg += f" (⚠️ slow: {time_taken:.2f}s)"
                        elif time_taken < 0.1:
                            results['performance_good'] += 1
                            
                        print(f"  Test {i}: ✅ Valid path found{performance_msg}")
                        print(f"         Path length: {path_length}, Nodes explored: {result['nodes_explored']}")
                
            except Exception as e:
                print(f"  Test {i}: ❌ ERROR - {str(e)}")
                results['errors'].append(str(e))
        
        # Summary for this algorithm
        success_rate = (results['correct'] / results['total']) * 100
        print(f"\nSummary: {results['correct']}/{results['total']} tests passed ({success_rate:.0f}%)")
        
        if success_rate == 100:
            print("🎉 Excellent! All tests passed!")
        elif success_rate >= 80:
            print("👍 Good work! Most tests passed.")
        elif success_rate >= 60:
            print("⚠️ Some issues found. Check the failed tests.")
        else:
            print("❌ Major issues detected. Review your implementation.")
            
        return results
    
    def validate_path(self, maze, path, start, goal):
        """Validate that a path is correct."""
        if not path:
            return False
            
        if path[0] != start or path[-1] != goal:
            return False
        
        # Check each step
        for i in range(len(path) - 1):
            current = path[i]
            next_pos = path[i + 1]
            
            # Check if positions are adjacent
            row_diff = abs(current[0] - next_pos[0])
            col_diff = abs(current[1] - next_pos[1])
            
            if (row_diff + col_diff) != 1:
                return False
            
            # Check if next position is valid
            if maze[next_pos[0]][next_pos[1]] == 1:
                return False
        
        return True
    
    def check_implementation_completeness(self, searcher):
        """Check if all required methods are implemented."""
        print("Checking Implementation Completeness:")
        print("-" * 40)
        
        required_methods = ['bfs', 'dfs', 'ucs', 'astar', 'manhattan_distance', 'euclidean_distance']
        missing_methods = []
        
        for method in required_methods:
            if not hasattr(searcher, method):
                missing_methods.append(method)
            else:
                print(f"✅ {method} method found")
        
        if missing_methods:
            print(f"❌ Missing methods: {missing_methods}")
            return False
        else:
            print("🎉 All required methods implemented!")
            return True
    
    def performance_analysis(self, searcher):
        """Analyze performance across algorithms."""
        print("\nPerformance Analysis:")
        print("-" * 40)
        
        # Use a medium-sized maze for comparison
        test_maze = ALL_TEST_CASES[4]  # Large maze
        
        algorithms = [
            ('BFS', searcher.bfs),
            ('DFS', searcher.dfs),
            ('UCS', searcher.ucs),
            ('A* (Manhattan)', lambda m, s, g: searcher.astar(m, s, g, 'manhattan'))
        ]
        
        results = {}
        
        for name, func in algorithms:
            try:
                start_time = time.time()
                result = func(test_maze['maze'], test_maze['start'], test_maze['goal'])
                end_time = time.time()
                
                if result and result.get('found', False):
                    results[name] = {
                        'nodes': result.get('nodes_explored', 0),
                        'time': end_time - start_time,
                        'path_length': len(result.get('path', [])) - 1
                    }
                    
                    print(f"{name:15}: {result['nodes_explored']:4d} nodes, "
                          f"{end_time - start_time:.3f}s, "
                          f"path length {len(result['path']) - 1}")
                else:
                    print(f"{name:15}: ❌ Failed to solve")
                    
            except Exception as e:
                print(f"{name:15}: ❌ Error - {str(e)}")
        
        # Performance insights
        if len(results) >= 2:
            print("\nPerformance Insights:")
            if 'A* (Manhattan)' in results and 'BFS' in results:
                astar_nodes = results['A* (Manhattan)']['nodes']
                bfs_nodes = results['BFS']['nodes']
                if astar_nodes < bfs_nodes:
                    improvement = ((bfs_nodes - astar_nodes) / bfs_nodes) * 100
                    print(f"✅ A* explores {improvement:.1f}% fewer nodes than BFS")
                else:
                    print("⚠️ A* should typically explore fewer nodes than BFS")
    
    def run_tests(self):
        """Run all tests and provide comprehensive feedback."""
        print("🔍 CS5700 Assignment 1 - Solution Tester")
        print("=" * 50)
        print(f"Testing: {self.solution_file}")
        print("=" * 50)
        
        # Step 1: Pre-submission validation
        validation_passed = self.validate_pre_submission()
        
        if not validation_passed:
            print("\n" + "=" * 50)
            print("❌ PRE-SUBMISSION VALIDATION FAILED")
            print("=" * 50)
            print("\n⚠️ CRITICAL ERRORS DETECTED:")
            for error in self.pre_submission_errors:
                print(f"   {error}")
            print("\n💡 NEXT STEPS:")
            print("   1. Fix all critical errors listed above")
            print("   2. Run this test script again")
            print("   3. DO NOT submit until all errors are resolved")
            print("\n🚨 SUBMITTING WITH THESE ERRORS WILL RESULT IN A LOW GRADE!")
            return
        
        print("✅ Pre-submission validation passed!")
        
        # Load solution
        searcher = self.load_solution()
        if not searcher:
            return
        
        # Check completeness
        if not self.check_implementation_completeness(searcher):
            print("\n❌ Cannot proceed with tests due to missing methods.")
            return
        
        # Test each algorithm on a subset of test cases
        test_subset = ALL_TEST_CASES[:5]  # Use first 5 test cases
        
        algorithms = [
            ('BFS', searcher.bfs),
            ('DFS', searcher.dfs),
            ('UCS', searcher.ucs),
            ('A*', searcher.astar)
        ]
        
        all_results = {}
        for name, func in algorithms:
            all_results[name] = self.check_algorithm(searcher, name, func, test_subset)
        
        # Performance analysis
        self.performance_analysis(searcher)
        
        # Final assessment
        print("\n" + "=" * 50)
        print("FINAL ASSESSMENT")
        print("=" * 50)
        
        total_correct = sum(r['correct'] for r in all_results.values())
        total_tests = sum(r['total'] for r in all_results.values())
        overall_rate = (total_correct / total_tests) * 100
        
        print(f"Overall Success Rate: {total_correct}/{total_tests} ({overall_rate:.1f}%)")
        
        # Enhanced assessment with submission readiness
        if overall_rate >= 95:
            print("🎉 EXCELLENT! Your solution looks ready for submission!")
            print("✅ SUBMISSION STATUS: READY")
        elif overall_rate >= 85:
            print("👍 GOOD! Minor issues to address, but mostly ready.")
            print("✅ SUBMISSION STATUS: READY (with minor improvements)")
        elif overall_rate >= 70:
            print("⚠️ NEEDS WORK. Several issues to fix before submission.")
            print("⚠️ SUBMISSION STATUS: NOT READY - Fix issues first")
        else:
            print("❌ MAJOR ISSUES. Significant debugging required.")
            print("❌ SUBMISSION STATUS: NOT READY - Major fixes needed")
        
        # Show warnings if any
        if self.warnings:
            print(f"\n⚠️ WARNINGS ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"   {warning}")
        
        print("\n📋 PRE-SUBMISSION CHECKLIST:")
        print("   ✅ Filename format correct (verified above)")
        print("   ✅ All required methods implemented (verified above)")
        print("   ✅ Python syntax valid (verified above)")
        print("   ✅ No prohibited imports (verified above)")
        print("   □ Student ID and name in file header")
        print("   □ Code is well-commented and readable")
        print("   □ All test cases pass with correct results")
        print("   □ Performance is reasonable (no infinite loops)")
        
        print("\n💡 SUBMISSION TIPS:")
        print("- Run the universal validator: python ../validate_submission.py your_file.py")
        print("- This tester uses only a subset of test cases")
        print("- Your final grade will include additional hidden tests")
        print("- Focus on correctness first, then optimization")
        print("- Make sure your code handles edge cases properly")
        
        if overall_rate < 85:
            print("\n🚨 IMPORTANT: Address the issues above before submitting!")
            print("   Submitting with errors may result in a significantly lower grade.")


def main():
    if len(sys.argv) != 2:
        print("Usage: python test_solution.py your_solution.py")
        print("Example: python test_solution.py 700762718_pa1.py")
        sys.exit(1)
    
    solution_file = sys.argv[1]
    tester = StudentTester(solution_file)
    tester.run_tests()


if __name__ == "__main__":
    main()