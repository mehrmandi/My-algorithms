# Given an undirected graph represented by an adjacency list adj[][], check whether the graph is bipartite or not .

# A bipartite graph is a graph whose vertices can be colored using two colors such that no two adjacent vertices have the same color. Equivalently, the vertices can be divided into two disjoint sets such that:

# Every edge connects a vertex from one set to a vertex in the other set.
# No edge connects two vertices within the same set.

# BFS Traversal - O(V + E) Time and O(V) Space
from collections import deque


def isBipartite(adj: list[list[int]]) -> bool:
    v = len(adj)
    colored = [-1] * v
    
    q = deque()
    
    for i in range(v):
        if colored[i] == -1:
            colored[i] = 0
            q.append(i)
            
            while q:
                curr = q.popleft()
                
                for neighbor in adj[curr]:
                    if colored[neighbor] == -1:
                        colored[neighbor] = 1 - colored[curr]
                        q.append(neighbor)
                        
                    elif colored[neighbor] == colored[curr]:
                        return False
                    
    return True
        

adj = [[1], [0, 2], [1]]
print(isBipartite(adj))
