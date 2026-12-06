from collections import deque

# Given a Directed Acyclic Graph(DAG) with V vertices numbered from 0 to V - 1, represented as an adjacency list adj[][], where adj[u] contains all vertices directly reachable from vertex u.

# Return a 2D array containing all ancestors of each vertex, sorted in ascending order.

# A vertex u is considered an ancestor of vertex v if there exists a directed path from u to v in the graph.


# Topological Sorting - O(V * (E + V log V)) Time and O(V ^ 2) Space
def findAncestors(adj: list[list[int]]) -> list[list[int]]:
    V = len(adj)
    
    indegree = [0] * V
    
    ancestors = [set([]) for _ in range(V)]
    
    for i in range(V):
        for v in adj[i]:
            indegree[v] += 1
    
    top = deque([])
    
    for i in range(V):
        if indegree[i] == 0:
            top.append(i)
            
    while top:
        print(top)
        u = top.popleft()
        
        
        for v in adj[u]:
            indegree[v] -= 1
            
            for anc in ancestors[u]:
                ancestors[v].add(anc)
                
            ancestors[v].add(u)
            
            if indegree[v] == 0:
                top.append(v)
                
    for i in range(V):
        ancestors[i] = sorted(ancestors[i])
                
    return ancestors
        
        
adj = [[1, 2], [2], [3], []]
print(findAncestors(adj))
