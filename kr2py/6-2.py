INF = float('inf')

graph = [
    [0,   5,   10,  INF, INF],
    [INF, 0,   12,  -2,  INF],
    [INF, INF, 0,   2,   INF],
    [INF, INF, INF, 0,   4  ],
    [3,   3,   7,   4,   0  ],
]

def floyd_warshall(graph):
    n = len(graph)
    dist = [row[:] for row in graph]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] != INF and dist[k][j] != INF:
                    if dist[i][k] + dist[k][j] < dist[i][j]:
                        dist[i][j] = dist[i][k] + dist[k][j]

    for i in range(n):
        if dist[i][i] < 0:
            print(f"Отрицательный цикл через вершину {i+1}!")
            return None
    return dist

dist = floyd_warshall(graph)
if dist:
    print("Матрица кратчайших расстояний:")
    print("     " + "".join(f"{j+1:>8}" for j in range(len(dist))))
    for i, row in enumerate(dist):
        print(f"{i+1:>3}  " + "".join(f"{x:>8}" for x in row))