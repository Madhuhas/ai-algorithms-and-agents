# Assignment 2: Sudoku Solver with Constraint Satisfaction

## Overview
In this assignment, you will implement a Sudoku solver using constraint satisfaction techniques. This assignment reinforces concepts from Week 4 of the course, including backtracking search, constraint propagation, and heuristics for variable ordering.

## Learning Objectives
- Implement backtracking search with constraint satisfaction
- Apply variable ordering heuristics (MRV, degree heuristic)
- Implement constraint propagation techniques (forward checking, AC-3)
- Understand the power of combining search with inference
- Analyze the effectiveness of different CSP techniques

## Assignment Details

### Part 1: Basic Sudoku Solver (40 points)

Implement a basic Sudoku solver with:

1. **Backtracking Search** - 20 points
   - Systematic search through possible value assignments
   - Proper constraint checking
   - Ability to solve easy puzzles

2. **Constraint Checking** - 20 points
   - Validate row, column, and 3x3 box constraints
   - Efficient checking of partial assignments
   - Proper handling of invalid states

### Part 2: Advanced Techniques (50 points)

Enhance your solver with:

1. **Variable Ordering Heuristics** - 20 points
   - Minimum Remaining Values (MRV): Choose variable with fewest legal values
   - Degree heuristic: Tie-breaker based on constraints with unassigned variables

2. **Forward Checking** - 15 points
   - Maintain arc consistency for the current variable
   - Prune domains of unassigned variables
   - Detect failures early

3. **AC-3 Algorithm** - 15 points
   - Full arc consistency algorithm
   - Propagate constraints throughout the puzzle
   - Reduce search space significantly

### Part 3: Performance Analysis (10 points)

Track and report:
- Number of backtracking steps
- Time taken to solve
- Impact of each optimization technique
- Comparison across different difficulty levels

## Input/Output Format

### Input
Your solver will receive:
- A 9x9 grid where 0 represents an empty cell
- Numbers 1-9 represent filled cells

### Output
Your solver should return a dictionary:
```python
{
    'solution': [[9x9 grid]],      # Solved puzzle (None if no solution)
    'is_valid': bool,              # Whether a valid solution was found
    'backtracks': int,             # Number of backtracking steps
    'time_taken': float,           # Time in seconds
    'techniques_used': [str]       # List of techniques applied
}
```

## Implementation Requirements

### Required Methods

```python
class SudokuSolver:
    def __init__(self):
        """Initialize the Sudoku solver."""
        pass
    
    def solve(self, puzzle, use_mrv=True, use_forward_checking=True, use_ac3=True):
        """
        Main solving method with configurable optimizations.
        
        Args:
            puzzle: 9x9 list of lists (0 for empty cells)
            use_mrv: Enable MRV heuristic
            use_forward_checking: Enable forward checking
            use_ac3: Enable AC-3 algorithm
            
        Returns:
            Dictionary with solution and statistics
        """
        pass
    
    def is_valid_move(self, puzzle, row, col, num):
        """Check if placing num at (row, col) is valid."""
        pass
    
    def get_candidates(self, puzzle, row, col):
        """Get all valid numbers for a cell."""
        pass
    
    def select_unassigned_variable(self, puzzle, use_mrv=True):
        """Select next variable to assign using heuristics."""
        pass
    
    def forward_check(self, puzzle, row, col, num):
        """Apply forward checking after assignment."""
        pass
    
    def ac3(self, puzzle):
        """Apply AC-3 algorithm for arc consistency."""
        pass
```

## Example Usage

```python
# Example easy puzzle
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
result = solver.solve(easy_puzzle)

if result['is_valid']:
    print("Solution found!")
    print(f"Backtracks: {result['backtracks']}")
    print(f"Time: {result['time_taken']:.3f}s")
```

## Test Puzzles

Your implementation will be tested on three difficulty levels:

1. **Easy**: Requires basic backtracking (30-40 given numbers)
2. **Medium**: Benefits from heuristics (25-30 given numbers)
3. **Hard**: Requires advanced techniques (20-25 given numbers)

