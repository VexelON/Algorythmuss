import heapq

graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('A', 2), ('D', 5)],
    'C': [('A', 4), ('D', 1), ('E', 7)],
    'D': [('B', 5), ('C', 1), ('F', 3)],
    'E': [('C', 7), ('F', 2), ('G', 6)],
    'F': [('D', 3), ('E', 2), ('H', 4)],
    'G': [('E', 6), ('H', 3)],
    'H': [('F', 4), ('G', 3), ('T', 5)],
    'T': [('H', 5)],
}

h = {'A': 8, 'B': 7, 'C': 6, 'D': 5, 'E': 4, 'F': 3, 'G': 3, 'H': 2, 'T': 0}

def astar(graph, start, goal, h_func):
    open_set = [(h_func[start], start)]
    g = {start: 0}
    came = {}
    explored = []
    while open_set:
        _, cur = heapq.heappop(open_set)
        if cur in explored: continue
        explored.append(cur)
        if cur == goal:
            path = [cur]
            while cur in came:
                cur = came[cur]; path.append(cur)
            return path[::-1], g[goal], explored
        for nb, w in graph[cur]:
            ng = g[cur] + w
            if nb not in g or ng < g[nb]:
                came[nb] = cur
                g[nb] = ng
                heapq.heappush(open_set, (ng + h_func[nb], nb))
    return None, float('inf'), explored

rev = {v: [] for v in graph}
for u in graph:
    for v, w in graph[u]:
        rev[v].append((u, w))

INF = float('inf')
dist = {v: INF for v in graph}; dist['T'] = 0
pq = [(0, 'T')]
while pq:
    d, u = heapq.heappop(pq)
    if d > dist[u]: continue
    for v, w in rev[u]:
        if d + w < dist[v]:
            dist[v] = d + w
            heapq.heappush(pq, (dist[v], v))

print("Истинные расстояния до T:", dist)
print("Проверка допустимости (h <= d):")
for v in h:
    ok = h[v] <= dist[v]
    print(f"  {v}: h={h[v]}, d={dist[v]} -> {'OK' if ok else 'НАРУШЕНО'}")

p, c, e = astar(graph, 'A', 'T', h)
print("\nA* (h по рисунку):")
print("  Путь:", " -> ".join(p))
print("  Стоимость:", c)
print("  Исследовано:", e, f"({len(e)} вершин)")

h0 = {v: 0 for v in graph}
p0, c0, e0 = astar(graph, 'A', 'T', h0)
print("\nA* при h=0 (Дейкстра):")
print("  Путь:", " -> ".join(p0))
print("  Стоимость:", c0)
print("  Исследовано:", e0, f"({len(e0)} вершин)")