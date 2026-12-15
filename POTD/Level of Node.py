# Given an undirected acyclic graph with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], and an integer x, find the level of vertex x.

# The level of a vertex is the minimum number of edges required to reach it from vertex 0.

# Return - 1 if vertex x is not reachable from vertex 0.

# Breadth-First Search - O(V + E) Time and O(V) Space

from collections import deque

def nodeLevel(adj: list[list[int]], x: int) -> int:
    V = len(adj)

    level = [-1] * V
    q = deque()

    # Start BFS from vertex 0.
    q.append(0)
    level[0] = 0

    while q:
        curr = q.popleft()

        # Traverse all adjacent vertices.
        for neighbor in adj[curr]:

            # Visit unvisited vertices and update their levels.
            if level[neighbor] == -1:
                level[neighbor] = level[curr] + 1
                q.append(neighbor)

    # Return the level of vertex x (-1 if unreachable).
    return level[x]

            
    
adj = [[1, 2], [0, 3], [0, 5], [1], [6], [2], [4]]
x = 3
print(nodeLevel(adj, x))
