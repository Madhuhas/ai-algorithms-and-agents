"""
Tournament Runner for Connect-4 AI Agents
This script runs tournaments between different AI agents.
"""

import numpy as np
import time
from game_engine import Connect4Game, random_player, greedy_player
from collections import defaultdict


class TournamentRunner:
    """Runs tournaments between Connect-4 AI agents."""
    
    def __init__(self, time_limit=5.0):
        """Initialize tournament runner."""
        self.time_limit = time_limit
        self.results = defaultdict(lambda: defaultdict(int))
        
    def play_match(self, player1, player2, player1_name, player2_name, games=10, verbose=False):
        """
        Play a match between two players.
        
        Args:
            player1: First player agent
            player2: Second player agent
            player1_name: Name of first player
            player2_name: Name of second player
            games: Number of games to play
            verbose: Whether to print game details
            
        Returns:
            Dictionary with match results
        """
        wins = {player1_name: 0, player2_name: 0, 'draws': 0}
        times = {player1_name: [], player2_name: []}
        
        # Play half the games with each player going first
        for i in range(games):
            if verbose:
                print(f"\nGame {i+1}/{games}")
                
            game = Connect4Game()
            
            # Alternate who goes first
            if i % 2 == 0:
                p1, p2 = player1, player2
                p1_name, p2_name = player1_name, player2_name
            else:
                p1, p2 = player2, player1
                p1_name, p2_name = player2_name, player1_name
            
            # Play the game
            winner = game.play_game(p1, p2, verbose=False, time_limit=self.time_limit)
            
            # Record results
            if winner == 1:
                wins[p1_name] += 1
            elif winner == 2:
                wins[p2_name] += 1
            else:
                wins['draws'] += 1
        
        return wins
    
    def run_tournament(self, agents, games_per_match=10, verbose=True):
        """
        Run a round-robin tournament between multiple agents.
        
        Args:
            agents: Dictionary mapping agent names to agent objects
            games_per_match: Number of games per match
            verbose: Whether to print results
            
        Returns:
            Tournament results
        """
        agent_names = list(agents.keys())
        n_agents = len(agent_names)
        
        # Initialize results table
        results = defaultdict(lambda: defaultdict(int))
        
        # Play all pairwise matches
        for i in range(n_agents):
            for j in range(i + 1, n_agents):
                name1, name2 = agent_names[i], agent_names[j]
                agent1, agent2 = agents[name1], agents[name2]
                
                if verbose:
                    print(f"\n{'='*50}")
                    print(f"Match: {name1} vs {name2}")
                    print(f"{'='*50}")
                
                # Play match
                match_results = self.play_match(
                    agent1, agent2, name1, name2, 
                    games=games_per_match, verbose=False
                )
                
                # Update results
                results[name1]['wins'] += match_results[name1]
                results[name1]['losses'] += match_results[name2]
                results[name1]['draws'] += match_results['draws']
                results[name1]['games'] += games_per_match
                
                results[name2]['wins'] += match_results[name2]
                results[name2]['losses'] += match_results[name1]
                results[name2]['draws'] += match_results['draws']
                results[name2]['games'] += games_per_match
                
                if verbose:
                    print(f"{name1} wins: {match_results[name1]}")
                    print(f"{name2} wins: {match_results[name2]}")
                    print(f"Draws: {match_results['draws']}")
                    
                    win_rate1 = match_results[name1] / games_per_match * 100
                    win_rate2 = match_results[name2] / games_per_match * 100
                    print(f"{name1} win rate: {win_rate1:.1f}%")
                    print(f"{name2} win rate: {win_rate2:.1f}%")
        
        # Calculate final statistics
        for name in agent_names:
            if results[name]['games'] > 0:
                results[name]['win_rate'] = results[name]['wins'] / results[name]['games']
                results[name]['points'] = results[name]['wins'] + 0.5 * results[name]['draws']
        
        return dict(results)
    
    def print_tournament_results(self, results):
        """Print tournament results in a nice format."""
        print(f"\n{'='*60}")
        print("TOURNAMENT RESULTS")
        print(f"{'='*60}")
        
        # Sort by points
        sorted_agents = sorted(
            results.items(), 
            key=lambda x: x[1].get('points', 0), 
            reverse=True
        )
        
        # Print header
        print(f"{'Rank':<6}{'Agent':<20}{'Wins':<8}{'Losses':<8}{'Draws':<8}{'Win%':<8}{'Points':<8}")
        print("-" * 60)
        
        # Print results
        for rank, (name, stats) in enumerate(sorted_agents, 1):
            win_rate = stats.get('win_rate', 0) * 100
            print(f"{rank:<6}{name:<20}{stats['wins']:<8}{stats['losses']:<8}"
                  f"{stats['draws']:<8}{win_rate:<8.1f}{stats.get('points', 0):<8.1f}")
        
        print(f"{'='*60}")


