"""
CS5700 - Assignment 3: Connect-4 Game AI Agent
Student Name: Sai Madhuhas Kotini
Student ID: 700762696

This file contains a Connect-4 AI agent that uses minimax with alpha-beta pruning.
"""

import numpy as np
import time
import math


class Connect4AI:
    """AI agent that plays Connect-4 using minimax with alpha-beta pruning."""
    
    def __init__(self, player_id=1, search_depth=5):
        """Initialize the AI agent."""
        self.player_id = player_id
        self.opponent_id = 3 - player_id
        self.search_depth = search_depth
        self.nodes_explored = 0
        
    def get_move(self, board, time_limit=None):
        """Get the AI's move for the current board state."""
        self.nodes_explored = 0
        self.start_time = time.time()
        self.time_limit = time_limit
        
        valid_moves = self.get_valid_moves(board)
        
        if len(valid_moves) == 0:
            return 0
        if len(valid_moves) == 1:
            return valid_moves[0]
        
        ordered_moves = self.order_moves(board, valid_moves)
        
        # Check for immediate winning move
        for col in ordered_moves:
            new_board = self.make_move(board, col, self.player_id)
            winner = self.check_winner(new_board)
            if winner == self.player_id:
                return col
        
        # Check for immediate blocking move
        for col in ordered_moves:
            new_board = self.make_move(board, col, self.opponent_id)
            winner = self.check_winner(new_board)
            if winner == self.opponent_id:
                return col
        
        # Use minimax
        best_move = ordered_moves[0]
        best_score = -math.inf
        alpha = -math.inf
        beta = math.inf
        
        for col in ordered_moves:
            new_board = self.make_move(board, col, self.player_id)
            score, _ = self.minimax(new_board, self.search_depth - 1, False, alpha, beta)
            if score > best_score:
                best_score = score
                best_move = col
            alpha = max(alpha, score)
        
        return best_move
    
    def minimax(self, board, depth, maximizing_player, alpha=-math.inf, beta=math.inf):
        """Minimax algorithm with alpha-beta pruning."""
        self.nodes_explored += 1
        if self.time_limit is not None and time.time() - self.start_time > self.time_limit:
            return (self.evaluate_board(board), 0)
        
        is_terminal, winner = self.is_terminal_state(board)
        
        if is_terminal:
            if winner == self.player_id:
                return (10000 + depth, 0)
            elif winner == self.opponent_id:
                return (-10000 - depth, 0)
            else:
                return (0, 0)
        
        if depth == 0:
            return (self.evaluate_board(board), 0)
        
        valid_moves = self.get_valid_moves(board)
        
        if len(valid_moves) == 0:
            return (0, 0)
        
        ordered_moves = self.order_moves(board, valid_moves)
        
        if maximizing_player:
            max_eval = -math.inf
            best_col = ordered_moves[0]
            for col in ordered_moves:
                new_board = self.make_move(board, col, self.player_id)
                eval_score, _ = self.minimax(new_board, depth - 1, False, alpha, beta)
                if eval_score > max_eval:
                    max_eval = eval_score
                    best_col = col
                alpha = max(alpha, eval_score)
                if beta <= alpha:
                    break
            return (max_eval, best_col)
        else:
            min_eval = math.inf
            best_col = ordered_moves[0]
            for col in ordered_moves:
                new_board = self.make_move(board, col, self.opponent_id)
                eval_score, _ = self.minimax(new_board, depth - 1, True, alpha, beta)
                if eval_score < min_eval:
                    min_eval = eval_score
                    best_col = col
                beta = min(beta, eval_score)
                if beta <= alpha:
                    break
            return (min_eval, best_col)
    
    def evaluate_board(self, board):
        """Evaluate the current board position."""
        score = 0
        
        winner = self.check_winner(board)
        if winner == self.player_id:
            return 10000
        elif winner == self.opponent_id:
            return -10000
        
        # Simple and fast evaluation
        ai_score = self._evaluate_player(board, self.player_id)
        opp_score = self._evaluate_player(board, self.opponent_id)
        
        return ai_score - opp_score
    
    def _evaluate_player(self, board, player):
        """Quick evaluation for a player."""
        score = 0
        
        # Count horizontal windows
        for row in range(6):
            for col in range(4):
                window = board[row, col:col+4]
                score += self._score_window(window, player)
        
        # Count vertical windows
        for row in range(3):
            for col in range(7):
                window = board[row:row+4, col]
                score += self._score_window(window, player)
        
        # Count diagonal windows (top-left to bottom-right)
        for row in range(3):
            for col in range(4):
                window = [board[row+i, col+i] for i in range(4)]
                score += self._score_window(np.array(window), player)
        
        # Count diagonal windows (top-right to bottom-left)
        for row in range(3, 6):
            for col in range(4):
                window = [board[row-i, col+i] for i in range(4)]
                score += self._score_window(np.array(window), player)
        
        # Center column bonus
        center_col = 3
        for row in range(6):
            if board[row, center_col] == player:
                score += 2
        
        return score
    
    def _score_window(self, window, player):
        """Score a window based on pieces."""
        player_count = np.sum(window == player)
        empty_count = np.sum(window == 0)
        
        if player_count == 4:
            return 100
        elif player_count == 3 and empty_count == 1:
            return 10
        elif player_count == 2 and empty_count == 2:
            return 2
        return 0
    
    def count_windows(self, board, player, window_size):
        """Count windows of given size for a player."""
        count = 0
        num_rows = 6
        num_cols = 7
        
        # Horizontal
        for row in range(num_rows):
            for col in range(num_cols - window_size + 1):
                window = board[row, col:col+window_size]
                count += self._check_window_count(window, player)
        
        # Vertical
        for row in range(num_rows - window_size + 1):
            for col in range(num_cols):
                window = board[row:row+window_size, col]
                count += self._check_window_count(window, player)
        
        # Diagonal (top-left to bottom-right)
        for row in range(num_rows - window_size + 1):
            for col in range(num_cols - window_size + 1):
                window = [board[row+i, col+i] for i in range(window_size)]
                count += self._check_window_count(np.array(window), player)
        
        # Diagonal (top-right to bottom-left)
        for row in range(window_size - 1, num_rows):
            for col in range(num_cols - window_size + 1):
                window = [board[row-i, col+i] for i in range(window_size)]
                count += self._check_window_count(np.array(window), player)
        
        return count
    
    def _check_window_count(self, window, player):
        """Check window for player pieces."""
        player_count = np.sum(window == player)
        empty_count = np.sum(window == 0)
        if player_count > 0 and empty_count == (len(window) - player_count):
            return player_count
        return 0
    
    def get_valid_moves(self, board):
        """Get list of valid column indices."""
        return [col for col in range(7) if board[0, col] == 0]
    
    def make_move(self, board, col, player):
        """Apply a move to the board (return new board)."""
        new_board = board.copy()
        for row in range(5, -1, -1):
            if new_board[row, col] == 0:
                new_board[row, col] = player
                break
        return new_board
    
    def check_winner(self, board):
        """Check if there's a winner on the board."""
        num_rows = 6
        num_cols = 7
        
        # Check horizontal
        for row in range(num_rows):
            for col in range(num_cols - 3):
                window = board[row, col:col+4]
                if self.check_window_winner(window):
                    return int(window[0])
        
        # Check vertical
        for row in range(num_rows - 3):
            for col in range(num_cols):
                window = board[row:row+4, col]
                if self.check_window_winner(window):
                    return int(window[0])
        
        # Check diagonal (top-left to bottom-right)
        for row in range(num_rows - 3):
            for col in range(num_cols - 3):
                window = [board[row+i, col+i] for i in range(4)]
                if self.check_window_winner(np.array(window)):
                    return int(window[0])
        
        # Check diagonal (top-right to bottom-left)
        for row in range(3, num_rows):
            for col in range(num_cols - 3):
                window = [board[row-i, col+i] for i in range(4)]
                if self.check_window_winner(np.array(window)):
                    return int(window[0])
        
        return 0
    
    def check_window_winner(self, window):
        """Check if a window has a winner."""
        if len(window) == 4 and window[0] != 0 and all(window[0] == w for w in window):
            return True
        return False
    
    def is_terminal_state(self, board):
        """Check if board is terminal."""
        winner = self.check_winner(board)
        if winner != 0:
            return (True, winner)
        if len(self.get_valid_moves(board)) == 0:
            return (True, 0)
        return (False, 0)
    
    def order_moves(self, board, moves):
        """Order moves for better alpha-beta pruning."""
        center = 3
        moves_with_priority = []
        
        for move in moves:
            distance_from_center = abs(center - move)
            priority = distance_from_center
            
            new_board = self.make_move(board, move, self.player_id)
            if self.check_winner(new_board) == self.player_id:
                priority = -1
            
            new_board = self.make_move(board, move, self.opponent_id)
            if self.check_winner(new_board) == self.opponent_id:
                priority = -2
            
            moves_with_priority.append((priority, move))
        
        moves_with_priority.sort()
        return [move for _, move in moves_with_priority]
