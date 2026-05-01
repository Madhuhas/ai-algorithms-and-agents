"""
CS5700 - Assignment 1: Search Algorithm Visualizer
Starter Code

Student Name: [YOUR NAME HERE]
Student ID: [YOUR ID HERE]

This file contains the template for implementing search algorithms.
Complete all TODO sections to finish the assignment.
"""

import time
from collections import deque
import heapq
import math


class SearchAlgorithms:
    """Implementation of search algorithms for pathfinding in grid mazes."""
    
    def __init__(self):
        """Initialize the search algorithms class."""
        pass
    
    def get_neighbors(self, maze, position):
        """
        Get valid neighboring positions from current position.
        
        Args:
            maze: 2D list representing the grid
            position: tuple (row, col) of current position
            
        Returns:
            list of tuples representing valid neighbor positions
        """
        neighbors = []
        rows, cols = len(maze), len(maze[0])
        row, col = position
        
        # Check all 4 directions: up, right, down, left
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            
            # Check if neighbor is within bounds and not a wall
            if (0 <= new_row < rows and 
                0 <= new_col < cols and 
                maze[new_row][new_col] != 1):
                neighbors.append((new_row, new_col))
        
        return neighbors
    
    def reconstruct_path(self, parent_map, start, goal):
        """
        Reconstruct path from start to goal using parent pointers.
        
        Args:
            parent_map: dictionary mapping positions to their parents
            start: starting position
            goal: goal position
            
        Returns:
            list of positions from start to goal
        """
        path = []
        current = goal
        
        while current != start:
            path.append(current)
            current = parent_map[current]
        
        path.append(start)
        path.reverse()
        
        return path
    
    def bfs(self, maze, start, goal):
        """
        Breadth-First Search implementation.
        
        Args:
            maze: 2D list where 0=empty, 1=wall, 2=start, 3=goal
            start: tuple (row, col) of start position
            goal: tuple (row, col) of goal position
            
        Returns:
            Dictionary with path, cost, nodes_explored, max_frontier_size, found
        """
        # TODO: Implement BFS algorithm
        # Remember to:
        # 1. Use a queue (deque) for the frontier
        # 2. Track visited nodes
        # 3. Count nodes explored and max frontier size
        # 4. Reconstruct the path when goal is found
        
        # Initialize return values
        result = {
            'path': [],
            'cost': 0,
            'nodes_explored': 0,
            'max_frontier_size': 0,
            'found': False
        }
        
        # Your implementation here
        
        return result
    
    def dfs(self, maze, start, goal):
        """
        Depth-First Search implementation.
        
        Args:
            maze: 2D list where 0=empty, 1=wall, 2=start, 3=goal
            start: tuple (row, col) of start position
            goal: tuple (row, col) of goal position
            
        Returns:
            Dictionary with path, cost, nodes_explored, max_frontier_size, found
        """
        # TODO: Implement DFS algorithm
        # Remember to:
        # 1. Use a stack (list) for the frontier
        # 2. Track visited nodes
        # 3. Count nodes explored and max frontier size
        # 4. Reconstruct the path when goal is found
        
        # Initialize return values
        result = {
            'path': [],
            'cost': 0,
            'nodes_explored': 0,
            'max_frontier_size': 0,
            'found': False
        }
        
        # Your implementation here
        
        return result
    
    def ucs(self, maze, start, goal):
        """
        Uniform Cost Search implementation.
        
        Args:
            maze: 2D list where 0=empty, 1=wall, 2=start, 3=goal
            start: tuple (row, col) of start position
            goal: tuple (row, col) of goal position
            
        Returns:
            Dictionary with path, cost, nodes_explored, max_frontier_size, found
        """
        # TODO: Implement UCS algorithm
        # Remember to:
        # 1. Use a priority queue ordered by path cost
        # 2. Track the cost to reach each node
        # 3. Update costs if a cheaper path is found
        # 4. Use heapq for the priority queue
        
        # Initialize return values
        result = {
            'path': [],
            'cost': 0,
            'nodes_explored': 0,
            'max_frontier_size': 0,
            'found': False
        }
        
        # Your implementation here
        
        return result
    
    def manhattan_distance(self, pos1, pos2):
        """
        Calculate Manhattan distance between two positions.
        
        Args:
            pos1: tuple (row, col)
            pos2: tuple (row, col)
            
        Returns:
            Manhattan distance as integer
        """
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
    
    def euclidean_distance(self, pos1, pos2):
        """
        Calculate Euclidean distance between two positions.
        
        Args:
            pos1: tuple (row, col)
            pos2: tuple (row, col)
            
        Returns:
            Euclidean distance as float
        """
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)
    
    def astar(self, maze, start, goal, heuristic='manhattan'):
        """
        A* Search implementation.
        
        Args:
            maze: 2D list where 0=empty, 1=wall, 2=start, 3=goal
            start: tuple (row, col) of start position
            goal: tuple (row, col) of goal position
            heuristic: 'manhattan' or 'euclidean'
            
        Returns:
            Dictionary with path, cost, nodes_explored, max_frontier_size, found
        """
        # TODO: Implement A* algorithm
        # Remember to:
        # 1. Use a priority queue ordered by f(n) = g(n) + h(n)
        # 2. Choose heuristic based on the parameter
        # 3. Track the actual cost g(n) to reach each node
        # 4. Update paths if a better one is found
        
        # Initialize return values
        result = {
            'path': [],
            'cost': 0,
            'nodes_explored': 0,
            'max_frontier_size': 0,
            'found': False
        }
        
        # Your implementation here
        
        return result


# Example usage (you can test your implementation with this)
if __name__ == "__main__":
    # Create a simple test maze
    test_maze = [
        [2, 0, 0, 0, 0],
        [0, 1, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 3]
    ]
    
    searcher = SearchAlgorithms()
    
    # Test your implementations here
    print("Testing search algorithms on a 5x5 maze...")
    
    # Once implemented, uncomment these lines to test:
    # result = searcher.bfs(test_maze, (0, 0), (4, 4))
    # print(f"BFS: Path length = {len(result['path'])}, Nodes explored = {result['nodes_explored']}")