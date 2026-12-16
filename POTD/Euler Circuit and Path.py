# An Eulerian Path is a path in a graph that visits every edge exactly once. An Eulerian Circuit is an Eulerian Path that starts and ends at the same vertex.

# Given an undirected graph represented by an adjacency list adj[][], where adj[i] contains all vertices connected to vertex i by an edge, determine whether the graph contains an Eulerian Path or an Eulerian Circuit.

# Return 2 if the graph contains an Eulerian Circuit.
# Return 1 if the graph contains an Eulerian Path but not an Eulerian Circuit.
# Return 0 if the graph contains neither.

# DFS and Degree Counting - O(V + E) Time and O(V) Space
def dfsUtil(u, vis, adj):
    vis[u] = True

    for v in adj[u]:
        if not vis[v]:
            dfsUtil(v, vis, adj)


# Checks whether all vertices with non-zero degree
# belong to the same connected component.
def isConnected(adj):
    V = len(adj)
    vis = [False] * V

    # Find the first vertex having a non-zero degree.
    i = 0
    while i < V:
        if len(adj[i]) > 0:
            break
        i += 1

    # Graph has no edges.
    if i == V:
        return True

    # Traverse all reachable vertices.
    dfsUtil(i, vis, adj)

    # Check whether all non-zero degree vertices are visited.
    for i in range(V):
        if not vis[i] and len(adj[i]) > 0:
            return False

    return True


def isEulerCircuit(adj):
    V = len(adj)

    # Graph must be connected.
    if not isConnected(adj):
        return 0

    odd = 0

    # Count the vertices having odd degree.
    for i in range(V):
        if len(adj[i]) & 1:
            odd += 1

    # More than two odd-degree vertices.
    if odd > 2:
        return 0

    # Return 2 for Euler Circuit and 1 for Euler Path.
    return 1 if odd else 2


            

adj = [[1, 2], [0, 2], [0, 1], [3]]
print(isEulerCircuit(adj))