## Implementation Tips

1. **Data Structures**:
   - Use sets to track candidates for each cell
   - Consider using numpy arrays for efficient operations
   - Maintain domain maps for constraint propagation

2. **Optimization Order**:
   - Implement basic backtracking first
   - Add MRV heuristic
   - Implement forward checking
   - Finally add AC-3

3. **Debugging**:
   - Print the puzzle state during backtracking
   - Verify constraints after each assignment
   - Test on simple puzzles first

## Detailed Implementation Guide

### Understanding Constraint Satisfaction Problems (CSP)

Sudoku is a classic CSP where:
- **Variables**: Empty cells in the 9x9 grid
- **Domain**: Possible values {1,2,3,4,5,6,7,8,9} for each variable
- **Constraints**: Row, column, and 3x3 box uniqueness rules

### AC-3 Algorithm Implementation Guide

**AC-3 (Arc Consistency Algorithm #3)** ensures that for every constraint between two variables, there exists at least one valid assignment.

```python
def ac3(self, puzzle, domains=None):
    # Step 1: Initialize domains if not provided
    if domains is None:
        domains = {}
        for row in range(9):
            for col in range(9):
                if puzzle[row][col] == 0:
                    domains[(row, col)] = self.get_candidates(puzzle, row, col)
                else:
                    domains[(row, col)] = {puzzle[row][col]}
    
    # Step 2: Create queue of all arcs (constraint relationships)
    queue = deque()
    for (r1, c1) in domains:
        for (r2, c2) in self.get_related_cells(r1, c1):
            if puzzle[r2][c2] == 0:  # Only consider unassigned variables
                queue.append(((r1, c1), (r2, c2)))
    
    # Step 3: Process arcs until queue is empty
    while queue:
        (xi, xj) = queue.popleft()
        
        if self.revise(domains, xi, xj):
            if len(domains[xi]) == 0:
                return False, None  # Inconsistency detected
            
            # Add all arcs (xk, xi) back to queue
            for xk in self.get_related_cells(xi[0], xi[1]):
                if xk != xj and puzzle[xk[0]][xk[1]] == 0:
                    queue.append((xk, xi))
    
    return True, domains

def revise(self, domains, xi, xj):
    """Remove values from xi's domain that have no support in xj's domain."""
    revised = False
    for x in list(domains[xi]):
        # Check if there's a value in xj's domain that's compatible
        if not any(x != y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True
    return revised
```

### MRV and Degree Heuristic Guide

**Minimum Remaining Values (MRV)**: Choose the variable with the fewest legal values remaining.
- **Why it works**: Reduces branching factor and fails fast on bad paths
- **Implementation**: Count domain size for each unassigned variable

**Degree Heuristic**: Among variables with equal MRV, choose the one involved in the most constraints with unassigned variables.
- **Why it works**: Makes assignments that are likely to enable further constraint propagation
- **Implementation**: Count unassigned neighbors in same row, column, and box

```python
def select_unassigned_variable(self, puzzle, domains=None, use_mrv=True):
    unassigned = [(r, c) for r in range(9) for c in range(9) if puzzle[r][c] == 0]
    
    if not unassigned:
        return None
    
    if not use_mrv:
        return unassigned[0]
    
    # MRV: Find minimum domain size
    min_domain_size = float('inf')
    mrv_candidates = []
    
    for var in unassigned:
        domain_size = len(domains[var]) if domains else len(self.get_candidates(puzzle, var[0], var[1]))
        if domain_size < min_domain_size:
            min_domain_size = domain_size
            mrv_candidates = [var]
        elif domain_size == min_domain_size:
            mrv_candidates.append(var)
    
    if len(mrv_candidates) == 1:
        return mrv_candidates[0]
    
    # Degree heuristic for tie-breaking
    max_degree = -1
    best_var = None
    
    for var in mrv_candidates:
        degree = len([neighbor for neighbor in self.get_related_cells(var[0], var[1]) 
                     if puzzle[neighbor[0]][neighbor[1]] == 0])
        if degree > max_degree:
            max_degree = degree
            best_var = var
    
    return best_var
```

### Forward Checking Implementation Guide

**Forward Checking** maintains arc consistency for the current variable only. After assigning a value to a variable, remove inconsistent values from related variables' domains.

```python
def forward_check(self, puzzle, domains, row, col, num):
    # Create a deep copy to avoid modifying original domains
    new_domains = copy.deepcopy(domains)
    
    # Remove num from domains of all related cells
    for (r, c) in self.get_related_cells(row, col):
        if puzzle[r][c] == 0 and num in new_domains[(r, c)]:
            new_domains[(r, c)].remove(num)
            if len(new_domains[(r, c)]) == 0:
                return None  # Domain wipeout - inconsistency detected
    
    return new_domains
```

### Performance Optimization Tips

1. **Domain Representation**: Use sets for fast membership testing and removal
2. **Constraint Checking**: Cache constraint relationships to avoid recalculation
3. **Early Termination**: Return immediately when domain becomes empty
4. **Memory Management**: Use shallow copies when possible, deep copies only when necessary

## Common Mistakes to Avoid

1. **Modifying the original puzzle during recursion** - Always work on copies
2. **Not properly restoring state after backtracking** - Use proper domain restoration
3. **Incorrect constraint checking for 3x3 boxes** - Use `(row // 3) * 3` to find box start
4. **Infinite loops in AC-3 implementation** - Ensure proper termination conditions
5. **Not handling the case when no solution exists** - Return `None` for unsolvable puzzles
6. **Confusing Forward Checking with AC-3** - FC maintains local consistency, AC-3 is global
7. **Incorrect MRV implementation** - Count remaining values, not already assigned ones

## Grading Rubric

| Component | Points | Description |
|-----------|---------|-------------|
| **Algorithm Correctness (50 points)** | | |
| - Basic backtracking solves simple puzzles | 12.5 | Correct backtracking implementation |
| - Constraint propagation improves efficiency | 12.5 | Forward checking and arc consistency |
| - Heuristic search handles complex cases | 12.5 | MRV and degree heuristics |
| - Hybrid solver demonstrates optimal performance | 12.5 | Combined techniques for hard puzzles |
| **Constraint Handling (25 points)** | | |
| - Proper Sudoku rule validation | 6.25 | Row, column, and box constraint checking |
| - Efficient constraint checking | 6.25 | Optimized validation methods |
| - Forward checking implementation | 6.25 | Domain pruning after assignments |
| - Arc consistency maintenance | 6.25 | AC-3 algorithm implementation |
| **Code Quality (15 points)** | | |
| - Clean, readable implementation | 5 | Well-structured code with clear logic |
| - Appropriate comments (necessary ones only) | 5 | Meaningful documentation without over-commenting |
| - Proper error handling | 2.5 | Graceful handling of edge cases |
| - Professional coding style | 2.5 | Consistent formatting and naming |
| **Performance (10 points)** | | |
| - Solves easy puzzles quickly | 2.5 | Under 0.1 seconds, under 100 backtracks |
| - Handles medium puzzles efficiently | 2.5 | Under 1 second, under 1000 backtracks |
| - Attempts hard puzzles with reasonable time | 2.5 | Under 10 seconds, under 10000 backtracks |
| - Memory usage within acceptable limits | 2.5 | Efficient data structure usage |
| **Total** | **100** | |


### Comprehensive Testing with test_solution.py
**RECOMMENDED**: Use the provided testing script to get detailed feedback:
```bash
python test_solution.py your_solution.py
```

This script will:
- ✅ Check if all required methods are implemented
- ✅ Test basic solving on easy puzzles
- ✅ Evaluate optimization techniques (MRV, Forward Checking, AC-3)
- ✅ Test on different difficulty levels
- ✅ Provide estimated score and specific recommendations

Example output:
```
Testing Basic Solving (No Optimizations):
  Puzzle 1: ✅ Solved! Time: 0.234s, Backtracks: 145
  
Testing Optimization Techniques:
  MRV only            : ✅   89 backtracks, 0.156s (38% fewer backtracks)
  
Estimated Score: 85/100
👍 GOOD! Minor optimizations could improve your score.
```

### Manual Testing with Test Puzzles
You can also test individual cases manually:
```python
from test_puzzles.puzzles import EASY_PUZZLES, MEDIUM_PUZZLES, HARD_PUZZLES

solver = SudokuSolver()

# Test on easy puzzles
for i, puzzle_data in enumerate(EASY_PUZZLES):
    result = solver.solve(puzzle_data['puzzle'])
    print(f"Easy Puzzle {i+1}: Solved={result['is_valid']}, "
          f"Backtracks={result['backtracks']}, "
          f"Time={result['time_taken']:.3f}s")
```

### Visualizing Your Solution
To better understand how your solver works:
```python
def print_puzzle(puzzle):
    """Pretty print a Sudoku puzzle."""
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            print(puzzle[i][j] if puzzle[i][j] != 0 else ".", end=" ")
        print()
```

### Performance Benchmarks
Your solver should achieve these approximate benchmarks:
- Easy puzzles: < 0.1 seconds, < 100 backtracks
- Medium puzzles: < 1 second, < 1000 backtracks  
- Hard puzzles: < 10 seconds, < 10000 backtracks

## Common Implementation Pitfalls

1. **3x3 Box Calculation Error**: 
   ```python
   # Correct way to find 3x3 box start indices
   box_row = (row // 3) * 3
   box_col = (col // 3) * 3
   ```

2. **Deep Copy for Backtracking**:
   ```python
   # Wrong: modifies original
   puzzle_copy = puzzle
   
   # Correct: creates independent copy
   import copy
   puzzle_copy = copy.deepcopy(puzzle)
   ```

3. **AC-3 Queue Management**:
   - Use a queue of arcs (cell pairs with constraints)
   - Add all affected arcs when domain changes
   - Avoid infinite loops by tracking processed arcs

## Submission

### File Naming Convention
**IMPORTANT**: Your submission file must be named using your student ID followed by `_pa2.py`

Format: `{9-digit-student-id}_pa2.py`

Example: `700762696_pa2.py`

### Submission Requirements
1. Submit a single Python file with the correct naming format
2. Your file must contain the `SudokuSolver` class with all required methods
3. Include your name and student ID as comments at the top of the file:
   ```python
   """
   CS5700 - Assignment 2: Sudoku Solver
   Student Name: [Your Name]
Student ID: 700762696
   """
   ```
4. Your code must be compatible with Python 3.8+
5. Do not include any test code in `if __name__ == "__main__":` blocks
6. Do not use external Sudoku solving libraries (numpy is allowed for arrays)

### Brightspace Submission Instructions

1. **File Name**: Your Python file must be named `700762696_pa2.py` (replace with your actual 9-digit student ID)
2. **File Format**: Submit only the Python file (.py) - no zip files or additional materials
3. **Student ID**: Include your 9-digit student ID as a comment at the top of your file
4. **Submit to**: CS5700 Assignment 2 submission area in Brightspace
5. **Deadline**: October 5, 2025 (Sunday) at 11:59 PM CST
6. **Late Policy**: Follow the late submission policy outlined in the course syllabus

### Before Submission Checklist:
□ Run the provided test cases to verify your implementation  
□ Ensure your file follows the naming convention: `{9-digit-ID}_pa2.py`  
□ Test your solver on various difficulty levels  
□ Verify all required methods are implemented  
□ Include your name and student ID in the file header comments

## Self-Directed Learning Approach

This course follows a self-directed learning model. Use the provided materials, test your implementation thoroughly with the provided test cases, and refer to the constraint satisfaction resources for guidance. Focus on understanding backtracking algorithms and constraint propagation techniques.

## Academic Integrity

This is an individual assignment. You may discuss approaches with classmates, but all code must be your own. UCM Plagiarism rules will be applied. Do not use external Sudoku solving libraries.