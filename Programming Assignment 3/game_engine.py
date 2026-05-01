"""
Connect-4 Game Engine
This file provides the game mechanics for Connect-4.
Students should use this for testing their AI agents.
"""

import numpy as np
import time


class Connect4Game:
    """Connect-4 game engine with all game mechanics."""
    
    def __init__(self):
        """Initialize a new game."""
        self.rows = 6
        self.cols = 7
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.game_over = False
        self.winner = 0
        self.move_history = []
        
    def reset(self):
        """Reset the game to initial state."""
        self.board = np.zeros((self.rows, self.cols), dtype=int)
        self.current_player = 1
        self.game_over = False
        self.winner = 0
        self.move_history = []
        
    def get_valid_moves(self):
        """Get list of valid column indices."""
        return [col for col in range(self.cols) if self.board[0, col] == 0]
    
    def is_valid_move(self, col):
        """Check if a move is valid."""
        return 0 <= col < self.cols and self.board[0, col] == 0
    
    def make_move(self, col):
        """
        Make a move in the specified column.
        
        Args:
            col: Column index (0-6)
            
        Returns:
            True if move was made, False if invalid
        """
        if not self.is_valid_move(col) or self.game_over:
            return False
        
        # Find the lowest empty row in the column
        for row in range(self.rows - 1, -1, -1):
            if self.board[row, col] == 0:
                self.board[row, col] = self.current_player
                self.move_history.append((self.current_player, col))
                
                # Check for winner
                if self.check_winner(row, col):
                    self.game_over = True
                    self.winner = self.current_player
                elif len(self.get_valid_moves()) == 0:
                    self.game_over = True
                    self.winner = 0  # Draw
                else:
                    # Switch players
                    self.current_player = 3 - self.current_player
                
                return True
        
        return False
    
    def check_winner(self, last_row, last_col):
        """
        Check if the last move created a winning connection.
        
        Args:
            last_row: Row of last move
            last_col: Column of last move
            
        Returns:
            True if current player won
        """
        player = self.board[last_row, last_col]
        
        # Check horizontal
        count = 1
        # Check left
        col = last_col - 1
        while col >= 0 and self.board[last_row, col] == player:
            count += 1
            col -= 1
        # Check right
        col = last_col + 1
        while col < self.cols and self.board[last_row, col] == player:
            count += 1
            col += 1
        if count >= 4:
            return True
        
        # Check vertical
        count = 1
        # Check down (no need to check up since pieces fall down)
        row = last_row + 1
        while row < self.rows and self.board[row, last_col] == player:
            count += 1
            row += 1
        if count >= 4:
            return True
        
        # Check diagonal (top-left to bottom-right)
        count = 1
        # Check up-left
        row, col = last_row - 1, last_col - 1
        while row >= 0 and col >= 0 and self.board[row, col] == player:
            count += 1
            row -= 1
            col -= 1
        # Check down-right
        row, col = last_row + 1, last_col + 1
        while row < self.rows and col < self.cols and self.board[row, col] == player:
            count += 1
            row += 1
            col += 1
        if count >= 4:
            return True
        
        # Check diagonal (top-right to bottom-left)
        count = 1
        # Check up-right
        row, col = last_row - 1, last_col + 1
        while row >= 0 and col < self.cols and self.board[row, col] == player:
            count += 1
            row -= 1
            col += 1
        # Check down-left
        row, col = last_row + 1, last_col - 1
        while row < self.rows and col >= 0 and self.board[row, col] == player:
            count += 1
            row += 1
            col -= 1
        if count >= 4:
            return True
        
        return False
    
    def get_board_copy(self):
        """Get a copy of the current board state."""
        return self.board.copy()
    
    def print_board(self):
        """Print the current board state."""
        print("\n  0 1 2 3 4 5 6")
        print(" " + "-" * 15)
        for row in range(self.rows):
            print(f"{row}|", end="")
            for col in range(self.cols):
                if self.board[row, col] == 0:
                    print(" ", end=" ")
                elif self.board[row, col] == 1:
                    print("X", end=" ")
                else:
                    print("O", end=" ")
            print("|")
        print(" " + "-" * 15)
        print("  0 1 2 3 4 5 6\n")
    
    def play_game(self, player1, player2, verbose=True, time_limit=5.0):
        """
        Play a game between two players.
        
        Args:
            player1: Player object with get_move(board) method
            player2: Player object with get_move(board) method
            verbose: Whether to print game progress
            time_limit: Time limit per move in seconds
            
        Returns:
            Winner (1, 2, or 0 for draw)
        """
        self.reset()
        players = {1: player1, 2: player2}
        
        while not self.game_over:
            if verbose:
                self.print_board()
                print(f"Player {self.current_player}'s turn")
            
            # Get move from current player
            current_player_obj = players[self.current_player]
            board_copy = self.get_board_copy()
            
            # Time the move
            start_time = time.time()
            try:
                if hasattr(current_player_obj, 'get_move'):
                    # AI agent with get_move method
                    if 'time_limit' in current_player_obj.get_move.__code__.co_varnames:
                        move = current_player_obj.get_move(board_copy, time_limit)
                    else:
                        move = current_player_obj.get_move(board_copy)
                else:
                    # Function-based player
                    move = current_player_obj(board_copy)
                    
                elapsed_time = time.time() - start_time
                
                # Check time limit
                if elapsed_time > time_limit:
                    if verbose:
                        print(f"Player {self.current_player} exceeded time limit ({elapsed_time:.2f}s > {time_limit}s)")
                    # Forfeit the game
                    self.game_over = True
                    self.winner = 3 - self.current_player
                    break
                    
            except Exception as e:
                if verbose:
                    print(f"Player {self.current_player} crashed: {e}")
                # Forfeit the game
                self.game_over = True
                self.winner = 3 - self.current_player
                break
            
            # Make the move
            if not self.make_move(move):
                if verbose:
                    print(f"Player {self.current_player} made invalid move: {move}")
                # Forfeit the game
                self.game_over = True
                self.winner = 3 - self.current_player
                break
            
            if verbose:
                print(f"Player {3 - self.current_player} played column {move}")
        
        if verbose:
            self.print_board()
            if self.winner == 0:
                print("Game ended in a draw!")
            else:
                print(f"Player {self.winner} wins!")
        
        return self.winner


