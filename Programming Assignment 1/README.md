# Assignment 1: Search Algorithm Visualizer

## Overview
In this assignment, you will implement four fundamental search algorithms and apply them to solve pathfinding problems in grid-based mazes. This assignment reinforces concepts from Weeks 1-3 of the course.

## Learning Objectives
- Implement uninformed search algorithms (BFS, DFS, UCS)
- Implement informed search (A* with different heuristics)
- Understand trade-offs between different search strategies
- Analyze time and space complexity in practice
- Visualize algorithm behavior and compare performance

## Assignment Details

### Part 1: Implement Search Algorithms (70 points)

You must implement the following algorithms in the `SearchAlgorithms` class:

1. **Breadth-First Search (BFS)** - 15 points
   - Explores nodes level by level
   - Guarantees shortest path in unweighted graphs
   - Use a queue (FIFO) data structure

2. **Depth-First Search (DFS)** - 15 points
   - Explores as deep as possible before backtracking
   - Memory efficient but may not find optimal path
   - Use a stack (LIFO) data structure

3. **Uniform Cost Search (UCS)** - 20 points
   - Expands nodes in order of their path cost
   - Guarantees optimal path in weighted graphs
   - Use a priority queue ordered by path cost

4. **A* Search** - 20 points
   - Uses heuristic to guide search toward goal
   - f(n) = g(n) + h(n), where g(n) is path cost and h(n) is heuristic
   - Implement both Manhattan and Euclidean heuristics

### Part 2: A* with Euclidean Heuristic (10 points)

Implement A* search using the Euclidean distance heuristic:
- **Euclidean Distance**: h(n) = √[(goal_x - current_x)² + (goal_y - current_y)²]
- Compare performance with Manhattan heuristic
- Ensure admissibility and consistency properties

### Part 3: Performance Analysis (10 points)

Your implementation should track and return:
- Number of nodes explored
- Maximum frontier size
- Path length and cost
- Execution time

### Part 4: Code Quality (10 points)

- Clean, readable code with appropriate comments
- Proper use of data structures
- Efficient implementation
- Following Python conventions

## Input/Output Format

### Input
Your algorithms will receive:
- `maze`: 2D list where 0=empty, 1=wall, 2=start, 3=goal
- `start`: tuple (row, col) of start position
- `goal`: tuple (row, col) of goal position

### Output
Each algorithm should return a dictionary:
```python
{
    'path': [(r1,c1), (r2,c2), ...],  # List of coordinates from start to goal
    'cost': float,                     # Total path cost
    'nodes_explored': int,             # Number of nodes explored
    'max_frontier_size': int,          # Maximum size of frontier during search
    'found': bool                      # Whether a path was found
}
```

## Example Usage

```python
# Create a simple maze
maze = [
    [2, 0, 0, 0, 0],
    [0, 1, 1, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 3]
]

# Initialize search algorithms
searcher = SearchAlgorithms()

# Run BFS
result = searcher.bfs(maze, (0, 0), (4, 4))
print(f"BFS found path of length {len(result['path'])} exploring {result['nodes_explored']} nodes")

# Run A* with Manhattan heuristic
result = searcher.astar(maze, (0, 0), (4, 4), heuristic='manhattan')
print(f"A* found path of cost {result['cost']} exploring {result['nodes_explored']} nodes")
```

## Implementation Tips

1. **State Representation**: Use tuples (row, col) for positions
2. **Neighbor Generation**: Check all 4 directions (up, down, left, right)
3. **Visited Tracking**: Use a set for O(1) lookup
4. **Path Reconstruction**: Store parent pointers to rebuild path
5. **Priority Queue**: Use `heapq` for UCS and A*

## Testing Your Code

### Using the Visualizer
1. Open `visualizer.html` in a web browser
2. Select a maze and algorithm from the dropdown menus
3. Click "Start" to watch the algorithm search for a path
4. Adjust the speed slider to control visualization speed
5. Use this tool to understand how each algorithm explores the maze differently

