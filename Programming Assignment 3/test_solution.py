"""
CS5700 - Assignment 3: Connect-4 AI Student Testing Script

This script helps you test your Connect-4 AI implementation before submission.
It provides feedback on correctness and performance without revealing 
the exact grading criteria.

Usage: python test_solution.py your_solution.py
"""

import sys
import importlib.util
import time
import numpy as np
from game_engine import Connect4Game, random_player, greedy_player
from tournament import TournamentRunner


class RandomPlayer:
    def __init__(self, player_id):
        self.player_id = player_id
        
    def get_move(self, board, time_limit=None):
        return random_player(board)


class GreedyPlayer:
    def __init__(self, player_id):
        self.player_id = player_id
        
    def get_move(self, board, time_limit=None):
        return greedy_player(board)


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
            
            if not hasattr(solution_module, 'Connect4AI'):
                print("❌ ERROR: Connect4AI class not found!")
                return None
                
            return solution_module.Connect4AI
        except Exception as e:
            print(f"❌ ERROR loading solution: {str(e)}")
            return None
    
    def check_implementation_completeness(self, AI_class):
        """Check if all required methods are implemented."""
        print("Checking Implementation Completeness:")
        print("-" * 40)
        
        required_methods = [
            'get_move', 'minimax', 'evaluate_board', 
            'get_valid_moves', 'make_move', 'check_winner',
            'is_terminal_state', 'order_moves'
        ]
        
        try:
            ai = AI_class(player_id=1, search_depth=3)
            
            implemented = []
            missing = []
            
            for method in required_methods:
                if hasattr(ai, method):
                    print(f"✅ {method} method found")
                    implemented.append(method)
                else:
                    print(f"❌ {method} method missing")
                    missing.append(method)
            
            # Test initialization
            if hasattr(ai, 'player_id') and hasattr(ai, 'search_depth'):
                print("✅ Proper initialization with player_id and search_depth")
            else:
                print("⚠️ Missing player_id or search_depth attributes")
                
            if missing:
                print(f"\n⚠️ Missing methods: {missing}")
                return False
            else:
                print("🎉 All required methods implemented!")
                return True
                
        except Exception as e:
            print(f"❌ Error during initialization: {str(e)}")
            return False
    
    def test_basic_game_logic(self, AI_class):
        """Test basic game logic functionality."""
        print("\nTesting Basic Game Logic:")
        print("-" * 40)
        
        results = {'passed': 0, 'total': 0}
        
        try:
            ai = AI_class(player_id=1, search_depth=3)
            
            # Test 1: Valid moves detection
            results['total'] += 1
            empty_board = np.zeros((6, 7), dtype=int)
            valid_moves = ai.get_valid_moves(empty_board)
            
            if len(valid_moves) == 7 and all(0 <= move <= 6 for move in valid_moves):
                print("  ✅ Valid moves detection works on empty board")
                results['passed'] += 1
            else:
                print(f"  ❌ Valid moves detection failed: {valid_moves}")
            
            # Test 2: Make move functionality
            results['total'] += 1
            new_board = ai.make_move(empty_board, 3, 1)
            
            if new_board is not None and new_board[5][3] == 1:
                print("  ✅ Make move works correctly")
                results['passed'] += 1
            else:
                print("  ❌ Make move failed or modified original board incorrectly")
            
            # Test 3: Win detection
            results['total'] += 1
            # Create a winning board
            win_board = np.zeros((6, 7), dtype=int)
            win_board[5, 0:4] = 1  # Horizontal win for player 1
            
            winner = ai.check_winner(win_board)
            if winner == 1:
                print("  ✅ Win detection works correctly")
                results['passed'] += 1
            else:
                print(f"  ❌ Win detection failed: expected 1, got {winner}")
            
            # Test 4: Move generation under time pressure
            results['total'] += 1
            start_time = time.time()
            move = ai.get_move(empty_board, time_limit=1.0)
            end_time = time.time()
            
            if 0 <= move <= 6 and (end_time - start_time) <= 1.5:
                print(f"  ✅ Move generation within time limit: {end_time - start_time:.3f}s")
                results['passed'] += 1
            else:
                print(f"  ❌ Move generation failed or too slow: {end_time - start_time:.3f}s")
                
        except Exception as e:
            print(f"  ❌ Error in basic game logic: {str(e)}")
        
        success_rate = (results['passed'] / results['total']) * 100 if results['total'] > 0 else 0
        print(f"\nBasic Logic: {results['passed']}/{results['total']} tests passed ({success_rate:.0f}%)")
        
        return results
    
    def test_strategic_play(self, AI_class):
        """Test strategic play capabilities."""
        print("\nTesting Strategic Play:")
        print("-" * 40)
        
        results = {'passed': 0, 'total': 0}
        
        try:
            ai = AI_class(player_id=1, search_depth=4)
            
            # Test 1: Take immediate win
            results['total'] += 1
            win_board = np.array([
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [1, 1, 1, 0, 0, 0, 0]  # Three in a row, can win at column 3
            ])
            
            move = ai.get_move(win_board, time_limit=2.0)
            if move == 3:
                print("  ✅ Takes immediate winning move")
                results['passed'] += 1
            else:
                print(f"  ❌ Missed immediate win: chose {move} instead of 3")
            
            # Test 2: Block opponent win
            results['total'] += 1
            block_board = np.array([
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [2, 2, 2, 0, 0, 0, 0]  # Opponent has three in a row
            ])
            
            move = ai.get_move(block_board, time_limit=2.0)
            if move == 3:
                print("  ✅ Blocks opponent's winning move")
                results['passed'] += 1
            else:
                print(f"  ⚠️ May have missed blocking opportunity: chose {move}")
                # Give partial credit if it's a reasonable move
                if 0 <= move <= 6:
                    results['passed'] += 0.5
            
            # Test 3: Prefer center columns
            results['total'] += 1
            empty_board = np.zeros((6, 7), dtype=int)
            moves = []
            for _ in range(5):  # Get multiple moves to see preference
                move = ai.get_move(empty_board, time_limit=1.0)
                moves.append(move)
                # Add the move to board for next iteration
                if move is not None and 0 <= move <= 6:
                    for row in range(5, -1, -1):
                        if empty_board[row][move] == 0:
                            empty_board[row][move] = 1
                            break
            
            center_preference = sum(1 for m in moves if m in [2, 3, 4]) / len(moves)
            if center_preference >= 0.6:
                print(f"  ✅ Shows center preference: {center_preference:.1%}")
                results['passed'] += 1
            else:
                print(f"  ⚠️ Limited center preference: {center_preference:.1%}")
                results['passed'] += 0.5
                
        except Exception as e:
            print(f"  ❌ Error in strategic play testing: {str(e)}")
        
        success_rate = (results['passed'] / results['total']) * 100 if results['total'] > 0 else 0
        print(f"\nStrategic Play: {results['passed']:.1f}/{results['total']} tests passed ({success_rate:.0f}%)")
        
        return results
    
    def test_algorithm_performance(self, AI_class):
        """Test minimax and alpha-beta performance."""
        print("\nTesting Algorithm Performance:")
        print("-" * 40)
        
        results = {'minimax_working': False, 'pruning_effective': False, 'time_efficient': True}
        
        try:
            ai_shallow = AI_class(player_id=1, search_depth=2)
            ai_deep = AI_class(player_id=1, search_depth=4)
            
            test_board = np.array([
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 0, 0, 0, 0],
                [0, 0, 0, 1, 0, 0, 0],
                [0, 0, 2, 1, 0, 0, 0],
                [2, 1, 2, 1, 2, 0, 0]
            ])
            
            # Test consistency (minimax should be deterministic)
            move1 = ai_shallow.get_move(test_board, time_limit=2.0)
            move2 = ai_shallow.get_move(test_board, time_limit=2.0)
            
            if move1 == move2 and move1 is not None:
                print("  ✅ Minimax produces consistent results")
                results['minimax_working'] = True
            else:
                print("  ⚠️ Minimax results inconsistent (may indicate randomness)")
            
            # Test depth vs time (deeper search should take longer, but not exponentially)
            start_time = time.time()
            ai_shallow.get_move(test_board, time_limit=3.0)
            shallow_time = time.time() - start_time
            
            start_time = time.time()
            ai_deep.get_move(test_board, time_limit=5.0)
            deep_time = time.time() - start_time
            
            print(f"  Depth 2 time: {shallow_time:.3f}s")
            print(f"  Depth 4 time: {deep_time:.3f}s")
            
            if deep_time > shallow_time:
                print("  ✅ Deeper search takes more time (expected)")
                if deep_time / shallow_time < 50:  # Should not be exponentially slower
                    print("  ✅ Alpha-beta pruning appears effective")
                    results['pruning_effective'] = True
                else:
                    print("  ⚠️ May be missing alpha-beta pruning (very slow)")
            
            if deep_time < 5.0:
                print("  ✅ Search completes within reasonable time")
            else:
                print("  ⚠️ Search may be too slow for tournament play")
                results['time_efficient'] = False
                
        except Exception as e:
            print(f"  ❌ Error in performance testing: {str(e)}")
        
        return results
    
    def test_tournament_performance(self, AI_class):
        """Test against baseline opponents."""
        print("\nTesting Tournament Performance:")
        print("-" * 40)
        
        results = {'vs_random': 0, 'vs_greedy': 0, 'total_games': 0}
        
        try:
            ai = AI_class(player_id=1, search_depth=4)
            game = Connect4Game()
            
            # Test against Random Player
            print("  Playing vs Random Player (5 games)...")
            random_wins = 0
            for i in range(5):
                try:
                    random_player = RandomPlayer(player_id=2)
                    winner = game.play_game(ai, random_player, verbose=False)
                    if winner == 1:
                        random_wins += 1
                    results['total_games'] += 1
                except:
                    pass
            
            results['vs_random'] = random_wins
            win_rate = (random_wins / 5) * 100
            if win_rate >= 95:
                print(f"    ✅ vs Random: {random_wins}/5 wins ({win_rate:.0f}%)")
            else:
                print(f"    ⚠️ vs Random: {random_wins}/5 wins ({win_rate:.0f}%) - should be ≥95%")
            
            # Test against Greedy Player
            print("  Playing vs Greedy Player (3 games)...")
            greedy_wins = 0
            for i in range(3):
                try:
                    greedy_player = GreedyPlayer(player_id=2)
                    winner = game.play_game(ai, greedy_player, verbose=False)
                    if winner == 1:
                        greedy_wins += 1
                    results['total_games'] += 1
                except:
                    pass
            
            results['vs_greedy'] = greedy_wins
            win_rate = (greedy_wins / 3) * 100
            if win_rate >= 80:
                print(f"    ✅ vs Greedy: {greedy_wins}/3 wins ({win_rate:.0f}%)")
            else:
                print(f"    ⚠️ vs Greedy: {greedy_wins}/3 wins ({win_rate:.0f}%) - target ≥80%")
                
        except Exception as e:
            print(f"  ❌ Error in tournament testing: {str(e)}")
        
        return results
    
    def run_tests(self):
        """Run all tests and provide comprehensive feedback."""
        print("🎮 CS5700 Assignment 3 - Connect-4 AI Tester")
        print("=" * 50)
        print(f"Testing: {self.solution_file}")
        print("=" * 50)
        
        # Load solution
        AI_class = self.load_solution()
        if not AI_class:
            return
        
        # Check completeness
        is_complete = self.check_implementation_completeness(AI_class)
        if not is_complete:
            print("\n❌ Cannot proceed with tests due to missing methods.")
            return
        
        # Test basic functionality
        basic_results = self.test_basic_game_logic(AI_class)
        
        # Test strategic play
        strategic_results = self.test_strategic_play(AI_class)
        
        # Test algorithm performance
        performance_results = self.test_algorithm_performance(AI_class)
        
        # Test tournament performance (if basic tests pass)
        tournament_results = {'vs_random': 0, 'vs_greedy': 0, 'total_games': 0}
        if basic_results['passed'] >= 3:
            tournament_results = self.test_tournament_performance(AI_class)
        else:
            print("\n⚠️ Skipping tournament tests due to basic functionality issues.")
        
        # Final assessment
        print("\n" + "=" * 50)
        print("FINAL ASSESSMENT")
        print("=" * 50)
        
        # Calculate estimated score
        score_estimate = 0
        max_score = 100
        
        # Basic functionality and minimax (45 points)
        basic_score = (basic_results['passed'] / basic_results['total']) * 25 if basic_results['total'] > 0 else 0
        strategic_score = (strategic_results['passed'] / strategic_results['total']) * 20 if strategic_results['total'] > 0 else 0
        score_estimate += basic_score + strategic_score
        
        # Algorithm performance (30 points)
        if performance_results['minimax_working']:
            score_estimate += 15
        if performance_results['pruning_effective']:
            score_estimate += 10
        if performance_results['time_efficient']:
            score_estimate += 5
        
        # Tournament performance (25 points)
        if tournament_results['total_games'] > 0:
            random_score = min((tournament_results['vs_random'] / 5) * 15, 15)
            greedy_score = min((tournament_results['vs_greedy'] / 3) * 10, 10)
            score_estimate += random_score + greedy_score
        
        print(f"Estimated Score: {score_estimate:.0f}/{max_score}")
        
        # Final recommendations
        if score_estimate >= 90:
            print("🎉 EXCELLENT! Your AI looks ready for submission!")
        elif score_estimate >= 80:
            print("👍 GOOD! Minor improvements could boost your score.")
        elif score_estimate >= 70:
            print("⚠️ DECENT. Focus on strategic play and optimization.")
        elif score_estimate >= 60:
            print("⚠️ NEEDS WORK. Check your minimax implementation.")
        else:
            print("❌ MAJOR ISSUES. Review basic game logic and algorithms.")
        
        print("\n💡 Tips:")
        print("- Ensure minimax is implemented correctly with proper recursion")
        print("- Add alpha-beta pruning to improve performance")
        print("- Test your evaluation function on different board positions")
        print("- Use the tournament system to practice against different opponents")


def main():
    if len(sys.argv) != 2:
        print("Usage: python test_solution.py your_solution.py")
        print("Example: python test_solution.py 700762718_pa3.py")
        sys.exit(1)
    
    solution_file = sys.argv[1]
    tester = StudentTester(solution_file)
    tester.run_tests()


if __name__ == "__main__":
    main()