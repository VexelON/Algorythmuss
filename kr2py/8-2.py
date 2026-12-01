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

names = ['Spb','Moscow','NN','Kazan','Samara','Ufa',
         'Ekaterinburg','Tyumen','Volgograd','Rostov','Krasnodar']

edges = [
    (650, 0, 1), (1200, 0, 2), (400, 1, 2), (800, 1, 3),
    (400, 2, 3), (450, 3, 4), (500, 3, 5), (450, 4, 5),
    (550, 5, 6), (350, 6, 7), (850, 4, 8), (400, 8, 9),
    (250, 9, 10), (900, 4, 9),
]

n = 11
mst, total = kruskal(n, edges)
print("MST (Краскал):")
for u, v, w in mst:
    print(f"  {names[u]} - {names[v]}: {w}")
print("Общая длина:", total)

deg = {i: 0 for i in range(n)}
for u, v, _ in mst:
    deg[u] += 1; deg[v] += 1
print("\nСтепени в MST:")
for i in sorted(deg, key=lambda x: -deg[x]):
    if deg[i] > 0:
        print(f"  {names[i]}: {deg[i]}")