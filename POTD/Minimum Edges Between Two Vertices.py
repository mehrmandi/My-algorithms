# Given an undirected graph represented by an adjacency list adj[][] and two vertices u and v, find the minimum number of edges in a path from vertex u to vertex v.

# If no path exists between the two vertices, return -1.


# BFS - O(V+E) time and O(V) space


from collections import deque

def minEdges(adj: list[list[int]], u: int, v: int) -> int:
    n = len(adj)
    q = deque([[u, 0]])
    visited = [False] * n
    visited[u] = True
    
    while q:
        curr, res = q.popleft()
        print(curr, res)
        
        if curr == v:
            return res
        
        for neighbor in adj[curr]:
            if not visited[neighbor]:
                q.append([neighbor, res + 1])
                visited[neighbor] = True
                
    return -1
            
    
adj = [[2, 3], [2], [1, 0], [0], [5], [4]]
u = 1
v = 1
print(minEdges(adj, u, v))
