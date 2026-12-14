# Given a directed graph with n rooms and unidirectional gates as 2D array gates[][], where each gate connects one room to another, find the number of rooms that are reachable from every other room.

# A room is considered reachable if there is a direct gate to it or a path through one or more other rooms. Return the number of such rooms.

# Kosaraju's Algorithm - O(n + m) Time and O(n + m) Space
def dfs1(node, graph, visited, order):
    visited[node] = True

    for next_node in graph[node]:
        if not visited[next_node]:
            dfs1(next_node, graph, visited, order)

    order.append(node)


# Find an SCC in the transposed graph.
def dfs2(node, graphT, component, component_id):
    component[node] = component_id

    for next_node in graphT[node]:
        if component[next_node] == -1:
            dfs2(next_node, graphT, component, component_id)
            
            
def reachableRooms(n, gates):
    graph = [[] for _ in range(n + 1)]
    graphT = [[] for _ in range(n + 1)]

    # Build the original and transposed graphs.
    for u, v in gates:
        graph[u].append(v)
        graphT[v].append(u)

    # Step 1: Find the finishing order using DFS.
    visited = [False] * (n + 1)
    order = []

    for i in range(1, n + 1):
        if not visited[i]:
            dfs1(i, graph, visited, order)

    # Step 2: Find all SCCs using the transposed graph.
    component = [-1] * (n + 1)
    component_count = 0

    order.reverse()

    for node in order:
        if component[node] == -1:
            dfs2(node, graphT, component, component_count)
            component_count += 1

    out_degree = [0] * component_count
    component_size = [0] * component_count

    # Count the number of rooms in each SCC.
    for i in range(1, n + 1):
        component_size[component[i]] += 1

    # Step 3: Find outgoing edges between different SCCs.
    for u, v in gates:
        if component[u] != component[v]:
            out_degree[component[u]] += 1

    # Step 4: Find the unique sink SCC.
    sink = -1

    for i in range(component_count):
        if out_degree[i] == 0:
            # Multiple sink SCCs mean no valid answer.
            if sink != -1:
                return 0

            sink = i

    # Return the size of the unique sink SCC.
    return component_size[sink]

n = 5
gates = [[1, 2], [2, 3], [3, 4], [4, 3], [5, 4]]
print(reachableRooms(n, gates))
