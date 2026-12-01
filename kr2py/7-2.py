import heapq, math

grid = [
    list("S...#..."),
    list(".#.#.##."),
    list(".#....#."),
    list(".###.#.#"),
    list("....#..."),
    list("###.#.##"),
    list("........"),
    list(".#####.G"),
]
n, m = len(grid), len(grid[0])
start, goal = (0, 0), (7, 7)

def manhattan(p): return abs(p[0]-goal[0]) + abs(p[1]-goal[1])
def euclid(p):    return math.hypot(p[0]-goal[0], p[1]-goal[1])

def astar(grid, start, goal, heuristic):
    open_set = [(heuristic(start), start)]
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
        r, c = cur
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if not (0 <= nr < n and 0 <= nc < m): continue
            if grid[nr][nc] == '#': continue
            ng = g[cur] + 1
            if (nr, nc) not in g or ng < g[(nr, nc)]:
                came[(nr, nc)] = cur
                g[(nr, nc)] = ng
                heapq.heappush(open_set, (ng + heuristic((nr, nc)), (nr, nc)))
    return None, float('inf'), explored

def dijkstra(grid, start, goal):
    open_set = [(0, start)]
    dist = {start: 0}
    explored = []
    while open_set:
        d, cur = heapq.heappop(open_set)
        if cur in explored: continue
        explored.append(cur)
        if cur == goal: return dist[goal], explored
        r, c = cur
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if not (0 <= nr < n and 0 <= nc < m): continue
            if grid[nr][nc] == '#': continue
            nd = d + 1
            if (nr, nc) not in dist or nd < dist[(nr, nc)]:
                dist[(nr, nc)] = nd
                heapq.heappush(open_set, (nd, (nr, nc)))
    return None, explored

p1, c1, e1 = astar(grid, start, goal, manhattan)
p2, c2, e2 = astar(grid, start, goal, euclid)
cd, ed = dijkstra(grid, start, goal)

print("1) A* манхэттен:")
print("   Путь:", p1); print("   Длина:", c1)
print("2) A* евклид:")
print("   Путь:", p2); print("   Длина:", c2)
print("3) Исследовано клеток:")
print("   A* (манхэттен):", len(e1))
print("   A* (евклид):  ", len(e2))
print("   Дейкстра:     ", len(ed))