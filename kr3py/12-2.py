leaves_examined = 0
cutoffs = []

def alphabeta_tree(tree):
    global leaves_examined
    alpha = -float('inf')
    beta = float('inf')
    best = -float('inf')
    for idx, branch in enumerate(tree):
        value = float('inf')
        for leaf_idx, leaf in enumerate(branch):
            leaves_examined += 1
            value = min(value, leaf)
            if alpha >= value:
                cutoffs.append((idx + 1, leaf_idx + 1, leaf, alpha, value))
                break
        best = max(best, value)
        alpha = max(alpha, best)
        print(f"MIN{idx+1}: значение {value}, alpha после = {alpha}")
    return best

def minimax_tree(tree):
    return max(min(b) for b in tree)

tree = [[4, 8, 6], [2, 9, 5], [7, 3, 8]]

print("Альфа-бета обход:")
result_ab = alphabeta_tree(tree)
print("\nЗначение корня (alpha-beta):", result_ab)
print("Отсечения (MIN-узел, лист, оценка, alpha, beta):", cutoffs)
print("Рассмотрено листьев:", leaves_examined, "из", sum(len(b) for b in tree))
print("Значение минимакса:", minimax_tree(tree))
print("Значения совпадают:", result_ab == minimax_tree(tree))