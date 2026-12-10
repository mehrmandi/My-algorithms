# Given an undirected graph with V vertices numbered from 0 to V-1, represented by a 2D adjacency list adj[][], where adj[i] contains all vertices adjacent to vertex i.

# Find the length of the shortest cycle in the graph. If the graph does not contain any cycle, return -1.


# Note: A cycle is a path that starts and ends at the same vertex without repeating any edge or vertex(except the start/end vertex). The shortest cycle is the one with the minimum number of edges.
# BFS - O(V * (V + E)) Time and O(V) Space

from collections import deque

# BFS function to find shortest cycle starting from a given node
def bfs(s, adj):
    V = len(adj)
        
    dist = [float('inf')] * V
    parent = [-1] * V
        
    q = deque()
    q.append(s)
    dist[s] = 0
        
    res = float('inf')
    
    while q:
        curr = q.popleft()
        
        for child in adj[curr]:
            # If not visited yet
            if dist[child] == float('inf'):
                dist[child] = dist[curr] + 1
                parent[child] = curr
                q.append(child)
            
            # If already visited and not the parent, cycle found
            elif parent[child] != curr and parent[curr] != child:
                res = min(res, dist[curr] + dist[child] + 1)
                
    return res

def shortCycle(adj: list[list[int]]) -> int:
    V = len(adj)
    
    res = float('inf')
    
    # Run BFS from every vertex
    for i in range(V):
        res = min(res, bfs(i, adj))
    
    # If no cycle found
    if res == float('inf'):
        return -1

    return res


adj = [[5, 6], [2, 4, 5, 6], [1, 6, 3], [2, 4], [1, 3], [0, 1], [0, 1, 2]]
print(shortCycle(adj))
    
    
    
    
    
    