### Comprehensive Testing with test_solution.py
**RECOMMENDED**: Use the provided testing script to get detailed feedback:
```bash
python test_solution.py 700762696_pa1.py
```

This script will:
- ✅ Check if all required methods are implemented
- ✅ Test correctness on multiple test cases
- ✅ Validate path correctness and optimality
- ✅ Analyze performance across algorithms
- ✅ Provide specific feedback and recommendations

Example output:
```
Testing BFS:
  Test 1: ✅ Valid path found (optimal path ✅)
         Path length: 9, Nodes explored: 45
  
Overall Success Rate: 18/20 (90%)
👍 GOOD! Minor issues to address, but mostly ready.
```

### Manual Testing with Test Cases
You can also test individual cases manually:
```python
from test_cases.test_mazes import ALL_TEST_CASES

# Test your implementation
searcher = SearchAlgorithms()
for test_case in ALL_TEST_CASES:
    result = searcher.bfs(test_case['maze'], test_case['start'], test_case['goal'])
    print(f"{test_case['description']}: Path found = {result['found']}")
```

### Important Notes
- The visualizer is for learning purposes only and does not affect your grade
- Your submitted code will be tested with additional hidden test cases
- Ensure your implementation handles all edge cases properly

## Grading Rubric

| Component | Points | Description |
|-----------|---------|-------------|
| BFS Implementation | 15 | Correct breadth-first traversal |
| DFS Implementation | 15 | Correct depth-first traversal |
| UCS Implementation | 20 | Correct uniform cost search with priority queue |
| A* Implementation | 20 | Correct A* with both heuristics |
| Performance Metrics | 10 | Accurate tracking of statistics |
| Path Correctness | 10 | Valid paths from start to goal |
| Code Quality | 10 | Clean, efficient, well-commented code |
| **Total** | **100** | |

## Common Mistakes to Avoid

1. Not checking if a node was already visited
2. Incorrect priority queue usage (remember to use negative priorities for max-heap)
3. Off-by-one errors in grid boundaries
4. Not handling the case when no path exists
5. Forgetting to track performance metrics

## Submission

### File Naming Convention
**IMPORTANT**: Your submission file must be named using your 9-digit student ID followed by `_pa1.py`

Format: `[9-digit-student-id]_pa1.py`

Example: `700762696_pa1.py`

### Submission Requirements
1. Submit a single Python file with the correct naming format
2. Your file must contain the `SearchAlgorithms` class with all four algorithms implemented
3. Include your name and 9-digit student ID as comments at the top of the file:
   ```python
   """
   CS5700 - Assignment 1: Search Algorithms
   Student Name: [Your Name]
Student ID: 700762696
   """
   ```
4. Your code must be compatible with Python 3.8+
5. Do not include any test code in `if __name__ == "__main__":` blocks

### Brightspace Submission Instructions

1. **File Name**: Your Python file must be named `700762696_pa1.py` (replace with your actual 9-digit student ID)
2. **File Format**: Submit only the Python file (.py) - no zip files or additional materials
3. **Student ID**: Include your 9-digit student ID as a comment at the top of your file
4. **Submit to**: CS5700 Assignment 1 submission area in Brightspace
5. **Deadline**: Check the course schedule in Brightspace for the exact due date
6. **Late Policy**: Follow the late submission policy outlined in the course syllabus

### Before Submission Checklist:
□ Run `python test_solution.py 700762696_pa1.py` to verify correctness
□ Ensure your file follows the naming convention: `[9-digit-ID]_pa1.py`
□ Test all algorithms with various maze configurations  
□ Verify all required methods return the correct output format  
□ Include your name and student ID in the file header comments

## Self-Directed Learning Approach

This course follows a self-directed learning model. Use the provided materials, test your implementation thoroughly with the testing script, and refer to the algorithm resources for guidance. Focus on understanding the fundamental concepts and applying them correctly in your implementation.

## Academic Integrity

This is an individual assignment. You may discuss concepts with classmates, but all code must be your own. Do not share code or look at others' implementations.