# Baseline players for testing
def random_player(board):
    """Random player that selects random valid moves."""
    import random
    valid_moves = [col for col in range(7) if board[0, col] == 0]
    return random.choice(valid_moves) if valid_moves else 0


def greedy_player(board):
    """Greedy player that takes immediate wins and blocks immediate losses."""
    valid_moves = [col for col in range(7) if board[0, col] == 0]
    
    # Determine which player we are (player who has fewer pieces + 1)
    player1_count = np.sum(board == 1)
    player2_count = np.sum(board == 2)
    current_player = 1 if player1_count <= player2_count else 2
    opponent = 3 - current_player
    
    # Check for immediate wins
    for col in valid_moves:
        # Find where the piece would land
        for row in range(5, -1, -1):
            if board[row, col] == 0:
                # Try the move
                test_board = board.copy()
                test_board[row, col] = current_player
                
                # Check if this wins
                if check_win_at_position(test_board, row, col, current_player):
                    return col
                break
    
    # Check for immediate losses to block
    for col in valid_moves:
        # Find where the piece would land
        for row in range(5, -1, -1):
            if board[row, col] == 0:
                # Try opponent's move
                test_board = board.copy()
                test_board[row, col] = opponent
                
                # Check if opponent wins
                if check_win_at_position(test_board, row, col, opponent):
                    return col
                break
    
    # Otherwise play center column if available
    if 3 in valid_moves:
        return 3
    
    # Otherwise random
    import random
    return random.choice(valid_moves) if valid_moves else 0


def check_win_at_position(board, row, col, player):
    """Check if placing a piece at (row, col) creates a win for player."""
    # Similar logic to check_winner but as a standalone function
    rows, cols = 6, 7
    
    # Check horizontal
    count = 1
    # Left
    c = col - 1
    while c >= 0 and board[row, c] == player:
        count += 1
        c -= 1
    # Right
    c = col + 1
    while c < cols and board[row, c] == player:
        count += 1
        c += 1
    if count >= 4:
        return True
    
    # Check vertical
    count = 1
    # Down
    r = row + 1
    while r < rows and board[r, col] == player:
        count += 1
        r += 1
    if count >= 4:
        return True
    
    # Check diagonal 1
    count = 1
    # Up-left
    r, c = row - 1, col - 1
    while r >= 0 and c >= 0 and board[r, c] == player:
        count += 1
        r -= 1
        c -= 1
    # Down-right
    r, c = row + 1, col + 1
    while r < rows and c < cols and board[r, c] == player:
        count += 1
        r += 1
        c += 1
    if count >= 4:
        return True
    
    # Check diagonal 2
    count = 1
    # Up-right
    r, c = row - 1, col + 1
    while r >= 0 and c < cols and board[r, c] == player:
        count += 1
        r -= 1
        c += 1
    # Down-left
    r, c = row + 1, col - 1
    while r < rows and c >= 0 and board[r, c] == player:
        count += 1
        r += 1
        c -= 1
    if count >= 4:
        return True
    
    return False


# Example usage
if __name__ == "__main__":
    # Play a game between random players
    game = Connect4Game()
    winner = game.play_game(random_player, greedy_player, verbose=True)
    print(f"Final winner: Player {winner}")