# Given an undirected graph with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[i] contains all vertices adjacent to vertex i. Also given two vertices u and v, check whether a path exists between them.

# Return true if a path exists, otherwise return false.

# Depth First Search(DFS) - O(V + E) Time and O(V) Space

def dfs(node, target, adj, visited):
    if visited[node]:
        return False
    
    if node == target:
        return True
    
    visited[node] = True
    
    for neighbor in adj[node]:
        if not visited[neighbor] and dfs(neighbor, target, adj, visited):
            return True
        
    return False


def checkPath(adj: list[list[int]], u: int, v: int) -> bool:
    n = len(adj)
    visited = [False] * n
    
    return dfs(u, v, adj, visited)


adj = [[2, 3], [2], [0, 1], [0], [5], [4]]
u = 1
v = 5
print(checkPath(adj, u, v))
