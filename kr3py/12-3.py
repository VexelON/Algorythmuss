class Node:
    def __init__(self, value=None, children=None):
        self.value = value
        self.children = children or []

def minimax(node, maximizing):
    if not node.children:
        return node.value
    if maximizing:
        return max(minimax(c, False) for c in node.children)
    return min(minimax(c, True) for c in node.children)

tree_values = [[1, 0, 0], [-1, 1], [0, -1], [0, 1]]
root = Node(children=[
    Node(children=[Node(value=v) for v in branch])
    for branch in tree_values
])

result = minimax(root, True)
mins = [min(b) for b in tree_values]
best_moves = [i + 1 for i, m in enumerate(mins) if m == result]

print("Значения MIN-узлов (O):", mins)
print("Значение корня (X):", result)
print("Оптимальные ходы X (номера поддеревьев):", best_moves)

# Оптимальная последовательность: X идёт в поддерево 1,
# O выбирает лист с оценкой 0 -> ничья
print("\nОптимальная игра: X -> поддерево 1, O -> лист с оценкой 0, результат 0 (ничья)")