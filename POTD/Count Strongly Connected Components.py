# Given a directed graph with V vertices labeled from 0 to V - 1, represented by an adjacency list adj[][], find the number of strongly connected components(SCCs) in the graph.

# A strongly connected component is a maximal set of vertices in which every vertex is reachable from every other vertex in the same set.

# Tarjan's Algorithm - O(V + E) Time and O(V + E) Space


def findSCC(u, adj, disc, low, inSt, st, timer, count_SCC):
    timer[0] += 1
    disc[u] = low[u] = timer[0]
    
    st.append(u)
    inSt[u] = True
    
    for v in adj[u]:
        if disc[v] == -1:
            findSCC(v, adj, disc, low, inSt, st, timer, count_SCC)
            low[u] = min(low[u], low[v])
            
        elif inSt[v]:
            low[u] = min(low[u], disc[v])
            
    if low[u] == disc[u]:
        while True:
            x = st.pop()
            inSt[x] = False
            
            if x == u:
                break
            
        count_SCC[0] += 1


def countSCC(adj):
    n = len(adj)
    disc = [-1] * n
    low = [-1] * n
    inSt = [False] * n
    
    st = []
    timer = [0]
    count_SCCs = [0]
    
    for i in range(n):
        if disc[i] == -1:
            findSCC(i, adj, disc, low, inSt, st, timer, count_SCCs)
            
    return count_SCCs[0]


adj = [[1], [2], [0]]
print(countSCC(adj))

    
