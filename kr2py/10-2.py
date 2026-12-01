graph = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D', 'E'],
    'D': ['A', 'B', 'C', 'F'],
    'E': ['C', 'F', 'G'],
    'F': ['D', 'E', 'G', 'H'],
    'G': ['E', 'F', 'H'],
    'H': ['F', 'G'],
}
vertices = list(graph)

def bron_kerbosch(R, P, X, g, cliques):
    if not P and not X:
        cliques.append(R)
        return
    for v in list(P):
        bron_kerbosch(R | {v},
                      P & set(g[v]),
                      X & set(g[v]),
                      g, cliques)
        P.remove(v)
        X.add(v)

cliques = []
bron_kerbosch(set(), set(vertices), set(), graph, cl