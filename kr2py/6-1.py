def bellman_ford(edges, n, start):
    INF = float('inf')
    dist = [INF] * n
    prev = [-1] * n
    dist[start] = 0

    for _ in range(n - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break

    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            print("Есть отрицательный цикл!")
            return None, None

    return dist, prev

def restore_path(prev, start, target):
    path = []
    cur = target
    while cur != -1:
        path.append(cur)
        if cur == start:
            break
        cur = prev[cur]
    return path[::-1]

edges = [
    (0, 1, 4), (0, 2, 3), (1, 2, -2), (1, 3, 7),
    (2, 3, 5), (2, 4, 8), (3, 4, -1), (3, 5, 6), (4, 5, 3),
]
n = 6
dist, prev = bellman_ford(edges, n, 0)
names = ['S', 'A', 'B', 'C', 'D', 'T']
print("Расстояния от S:")
for i, name in enumerate(names):
    print(f"  {name}: {dist[i]}")
path = restore_path(prev, 0, 5)
print("Кратчайший путь S -> T:", " -> ".join(names[i] for i in path))