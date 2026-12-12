# Given an undirected graph with tree characteristics, consisting of V vertices numbered from 0 to V-1, represented by an adjacency list adj[][], where adj[u] contains all vertices connected to vertex u.

# Any vertex can be chosen as the root of the tree. Find all the vertices that, when chosen as the root, result in the minimum possible height of the tree.

# Note: The height of a rooted tree is defined as the maximum number of edges on the path from the root to any leaf node. Return the resulting vertices in any order.

# Topological Sorting - O(V) Time and O(V) Space

from collections import deque


def minHeightRoot(adj: list[list[int]]) -> list[int]:
    V = len(adj)
    res = []

    if V < 2:
        for i in range(V):
            res.append(i)   
        return res

    degree = [0] * V

    for v in adj:
        for neighbor in v:
            degree[neighbor] += 1

    q = deque()

    for i in range(V):
        if degree[i] == 1:
            q.append(i)

    center_node = V

    while center_node > 2:
        leaf_num = len(q)
        center_node -= leaf_num

        for _ in range(leaf_num):
            leaf = q.popleft()

            for v in adj[leaf]:
                degree[v] -= 1
                if degree[v] == 1:
                    q.append(v)

            degree[leaf] = 0

    while q:
        res.append(q.popleft())

    return res


adj = [[2], [2], [0, 1, 3], [2, 4], [3]]
print(minHeightRoot(adj))
