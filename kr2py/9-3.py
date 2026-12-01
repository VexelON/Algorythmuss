graph = {
    'A': ['B', 'C', 'F'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D', 'F'],
    'D': ['B', 'C', 'E', 'F'],
    'E': ['D', 'F'],
    'F': ['A', 'C', 'D', 'E'],
}

def hamiltonian_cycle(graph):
    vertices = list(graph.keys())
    n = len(vertices)
    def backtrack(path):
        if len(path) == n:
            if path[0] in graph[path[-1]]:
                return path + [path[0]]
            return None
        current = path[-1]
        for nb in graph[current]:
            if nb not in path:
                result = backtrack(path + [nb])
                if result:
                    return result
        return None
    for start in vertices:
        result = backtrack([start])
        if result:
            return result
    return None

print("Степени:", {v: len(nb) for v, nb in graph.items()})
deg = {v: len(nb) for v, nb in graph.items()}
print("Условие Дирака (степень >= 3):", all(d >= 3 for d in deg.values()))

cycle = hamiltonian_cycle(graph)
print("Гамильтонов цикл:", " -> ".join(cycle) if cycle else "не найден")