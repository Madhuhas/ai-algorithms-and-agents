"""
CS5700 - Assignment 3: Connect-4 Game AI Agent
Starter Code

Student Name: [YOUR NAME HERE]
Student ID: [YOUR ID HERE]

This file contains the template for implementing a Connect-4 AI agent.
Complete all TODO sections to finish the assignment.
"""

import numpy as np
import time
import math


class Connect4AI:
    """AI agent that plays Connect-4 using minimax with alpha-beta pruning."""
    
    def __init__(self, player_id=1, search_depth=5):
        """
        Initialize the AI agent.
        
        Args:
            player_id: 1 or 2, indicating which player this AI represents
            search_depth: Maximum depth for minimax search
        """
        self.player_id = player_id
        self.opponent_id = 3 - player_id
        self.search_depth = search_depth
        self.nodes_explored = 0
        
        # You may want to add more initialization here
        # For example, transposition tables, opening book, etc.
        
    def get_move(self, board, time_limit=None):
        """
        Get the AI's move for the current board state.
        
        Args:
            board: 6x7 numpy array (0=empty, 1=player1, 2=player2)
            time_limit: Optional time limit in seconds
            
        Returns:
            Column index (0-6) for the chosen move
        """
        self.nodes_explored = 0
        start_time = time.time()
        
        # TODO: Implement move selection
        # Consider implementing iterative deepening if time_limit is provided
        
        # Get valid moves
        valid_moves = self.get_valid_moves(board)
        
        if len(valid_moves) == 0:
            return 0  # No valid moves
        
        if len(valid_moves) == 1:
            return valid_moves[0]  # Only one valid move
        
        # TODO: Call minimax to find the best move
        best_move = valid_moves[0]  # Placeholder
        best_score = -math.inf
        
        # Your minimax implementation here
        
        return best_move
    
    def minimax(self, board, depth, maximizing_player, alpha=-math.inf, beta=math.inf):
        """
        Minimax algorithm with alpha-beta pruning.
        
        Args:
            board: Current board state
            depth: Remaining search depth
            maximizing_player: True if maximizing, False if minimizing
            alpha: Alpha value for pruning
            beta: Beta value for pruning
            
        Returns:
            (score, best_column) tuple
        """
        self.nodes_explored += 1
        
        # TODO: Implement minimax with alpha-beta pruning
        # 1. Check for terminal states (win/loss/draw) or depth limit
        # 2. If maximizing, find move with highest score
        # 3. If minimizing, find move with lowest score
        # 4. Use alpha-beta pruning to skip unnecessary branches
        
        # Placeholder return
        return (0, 0)
    
    def evaluate_board(self, board):
        """
        Evaluate the current board position.
        
        Args:
            board: Current board state
            
        Returns:
            Numeric score (positive favors AI, negative favors opponent)
        """
        # TODO: Implement a sophisticated evaluation function
        # Consider:
        # 1. Win/loss states (return very high/low values)
        # 2. Number of potential four-in-a-rows for each player
        # 3. Center column control
        # 4. Blocking opponent threats
        
        score = 0
        
        # Example: Check for wins
        winner = self.check_winner(board)
        if winner == self.player_id:
            return 10000
        elif winner == self.opponent_id:
            return -10000
        
        # TODO: Add more evaluation criteria
        
        return score
    
    def count_windows(self, board, player, window_size):
        """
        Count the number of windows of a given size for a player.
        A window is a potential winning configuration.
        
        Args:
            board: Current board state
            player: Player ID to count windows for
            window_size: Size of the window (2, 3, or 4)
            
        Returns:
            Number of windows found
        """
        count = 0
        
        # TODO: Count horizontal, vertical, and diagonal windows
        # A window of size 3 for player 1 might look like: [1, 1, 1, 0]
        # This represents three pieces in a row with an empty space
        
        return count
    
    def get_valid_moves(self, board):
        """Get list of valid column indices."""
        return [col for col in range(7) if board[0, col] == 0]
    
    def make_move(self, board, col, player):
        """
        Apply a move to the board (return new board).
        
        Args:
            board: Current board state
            col: Column to play in
            player: Player making the move
            
        Returns:
            New board state after the move
        """
        new_board = board.copy()
        for row in range(5, -1, -1):
            if new_board[row, col] == 0:
                new_board[row, col] = player
                break
        return new_board
    
    def check_winner(self, board):
        """
        Check if there's a winner on the board.
        
        Args:
            board: Current board state
            
        Returns:
            Winner player ID (1 or 2) or 0 if no winner
        """
        # TODO: Implement win checking for all directions
        # Check horizontal, vertical, and both diagonals
        
        # Check horizontal
        for row in range(6):
            for col in range(4):
                window = board[row, col:col+4]
                if self.check_window_winner(window):
                    return int(window[0])
        
        # TODO: Add vertical and diagonal checks
        
        return 0
    
    def check_window_winner(self, window):
        """Check if a window of 4 positions has a winner."""
        if len(window) == 4 and window[0] != 0 and all(window[0] == w for w in window):
            return True
        return False
    
    def is_terminal_state(self, board):
        """
        Check if the board represents a terminal state.
        
        Args:
            board: Current board state
            
        Returns:
            (is_terminal, winner) tuple
        """
        # Check for winner
        winner = self.check_winner(board)
        if winner != 0:
            return (True, winner)
        
        # Check for draw (board full)
        if len(self.get_valid_moves(board)) == 0:
            return (True, 0)
        
        return (False, 0)
    
    def order_moves(self, board, moves):
        """
        Order moves for better alpha-beta pruning.
        
        Args:
            board: Current board state
            moves: List of valid moves
            
        Returns:
            Ordered list of moves
        """
        # TODO: Implement move ordering
        # Consider:
        # 1. Center column first
        # 2. Moves that create threats
        # 3. Moves that block opponent threats
        
        # Simple example: prefer center columns
        center = 3
        moves_with_distance = [(abs(center - move), move) for move in moves]
        moves_with_distance.sort()
        
        return [move for _, move in moves_with_distance]


# Test your implementation
if __name__ == "__main__":
    # Create a test board
    test_board = np.array([
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, 0],
        [0, 0, 0, 1, 0, 0, 0],
        [0, 0, 2, 1, 0, 0, 0],
        [0, 2, 1, 2, 1, 0, 0]
    ])
    
    # Create AI agent
    ai = Connect4AI(player_id=1, search_depth=4)
    
    # Get AI's move
    print("Test board:")
    for row in test_board:
        print(row)
    
    move = ai.get_move(test_board)
    print(f"\nAI chooses column: {move}")
    print(f"Nodes explored: {ai.nodes_explored}")