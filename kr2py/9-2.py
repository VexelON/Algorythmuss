import heapq

edges = [
    ('A','B',6), ('A','C',3), ('A','D',8),
    ('B','D',5), ('B','E',4),
    ('C','D',2), ('C','F',7),
    ('D','E',3), ('D','F',6),
    ('E','F',4), ('E','G',5),
    ('F','G',2),
]
vertices = ['A','B','C','D','E','F','G']

adj = {v: [] for v in vertices}
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

deg = {v: len(adj[v]) for v in vertices}
print("Степени:", deg)
odd = [v for v in vertices if deg[v] % 2 != 0]
print("Нечётные вершины:", odd)

def dijkstra(start):
    dist = {v: float('inf') for v in vertices}
    prev = {v: None for v in vertices}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                prev[v] = u
                heapq.heappush(pq, (dist[v], v))
    return dist, prev

dist_all = {}
for v in odd:
    d, p = dijkstra(v)
    dist_all[v] = (d, p)

print("\nКратчайшие расстояния между нечётными:")
for i in range(len(odd)):
    for j in range(i+1, len(odd)):
        u, v = odd[i], odd[j]
        print(f"  {u}-{v}: {dist_all[u][0][v]}")

best_cost = float('inf')
best_pairs = None

for pairing in [ [(odd[0],odd[1]),(odd[2],odd[3])],
                 [(odd[0],odd[2]),(odd[1],odd[3])],
                 [(odd[0],odd[3]),(odd[1],odd[2])] ]:
    cost = sum(dist_all[u][0][v] for u, v in pairing)
    print(f"Паросочетание {pairing}, стоимость = {cost}")
    if cost < best_cost:
        best_cost = cost
        best_pairs = pairing

print("\nМинимальное паросочетание:", best_pairs, "стоимость:", best_cost)

def get_path(prev, start, end):
    path = []
    cur = end
    while cur is not None:
        path.append(cur)
        if cur == start:
            break
        cur = prev[cur]
    return path[::-1]

print("\nДублируемые пути:")
dup_edges = []
for u, v in best_pairs:
    _, prev = dist_all[u]
    path = get_path(prev, u, v)
    print(f"  {u} -> {v}: {' - '.join(path)} (длина {dist_all[u][0][v]})")
    for i in range(len(path)-1):
        a, b = path[i], path[i+1]
        w = next(w for x, y, w in edges if (x==a and y==b) or (x==b and y==a))
        dup_edges.append((a, b, w))

total_orig = sum(w for _, _, w in edges)
total_route = total_orig + best_cost
print(f"\nСумма рёбер исходного графа: {total_orig}")
print(f"Длина дублирования: {best_cost}")
print(f"Итоговая длина маршрута: {total_route}")

from collections import defaultdict
g = defaultdict(list)
for u, v, w in edges + dup_edges:
    g[u].append(v)
    g[v].append(u)

def is_bridge(u, v, g):
    g[u].remove(v); g[v].remove(u)
    seen = {u}; stack = [u]
    while stack:
        x = stack.pop()
        for y in g[x]:
            if y not in seen:
                seen.add(y); stack.append(y)
    g[u].append(v); g[v].append(u)
    return v not in seen

start = vertices[0]
circuit = [start]
cur = start
g = {v: list(nb) for v, nb in g.items()}
while any(g.values()):
    nb = g[cur]
    if not nb:
        break
    nxt = None
    for x in nb:
        if not is_bridge(cur, x, g):
            nxt = x; break
    if nxt is None:
        nxt = nb[0]
    g[cur].remove(nxt); g[nxt].remove(cur)
    cur = nxt
    circuit.append(cur)

print("\nЭйлеров цикл в дополненном графе:")
print(" -> ".join(circuit))