import heapq

graph = {
    'A': [('B', 3), ('C', 5)],
    'B': [('A', 3), ('D', 4), ('E', 1)],
    'C': [('A', 5), ('D', 2), ('F', 6)],
    'D': [('B', 4), ('C', 2), ('E', 3), ('G', 8)],
    'E': [('B', 1), ('D', 3), ('H', 5)],
    'F': [('C', 6), ('G', 4)],
    'G': [('D', 8), ('F', 4), ('H', 2), ('T', 7)],
    'H': [('E', 5), ('G', 2), ('T', 6)],
    'T': [('G', 7), ('H', 6)],
}

coords = {
    'A': (0, 3), 'B': (2, 5), 'C': (2, 1), 'D': (5, 3),
    'E': (6, 6), 'F': (6, 0), 'G': (9, 1), 'H': (9, 5), 'T': (12, 3),
}
goal = 'T'

def h(v):
    return abs(coords[v][0] - coords[goal][0]) + abs(coords[v][1] - coords[goal][1])

def astar(graph, start, goal):
    open_set = [(h(start), start)]
    g_score = {start: 0}
    came_from = {}
    explored = []
    while open_set:
        _, current = heapq.heappop(open_set)
        explored.append(current)
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            return path[::-1], g_score[goal], explored
        for neighbor, weight in graph[current]:
            tentative_g = g_score[current] + weight
            if neighbor not in g_score or tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                heapq.heappush(open_set, (tentative_g + h(neighbor), neighbor))
    return None, float('inf'), explored

path, cost, explored = astar(graph, 'A', goal)
print("Путь:", " -> ".join(path))
print("Стоимость:", cost)
print("Исследованные вершины:", explored)