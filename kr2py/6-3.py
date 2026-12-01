import math

def bellman_ford_arbitrage(rates, start):
    currencies = list({c for t in rates for c in t[:2]})
    idx = {c: i for i, c in enumerate(currencies)}
    n = len(currencies)
    edges = [(idx[u], idx[v], -math.log(w)) for u, v, w in rates]

    INF = float('inf')
    dist = [INF] * n
    prev = [-1] * n
    dist[idx[start]] = 0

    for _ in range(n - 1):
        for u, v, w in edges:
            if dist[u] != INF and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u

    cycle_vertex = -1
    for u, v, w in edges:
        if dist[u] != INF and dist[u] + w < dist[v]:
            cycle_vertex = v
            prev[v] = u
            break

    if cycle_vertex == -1:
        print("Арбитража нет.")
        return None

    x = cycle_vertex
    for _ in range(n):
        x = prev[x]

    cycle = []
    cur = x
    while True:
        cycle.append(cur)
        cur = prev[cur]
        if cur == x:
            break
    cycle.append(x)
    cycle.reverse()

    names = [currencies[i] for i in cycle]
    product = 1.0
    for i in range(len(cycle) - 1):
        u, v = names[i], names[i + 1]
        rate = next(w for a, b, w in rates if a == u and b == v)
        product *= rate

    print("Арбитражный цикл:", " -> ".join(names))
    print(f"Произведение курсов: {product:.6f}")
    print(f"Прибыль с 1000: {1000 * product:.2f}")
    return cycle

rates = [
    ('USD', 'EUR', 0.85), ('EUR', 'GBP', 1.15), ('GBP', 'USD', 1.05),
    ('USD', 'JPY', 145), ('JPY', 'GBP', 0.0075),
]
bellman_ford_arbitrage(rates, 'USD')