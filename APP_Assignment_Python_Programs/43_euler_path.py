# For an undirected graph, an Euler path exists when exactly 0 or 2 vertices have odd degree
# and all non-isolated vertices are connected.
graph = {0: [1, 2], 1: [0, 2], 2: [0, 1, 3], 3: [2]}
degrees = {vertex: len(neighbours) for vertex, neighbours in graph.items()}
odd_vertices = [v for v in graph if degrees[v] % 2 == 1]

start = next((v for v in graph if degrees[v] > 0), None)
visited = set()
def visit(vertex):
    visited.add(vertex)
    for neighbour in graph[vertex]:
        if neighbour not in visited:
            visit(neighbour)
if start is not None:
    visit(start)
connected = all(degrees[v] == 0 or v in visited for v in graph)
exists = connected and len(odd_vertices) in [0, 2]
print("Euler path exists:", exists)

# Build one path using Hierholzer's algorithm when possible.
if exists and start is not None:
    if len(odd_vertices) == 2:
        start = odd_vertices[0]
    work = {v: graph[v][:] for v in graph}
    stack = [start]
    path = []
    while stack:
        v = stack[-1]
        if work[v]:
            u = work[v].pop()
            work[u].remove(v)
            stack.append(u)
        else:
            path.append(stack.pop())
    print("Euler path:", path[::-1])
