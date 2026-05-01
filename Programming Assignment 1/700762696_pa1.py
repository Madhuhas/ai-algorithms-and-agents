"""
CS5700 - Assignment 1: Search Algorithms
Student Name: Sai Madhuhas Kotini
Student ID: 700762696
"""

from collections import deque
import heapq
import math


class SearchAlgorithms:
    """Search algorithms for pathfinding in grid mazes."""

    def __init__(self):
        pass

    def get_neighbors(self, maze, position):
        """Get valid neighboring positions."""
        neighbors = []
        rows, cols = len(maze), len(maze[0])
        row, col = position
        # 4 directions: up, right, down, left
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            # check bounds and walls
            if 0 <= new_row < rows and 0 <= new_col < cols and maze[new_row][new_col] != 1:
                neighbors.append((new_row, new_col))
        return neighbors

    def reconstruct_path(self, parent_map, start, goal):
        """Reconstruct path from start to goal."""
        path = []
        current = goal
        # backtrack from goal to start
        while current != start:
            path.append(current)
            current = parent_map[current]
        path.append(start)
        path.reverse()
        return path

    def bfs(self, maze, start, goal):
        """Breadth-First Search."""
        result = {'path': [], 'cost': 0, 'nodes_explored': 0, 'max_frontier_size': 0, 'found': False}

        if not start or not goal:
            return result

        # use queue for BFS - explores level by level
        frontier = deque([start])
        visited = {start}
        parent_map = {start: None}
        nodes_explored = 0
        max_frontier_size = 0

        while frontier:
            max_frontier_size = max(max_frontier_size, len(frontier))
            current = frontier.popleft()
            nodes_explored += 1

            # check if goal reached
            if current == goal:
                result['found'] = True
                result['path'] = self.reconstruct_path(parent_map, start, goal)
                result['cost'] = len(result['path']) - 1
                result['nodes_explored'] = nodes_explored
                result['max_frontier_size'] = max_frontier_size
                return result

            # add unvisited neighbors to queue
            for neighbor in self.get_neighbors(maze, current):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent_map[neighbor] = current
                    frontier.append(neighbor)

        result['nodes_explored'] = nodes_explored
        result['max_frontier_size'] = max_frontier_size
        return result

    def dfs(self, maze, start, goal):
        """Depth-First Search."""
        result = {'path': [], 'cost': 0, 'nodes_explored': 0, 'max_frontier_size': 0, 'found': False}

        if not start or not goal:
            return result

        # use stack for DFS - goes deep before exploring
        stack = [start]
        visited = {start}
        parent_map = {start: None}
        nodes_explored = 0
        max_frontier_size = 0

        while stack:
            max_frontier_size = max(max_frontier_size, len(stack))
            current = stack.pop()
            nodes_explored += 1

            if current == goal:
                result['found'] = True
                result['path'] = self.reconstruct_path(parent_map, start, goal)
                result['cost'] = len(result['path']) - 1
                result['nodes_explored'] = nodes_explored
                result['max_frontier_size'] = max_frontier_size
                return result

            # reverse to maintain consistent exploration order
            for neighbor in reversed(self.get_neighbors(maze, current)):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent_map[neighbor] = current
                    stack.append(neighbor)

        result['nodes_explored'] = nodes_explored
        result['max_frontier_size'] = max_frontier_size
        return result

    def ucs(self, maze, start, goal):
        """Uniform Cost Search."""
        result = {'path': [], 'cost': 0, 'nodes_explored': 0, 'max_frontier_size': 0, 'found': False}

        if not start or not goal:
            return result

        # use priority queue ordered by cost
        heap = [(0, start)]
        cost_to_reach = {start: 0}
        parent_map = {start: None}
        nodes_explored = 0
        max_frontier_size = 0

        while heap:
            max_frontier_size = max(max_frontier_size, len(heap))
            current_cost, current = heapq.heappop(heap)

            # skip if we already found a better path
            if current_cost > cost_to_reach.get(current, float('inf')):
                continue

            nodes_explored += 1

            if current == goal:
                result['found'] = True
                result['path'] = self.reconstruct_path(parent_map, start, goal)
                result['cost'] = current_cost
                result['nodes_explored'] = nodes_explored
                result['max_frontier_size'] = max_frontier_size
                return result

            # explore neighbors with updated costs
            for neighbor in self.get_neighbors(maze, current):
                new_cost = current_cost + 1
                if neighbor not in cost_to_reach or new_cost < cost_to_reach[neighbor]:
                    cost_to_reach[neighbor] = new_cost
                    parent_map[neighbor] = current
                    heapq.heappush(heap, (new_cost, neighbor))

        result['nodes_explored'] = nodes_explored
        result['max_frontier_size'] = max_frontier_size
        return result

    def manhattan_distance(self, pos1, pos2):
        """Calculate Manhattan distance."""
        return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

    def euclidean_distance(self, pos1, pos2):
        """Calculate Euclidean distance."""
        return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)

    def astar(self, maze, start, goal, heuristic='manhattan'):
        """A* Search with heuristic."""
        result = {'path': [], 'cost': 0, 'nodes_explored': 0, 'max_frontier_size': 0, 'found': False}

        if not start or not goal:
            return result

        h_func = self.euclidean_distance if heuristic == 'euclidean' else self.manhattan_distance
        h_start = h_func(start, goal)

        heap = [(h_start, 0, start)]
        g_score = {start: 0}
        parent_map = {start: None}
        nodes_explored = 0
        max_frontier_size = 0

        while heap:
            max_frontier_size = max(max_frontier_size, len(heap))
            f_current, g_current, current = heapq.heappop(heap)

            if current in g_score and g_current > g_score[current]:
                continue

            nodes_explored += 1

            if current == goal:
                result['found'] = True
                result['path'] = self.reconstruct_path(parent_map, start, goal)
                result['cost'] = g_current
                result['nodes_explored'] = nodes_explored
                result['max_frontier_size'] = max_frontier_size
                return result

            for neighbor in self.get_neighbors(maze, current):
                tentative_g = g_current + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    g_score[neighbor] = tentative_g
                    parent_map[neighbor] = current
                    h_neighbor = h_func(neighbor, goal)
                    f_neighbor = tentative_g + h_neighbor
                    heapq.heappush(heap, (f_neighbor, tentative_g, neighbor))

        result['nodes_explored'] = nodes_explored
        result['max_frontier_size'] = max_frontier_size
        return result
