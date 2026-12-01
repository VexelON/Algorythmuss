graph = {
    'M1': ['M2', 'M3', 'P1'],
    'M2': ['M1', 'M3', 'P1', 'P2'],
    'M3': ['M1', 'M2', 'P1', 'P2', 'P3'],
    'P1': ['M1', 'M2', 'M3', 'P2', 'P3'],
    'P2': ['M2', 'M3', 'P1', 'P3'],
    'P3': ['M3', 'P1', 'P2'],
}

deg = {v: len(graph[v]) for v in graph}
print("Степени:", deg)
order = sorted(graph, key=lambda v: -deg[v])
print("Порядок (Вельш-Пауэлл):", order)

colors = {}
for v in order:
    used = {colors[nb] for nb in graph[v] if nb in colors}
    c = 0
    while c in used:
        c += 1
    colors[v] = c

print("\nРаскраска:")
for v in sorted(colors):
    print(f"  {v}: слот {colors[v] + 1}")
print("Число слотов:", max(colors.values()) + 1)

ok = True
for u in graph:
    for v in graph[u]:
        if u < v and colors[u] == colors[v]:
            ok = False
            print("Конфликт:", u, v)
print("Раскраска корректна:", ok)

slots = {}
for v, c in colors.items():
    slots.setdefault(c, []).append(v)
print("\nРасписание по слотам:")
for c in sorted(slots):
    print(f"  Слот {c+1}: {sorted(slots[c])}")

from itertools import combinations
def max_clique(g):
    vs = list(g)
    for size in range(len(vs), 0, -1):
        for combo in combinations(vs, size):
            if all(v2 in g[v1] for v1, v2 in combinations(combo, 2)):
                return size
    return 0
print("\nНижняя оценка X(G) >= размер максимальной клики =", max_clique(graph))