class MinimaxBaseline:
    """Baseline minimax player with configurable depth."""
    
    def __init__(self, player_id=1, depth=3):
        """Initialize baseline minimax player."""
        self.player_id = player_id
        self.opponent_id = 3 - player_id
        self.depth = depth
        
    def get_move(self, board, time_limit=None):
        """Get move using basic minimax."""
        _, best_col = self.minimax(board, self.depth, True, -float('inf'), float('inf'))
        return best_col
    
    def minimax(self, board, depth, maximizing, alpha, beta):
        """Basic minimax implementation."""
        valid_moves = [col for col in range(7) if board[0, col] == 0]
        
        # Check terminal states
        winner = self.check_winner_full(board)
        if winner == self.player_id:
            return 10000 - (self.depth - depth), 0
        elif winner == self.opponent_id:
            return -10000 + (self.depth - depth), 0
        elif len(valid_moves) == 0:
            return 0, 0
        elif depth == 0:
            return self.evaluate_simple(board), 0
        
        best_col = valid_moves[0]
        
        if maximizing:
            max_eval = -float('inf')
            for col in valid_moves:
                new_board = self.make_move(board, col, self.player_id)
                eval_score, _ = self.minimax(new_board, depth - 1, False, alpha, beta)
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_col = col
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return max_eval, best_col
        else:
            min_eval = float('inf')
            for col in valid_moves:
                new_board = self.make_move(board, col, self.opponent_id)
                eval_score, _ = self.minimax(new_board, depth - 1, True, alpha, beta)
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_col = col
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return min_eval, best_col
    
    def make_move(self, board, col, player):
        """Make a move on a copy of the board."""
        new_board = board.copy()
        for row in range(5, -1, -1):
            if new_board[row, col] == 0:
                new_board[row, col] = player
                break
        return new_board
    
    def evaluate_simple(self, board):
        """Simple evaluation function."""
        score = 0
        
        # Prefer center column
        center_col = 3
        for row in range(6):
            if board[row, center_col] == self.player_id:
                score += 3
            elif board[row, center_col] == self.opponent_id:
                score -= 3
        
        return score
    
    def check_winner_full(self, board):
        """Check for winner on the board."""
        # Check all possible winning positions
        # Horizontal
        for row in range(6):
            for col in range(4):
                window = board[row, col:col+4]
                if window[0] != 0 and all(window[0] == w for w in window):
                    return int(window[0])
        
        # Vertical
        for row in range(3):
            for col in range(7):
                window = board[row:row+4, col]
                if window[0] != 0 and all(window[0] == w for w in window):
                    return int(window[0])
        
        # Diagonal (positive slope)
        for row in range(3):
            for col in range(4):
                window = [board[row+i, col+i] for i in range(4)]
                if window[0] != 0 and all(window[0] == w for w in window):
                    return int(window[0])
        
        # Diagonal (negative slope)
        for row in range(3, 6):
            for col in range(4):
                window = [board[row-i, col+i] for i in range(4)]
                if window[0] != 0 and all(window[0] == w for w in window):
                    return int(window[0])
        
        return 0


# Example usage
if __name__ == "__main__":
    # Create tournament runner
    tournament = TournamentRunner(time_limit=5.0)
    
    # Define agents
    agents = {
        'Random': random_player,
        'Greedy': greedy_player,
        'Minimax-3': MinimaxBaseline(player_id=1, depth=3)
    }
    
    # Run tournament
    print("Running Connect-4 Tournament")
    print("=" * 60)
    results = tournament.run_tournament(agents, games_per_match=10, verbose=True)
    
    # Print final results
    tournament.print_tournament_results(results)