"""
CS5700 - Assignment 2: Sudoku Solver with Constraint Satisfaction
Student Name: Sai Madhuhas Kotini
Student ID: 700762696
"""

import time
import copy
from collections import deque

class SudokuSolver:
    """
    Sudoku solver implementing constraint satisfaction techniques including:
    - Backtracking search
    - MRV heuristic with degree tie-breaker
    - Forward checking
    - AC-3 algorithm for arc consistency
    """

    def __init__(self):
        """
        Initialize the Sudoku solver.
        Sets up grid parameters and counters.
        """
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
            use_ac3: Enable AC-3 preprocessing
        Returns:
            dict with 'solution', 'is_valid', 'backtracks', 'time_taken', 'techniques_used'
        """
        start_time = time.time()
        self.backtracks = 0
        techniques_used = ['backtracking']

        if not self.validate_puzzle_format(puzzle):
            return {
                'solution': None,
                'is_valid': False,
                'backtracks': 0,
                'time_taken': time.time() - start_time,
                'techniques_used': techniques_used,
                'error': 'Invalid puzzle format'
            }

        working_puzzle = copy.deepcopy(puzzle)
        domains = None

        if use_ac3:
            consistent, domains = self.ac3(working_puzzle)
            if not consistent:
                end_time = time.time()
                return {
                    'solution': None,
                    'is_valid': False,
                    'backtracks': self.backtracks,
                    'time_taken': end_time - start_time,
                    'techniques_used': techniques_used + ['AC-3']
                }
            techniques_used.append('AC-3')

        solution = self.backtrack_search(working_puzzle, domains, use_mrv, use_forward_checking)

        is_valid = solution is not None
        if is_valid:
            solution = copy.deepcopy(solution)

        if use_mrv:
            techniques_used.append('MRV')
        if use_forward_checking:
            techniques_used.append('forward checking')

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
        Recursive backtracking search with heuristics and constraint propagation.
        """
        if self.is_complete(puzzle):
            return puzzle

        var = self.select_unassigned_variable(puzzle, domains, use_mrv)
        if var is None:
            return puzzle

        row, col = var
        candidates = domains[var] if domains and var in domains else self.get_candidates(puzzle, row, col)

        for num in sorted(candidates):
            if self.is_valid_move(puzzle, row, col, num):
                puzzle[row][col] = num

                new_domains = None
                inconsistency = False
                if use_forward_checking:
                    new_domains = self.forward_check(puzzle, domains or self._build_domains(puzzle), row, col, num)
                    if new_domains is None:
                        inconsistency = True

                if not inconsistency:
                    result = self.backtrack_search(puzzle, new_domains if use_forward_checking else domains, use_mrv, use_forward_checking)
                    if result is not None:
                        return result

                puzzle[row][col] = 0
                self.backtracks += 1

        return None

    def is_complete(self, puzzle):
        """Check if puzzle is fully solved."""
        for row in range(self.size):
            for col in range(self.size):
                if puzzle[row][col] == 0:
                    return False
        return True

    def is_valid_move(self, puzzle, row, col, num):
        """Check Sudoku constraints for row, column, 3x3 box."""
        # Row
        for c in range(self.size):
            if c != col and puzzle[row][c] == num:
                return False

        # Column
        for r in range(self.size):
            if r != row and puzzle[r][col] == num:
                return False

        # 3x3 box
        box_row = (row // self.box_size) * self.box_size
        box_col = (col // self.box_size) * self.box_size
        for r in range(box_row, box_row + self.box_size):
            for c in range(box_col, box_col + self.box_size):
                if (r, c) != (row, col) and puzzle[r][c] == num:
                    return False

        return True

    def get_candidates(self, puzzle, row, col):
        """Get legal values for cell (row, col)."""
        if puzzle[row][col] != 0:
            return {puzzle[row][col]}

        candidates = set(range(1, 10))
        for num in list(candidates):
            if not self.is_valid_move(puzzle, row, col, num):
                candidates.remove(num)
        return candidates

    def select_unassigned_variable(self, puzzle, domains=None, use_mrv=True):
        """Select variable using MRV + degree heuristic."""
        unassigned = [(r, c) for r in range(self.size) for c in range(self.size) if puzzle[r][c] == 0]
        if not unassigned:
            return None

        if not use_mrv:
            return unassigned[0]

        if domains is None:
            domains = self._build_domains(puzzle)

        min_size = min(len(domains.get(var, set())) for var in unassigned)
        mrv_candidates = [var for var in unassigned if len(domains.get(var, set())) == min_size]

        if len(mrv_candidates) == 1:
            return mrv_candidates[0]

        max_degree = -1
        best_var = None
        for var in mrv_candidates:
            degree = sum(1 for nb in self.get_related_cells(var[0], var[1]) if puzzle[nb[0]][nb[1]] == 0)
            if degree > max_degree:
                max_degree = degree
                best_var = var

        return best_var

    def forward_check(self, puzzle, domains, row, col, num):
        """Forward checking: prune domains of related variables."""
        new_domains = copy.deepcopy(domains)
        related = self.get_related_cells(row, col)

        for r, c in related:
            if puzzle[r][c] == 0 and num in new_domains[(r, c)]:
                new_domains[(r, c)].remove(num)
                if not new_domains[(r, c)]:
                    return None

        return new_domains

    def ac3(self, puzzle, domains=None):
        """AC-3 arc consistency algorithm."""
        if domains is None:
            domains = self._build_domains(puzzle)

        queue = deque()
        for var1 in list(domains):
            for var2 in self.get_related_cells(*var1):
                if var2 in domains and var2 != var1:
                    queue.append((var1, var2))

        while queue:
            xi, xj = queue.popleft()
            if self._revise(domains, xi, xj):
                if not domains[xi]:
                    return False, None
                for xk in [nb for nb in self.get_related_cells(*xi) if nb in domains and nb != xj]:
                    queue.append((xk, xi))

        return True, domains

    def get_related_cells(self, row, col):
        """Get cells sharing constraints with (row, col)."""
        related = set()

        # Row
        for c in range(self.size):
            if c != col:
                related.add((row, c))

        # Column
        for r in range(self.size):
            if r != row:
                related.add((r, col))

        # Box
        box_row = (row // self.box_size) * self.box_size
        box_col = (col // self.box_size) * self.box_size
        for r in range(box_row, box_row + self.box_size):
            for c in range(box_col, box_col + self.box_size):
                if (r, c) != (row, col):
                    related.add((r, c))

        return related

    def _build_domains(self, puzzle):
        """Build domains for unassigned variables."""
        return {(r, c): self.get_candidates(puzzle, r, c)
                for r in range(self.size) for c in range(self.size) if puzzle[r][c] == 0}

    def _revise(self, domains, xi, xj):
        """Revise domain of xi based on xj for AC-3."""
        revised = False
        to_remove = []
        for x in list(domains[xi]):
            has_support = any(x != y for y in domains[xj])
            if not has_support:
                to_remove.append(x)

        for x in to_remove:
            domains[xi].remove(x)
            revised = True

        return revised

    def validate_puzzle_format(self, puzzle):
        """Validate 9x9 grid with integers 0-9."""
        try:
            if not isinstance(puzzle, list) or len(puzzle) != 9:
                return False
            for row in puzzle:
                if not isinstance(row, list) or len(row) != 9:
                    return False
                for cell in row:
                    if not isinstance(cell, int) or cell < 0 or cell > 9:
                        return False
            return True
        except:
            return False
