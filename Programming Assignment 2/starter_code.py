"""
CS5700 - Assignment 2: Sudoku Solver with Constraint Satisfaction
Starter Code

Student Name: [YOUR NAME HERE]
Student ID: [YOUR ID HERE]

This file contains the template for implementing a Sudoku solver using CSP techniques.
Complete all TODO sections to finish the assignment.
"""

import time
import copy


class SudokuSolver:
    """Sudoku solver using constraint satisfaction techniques."""
    
    def __init__(self):
        """Initialize the Sudoku solver."""
        self.size = 9
        self.box_size = 3
        self.backtracks = 0
        
    def solve(self, puzzle, use_mrv=True, use_forward_checking=True, use_ac3=True):
        """
        Main solving method with configurable optimizations.
        
        Args:
            puzzle: 9x9 list of lists (0 for empty cells)
            use_mrv: Enable Minimum Remaining Values heuristic
            use_forward_checking: Enable forward checking
            use_ac3: Enable AC-3 algorithm
            
        Returns:
            Dictionary with solution and statistics
        """
        start_time = time.time()
        self.backtracks = 0
        techniques_used = []
        
        # TODO: Add input validation
        # Validate puzzle format (9x9 grid, integers 0-9)
        if not self.validate_puzzle_format(puzzle):
            return {
                'solution': None,
                'is_valid': False,
                'backtracks': 0,
                'time_taken': time.time() - start_time,
                'techniques_used': [],
                'error': 'Invalid puzzle format'
            }
        
        # Make a copy to avoid modifying the original
        working_puzzle = copy.deepcopy(puzzle)
        
        # TODO: Implement the main solving logic
        # 1. If use_ac3, apply AC-3 preprocessing
        # 2. Call your backtracking search function
        # 3. Track which techniques were used
        
        # Placeholder - replace with actual implementation
        solution = None
        is_valid = False
        
        end_time = time.time()
        
        return {
            'solution': solution,
            'is_valid': is_valid,
            'backtracks': self.backtracks,
            'time_taken': end_time - start_time,
            'techniques_used': techniques_used
        }
    
    def backtrack_search(self, puzzle, domains=None, use_mrv=True, use_forward_checking=True):
        """
        Recursive backtracking search with optional optimizations.
        
        Args:
            puzzle: Current state of the puzzle
            domains: Dictionary mapping (row, col) to set of possible values
            use_mrv: Whether to use MRV heuristic
            use_forward_checking: Whether to use forward checking
            
        Returns:
            Solved puzzle or None if no solution exists
        """
        # TODO: Implement backtracking search
        # 1. Check if puzzle is complete
        # 2. Select unassigned variable (with or without MRV)
        # 3. Try each value in the domain
        # 4. If forward checking enabled, maintain arc consistency
        # 5. Recursively solve
        # 6. Backtrack if necessary
        
        pass
    
    def is_complete(self, puzzle):
        """Check if the puzzle is completely filled."""
        # TODO: Check if all cells are filled (no zeros)
        # Hint: Iterate through all cells and return False if any cell is 0
        # Return True if all cells have values 1-9
        pass
    
    def is_valid_move(self, puzzle, row, col, num):
        """
        Check if placing num at (row, col) is valid.
        
        Args:
            puzzle: Current puzzle state
            row: Row index (0-8)
            col: Column index (0-8)
            num: Number to place (1-9)
            
        Returns:
            True if the move is valid, False otherwise
        """
        # TODO: Implement constraint checking
        # 1. Check row constraint: num should not appear in the same row
        # 2. Check column constraint: num should not appear in the same column  
        # 3. Check 3x3 box constraint: num should not appear in the same 3x3 box
        # Hint: For 3x3 box, use (row // 3) * 3 and (col // 3) * 3 to find box start
        # Remember to exclude the current cell (row, col) from the checks
        
        pass
    
    def get_candidates(self, puzzle, row, col):
        """
        Get all valid numbers for a cell.
        
        Args:
            puzzle: Current puzzle state
            row: Row index
            col: Column index
            
        Returns:
            Set of valid numbers for the cell
        """
        # TODO: Return set of numbers 1-9 that are valid for this cell
        # Hint: Start with set(range(1, 10)) and remove invalid numbers
        # Use is_valid_move() to check which numbers are valid
        # If cell is already filled, return set with that number
        candidates = set()
        
        return candidates
    
    def select_unassigned_variable(self, puzzle, domains=None, use_mrv=True):
        """
        Select next variable to assign using heuristics.
        
        Args:
            puzzle: Current puzzle state
            domains: Current domains for each variable
            use_mrv: Whether to use MRV heuristic
            
        Returns:
            (row, col) tuple of selected cell, or None if puzzle is complete
        """
        # TODO: Implement variable selection
        # If use_mrv is False, return any unassigned variable (puzzle[r][c] == 0)
        # If use_mrv is True:
        #   1. Find variable with minimum remaining values (smallest domain)
        #   2. Use degree heuristic for tie-breaking (most constraints with unassigned variables)
        # Hint: If domains is None, create domains using get_candidates()
        # Return (row, col) tuple or None if puzzle is complete
        
        pass
    
    def forward_check(self, puzzle, domains, row, col, num):
        """
        Apply forward checking after assignment.
        
        Args:
            puzzle: Current puzzle state
            domains: Current domains for each variable
            row: Row of assigned cell
            col: Column of assigned cell
            num: Value assigned
            
        Returns:
            Updated domains after forward checking, or None if inconsistency detected
        """
        # TODO: Implement forward checking
        # 1. Create a copy of domains to avoid modifying original
        # 2. Remove num from domains of all cells in same row, column, and box
        # 3. Return None if any domain becomes empty (inconsistency detected)
        # 4. Return updated domains otherwise
        # Hint: Use get_related_cells() to find affected cells
        # Hint: Use copy.deepcopy() to copy domains safely
        
        pass
    
    def ac3(self, puzzle, domains=None):
        """
        Apply AC-3 algorithm for arc consistency.
        
        Args:
            puzzle: Current puzzle state
            domains: Initial domains (will be created if None)
            
        Returns:
            (consistent, domains) tuple where consistent is True if AC-3 succeeds
        """
        # TODO: Implement AC-3 algorithm
        # 1. Initialize domains if None (use get_candidates() for each cell)
        # 2. Initialize queue with all arcs (pairs of related cells)
        # 3. Process arcs until queue is empty:
        #    - For each arc (Xi, Xj), check if Xi's domain needs revision
        #    - If domain changes, add all arcs (Xk, Xi) back to queue
        # 4. If any domain becomes empty, return (False, None)
        # 5. Return (True, domains) if successful
        # Hint: Use collections.deque for the queue
        # Hint: An arc exists between cells that share constraints (row/col/box)
        
        pass
    
    def get_related_cells(self, row, col):
        """
        Get all cells that share a constraint with (row, col).
        
        Args:
            row: Row index
            col: Column index
            
        Returns:
            Set of (row, col) tuples for related cells
        """
        # TODO: Implement this helper function
        # Return a set of (row, col) tuples for cells that share constraints with the given cell
        # This includes:
        # 1. All cells in the same row (except the given cell)
        # 2. All cells in the same column (except the given cell)  
        # 3. All cells in the same 3x3 box (except the given cell)
        # Hint: Use self.size for grid size and self.box_size for box size
        # Hint: For 3x3 box boundaries, use (row // self.box_size) * self.box_size
        
        pass
    
    def validate_puzzle_format(self, puzzle):
        """
        Validate that puzzle is in correct format.
        
        Args:
            puzzle: Input to validate
            
        Returns:
            True if valid format, False otherwise
        """
        try:
            # Check if puzzle is a list
            if not isinstance(puzzle, list):
                return False
            
            # Check if puzzle has 9 rows
            if len(puzzle) != 9:
                return False
            
            # Check each row
            for row in puzzle:
                if not isinstance(row, list):
                    return False
                if len(row) != 9:
                    return False
                for cell in row:
                    if not isinstance(cell, int):
                        return False
                    if cell < 0 or cell > 9:
                        return False
            
            return True
        except:
            return False
    
    def print_puzzle(self, puzzle):
        """Helper method to print the puzzle in a readable format."""
        for i in range(self.size):
            if i % 3 == 0 and i != 0:
                print("------+-------+------")
            for j in range(self.size):
                if j % 3 == 0 and j != 0:
                    print("|", end=" ")
                print(puzzle[i][j] if puzzle[i][j] != 0 else ".", end=" ")
            print()


# Example usage and testing
if __name__ == "__main__":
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
    
    solver = SudokuSolver()
    
    print("Original puzzle:")
    solver.print_puzzle(easy_puzzle)
    print()
    
    # Test your implementation here
    # result = solver.solve(easy_puzzle)
    # if result['is_valid']:
    #     print("Solution found!")
    #     solver.print_puzzle(result['solution'])