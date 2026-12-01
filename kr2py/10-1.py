graph = {
    'A': ['B', 'C', 'D', 'E'],
    'B': ['A', 'F', 'C'],
    'C': ['A', 'B', 'D', 'F', 'G'],
    'D': ['A', 'C', 'E', 'G'],
    'E': ['A', 'D', 'H'],
    'F': ['B', 'C', 'G', 'H'],
    'G': ['C', 'D', 'F', 'H'],
    'H': ['E', 'F', 'G'],
}

def greedy_coloring(graph, order=None):
    if order is None:
        order = list(graph.keys())
    colors = {}
    for v in order:
        used = {colors[nb] for nb in graph[v] if nb in colors}
        color = 0
        while color in used:
            color += 1
        colors[v] = color
    return colors

colors1 = greedy_coloring(graph, list('ABCDEFGH'))
print("Простой жадный:")
print(colors1)
print("Число цветов:", max(colors1.values()) + 1)

deg = {v: len(graph[v]) for v in graph}
order_wp = sorted(graph, key=lambda v: -deg[v])
print("\nСтепени:", deg)
print("Порядок Вельша-Пауэлла:", order_wp)

colors2 = greedy_coloring(graph, order_wp)
print("Раскраска Вельша-Пауэлла:")
print(colors2)
print("Число цветов:", max(colors2.values()) + 1)

from itertools import combinations
def max_clique_size(graph):
    verts = list(graph)
    n = len(verts)
    for size in range(n, 0, -1):
        for combo in combinations(verts, size):
            if all(v2 in graph[v1] for v1, v2 in combinations(combo, 2)):
                return size
    return 0

lower = max_clique_size(graph)
print("\nРазмер максимальной клики (нижняя оценка X):", lower)

from collections import deque
def is_bipartite(graph):
    color = {}
    for start in graph:
        if start in color: continue
        color[start] = 0
        q = deque([start])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    q.append(v)
                elif color[v] == color[u]:
                    return False
    return True

print("Граф двудольный:", is_bipartite(graph))
print("Есть ли треугольник:", any(len(set(graph[v]) & set(graph[u])) >= 1 for u in graph for v in graph[u] if v > u))