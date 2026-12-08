def minimax_array(tree):
    return max(min(branch) for branch in tree)

tree = [[7, 2, 1], [9, 4, 6], [3, 8, 1]]

mins = [min(b) for b in tree]
print("Значения MIN-узлов:", mins)
best = max(mins)
print("Значение корня:", best)
print("Оптимальный ход MAX: поддерево", mins.index(best) + 1)
print("Проверка функцией минимакса:", minimax_array(tree))