graph = {
    'A': ['B', 'C', 'D'],
    'B': ['A', 'C', 'E'],
    'C': ['A', 'B', 'D', 'E', 'F'],
    'D': ['A', 'C', 'F'],
    'E': ['B', 'C', 'F', 'G'],
    'F': ['C', 'D', 'E', 'G'],
    'G': ['E', 'F'],
}

degrees = {v: len(nb) for v, nb in graph.items()}
print("Степени вершин:", degrees)

odd = [v for v, d in degrees.items() if d % 2 != 0]
print("Вершины нечётной степени:", odd)
print("Их количество:", len(odd))

if len(odd) == 0:
    print("Граф эйлеров.")
elif len(odd) == 2:
    print("Граф полуэйлеров.")
else:
    print("Граф НЕ эйлеров и НЕ полуэйлеров.")