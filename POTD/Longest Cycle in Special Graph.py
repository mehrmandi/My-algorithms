# Given a directed graph with V vertices numbered from 0 to V - 1, represented by a 2D adjacency list adj[][], where adj[i] contains the vertex reachable through the outgoing edge from vertex i. Each vertex has at most one outgoing edge.

# Find the length of the longest cycle in the graph. If no cycle exists, return -1.

# Note: A cycle is a path that starts and ends at the same vertex.

# Kahn's Algorithm - O(V + E) Time and O(V + E) Space

from collections import deque

def longestCycle(adj: list[list[int]]) -> int:
    V = len(adj)
    indegree = [0] * V
    visited = [False] * V
    
    for ad in adj:
        for v in ad:
            indegree[v] += 1
    
    q = deque()
            
    for i in range(V):
        if indegree[i] == 0:
            q.append(i)
           
    while q:
        curr = q.popleft()
        visited[curr] = True
        
        for neighbor in adj[curr]:
            indegree[neighbor] -= 1
            
            if indegree[neighbor] == 0:
                q.append(neighbor)
                

    res = -1
    
    for i in range(V):
        if not visited[i]:
            count = 0
            curr = i
            
            while not visited[curr]:
                count += 1
                visited[curr] = True
                if adj[curr]:
                    curr = adj[curr][0]
                    
                else:
                    break
                
            res = max(res, count)
        
    return res    

#----------------------------------------------------------------------------------------------------

# Depth First Search - O(V + E) Time and O(V + E) Space

# def dfs(node, adj, visited, depth):
#     visited[node] = 'G'
#     count = -1
    
#     for neighbor in adj[node]:
#         if visited[neighbor] == 'G':
#             count = max(count, depth[node] - depth[neighbor] + 1)
            
#         elif visited[neighbor] == 'W':
#             depth[neighbor] = depth[node] + 1
#             count = max(count, dfs(neighbor, adj, visited, depth))
            
#     visited[node] = "B"
#     return count

# def longestCycle(adj: list[list[int]]) -> int:
#     V = len(adj)
#     visited = ["W"] * V
#     depth = [0] * V
    
#     res = -1
    
#     for i in range(V):
#         if visited[i] == 'W':
#            res = max(res, dfs(i, adj, visited, depth))
           
#     return res
        

adj = [[5], [0], [4], [1], [6], [6], [3]]
print(longestCycle(adj))
