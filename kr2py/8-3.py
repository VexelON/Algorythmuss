class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True

def kruskal(n, edges):
    edges = sorted(edges)
    dsu = DSU(n)
    mst, total = [], 0
    for w, u, v in edges:
        if dsu.union(u, v):
            mst.append((u, v, w))
            total += w
            if len(mst) == n - 1:
                break
    return mst, total

import heapq
def prim(n, adj, start=0):
    visited = [False] * n
    mst, total = [], 0
    pq = [(0, start, -1)]
    while pq and len(mst) < n - 1:
        w, u, p = heapq.heappop(pq)
        if visited[u]: continue
        visited[u] = True
        if p != -1:
            mst.append((p, u, w))
            total += w
        for weight, v in adj[u]:
            if not visited[v]:
                heapq.heappush(pq, (weight, v, u))
    return mst, total

edges = [
    (7, 0, 1), (4, 0, 2), (9, 0, 3), (6, 1, 2), (3, 1, 4),
    (2, 1, 5), (5, 2, 3), (2, 2, 4), (7, 3, 5), (5, 3, 6),
    (4, 4, 5), (6, 4, 7), (3, 5, 6), (5, 5, 7), (2, 6, 7),
]
n = 8
adj = {i: [] for i in range(n)}
for w, u, v in edges:
    adj[u].append((w, v))
    adj[v].append((w, u))

mst_k, total_k = kruskal(n, edges)
mst_p, total_p = prim(n, adj, 0)

print("Краскал:")
for u, v, w in mst_k:
    print(f"  {u+1}-{v+1}: {w}")
print("Сумма:", total_k)

print("\nПрим (старт 1):")
for u, v, w in mst_p:
    print(f"  {u+1}-{v+1}: {w}")
print("Сумма:", total_p)