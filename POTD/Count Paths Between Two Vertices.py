# Given a Directed Acyclic Graph(DAG) with V vertices numbered from 0 to V - 1, represented by an adjacency list adj[][], where adj[i] contains all vertices reachable from vertex i through a directed edge.

# You are also given two vertices u and v, count the total number of distinct paths from vertex u to vertex v. If no path exists between vertex u and vertex v, return 0.

# Note: Since the number of distinct paths can be very large, return modulo 109 + 7.

# Topological Sort and DP - O(V + E) Time and O(V) Space

from collections import deque
def countPaths(adj: list[list[int]], u: int, v: int) -> int:
    MOD = 1000000007
    n = len(adj)
    indegree = [0] * n
    
    q = deque()
    topo = []

    for i  in range(n):
        for node in adj[i]:
            indegree[node] += 1
            
            
    for i in range(n):
        if indegree[i] == 0:
            q.append(i)
            
            
    while q:
        node = q.popleft()
        topo.append(node)
        
        for neighbor in adj[node]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                q.append(neighbor)
                
    
    paths = [0] * n
    
    paths[v] = 1
    
    for i in range(len(topo) - 1, -1, -1):
        node = topo[i]
        
        if node == v:
            continue
        
        for neighbor in adj[node]:
            paths[node] = (paths[node] + paths[neighbor]) % MOD
            
    return paths[u]
            

adj = [[1, 2, 3, 4], [2, 3, 4], [3, 4], [4], []]
u = 0
v = 4
print(countPaths(adj, u, v))
