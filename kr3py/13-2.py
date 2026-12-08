def find_pure_ne(matrix):
    n, m = len(matrix), len(matrix[0])
    ne = []
    for i in range(n):
        for j in range(m):
            br1 = all(matrix[i][j][0] >= matrix[k][j][0] for k in range(n))
            br2 = all(matrix[i][j][1] >= matrix[i][k][1] for k in range(m))
            if br1 and br2:
                ne.append((i, j))
    return ne

def dominates(row, other):
    return all(x >= y for x, y in zip(row, other))

matrix = [
    [(3, 3), (0, 5)],
    [(5, 0), (1, 1)],
]

names_A = ["L", "R"]
names_B = ["L", "R"]

ne = find_pure_ne(matrix)
print("Чистые NE в исходной игре:", [(names_A[i], names_B[j]) for i, j in ne])

A_rows = [[matrix[i][j][0] for j in range(2)] for i in range(2)]
B_cols = [[matrix[i][j][1] for i in range(2)] for j in range(2)]

print("\nДоминирование у A:")
for i in range(2):
    for k in range(2):
        if i != k and dominates(A_rows[i], A_rows[k]):
            print(f"  {names_A[i]} доминирует {names_A[k]}")

print("Доминирование у B:")
for j in range(2):
    for k in range(2):
        if j != k and dominates(B_cols[j], B_cols[k]):
            print(f"  {names_B[j]} доминирует {names_B[k]}")

# Упрощённая игра после удаления L: только (R, R)
print("\nПосле удаления доминируемых стратегий остаётся:")
print("  (R, R) =", matrix[1][1])

# Парето-проверка
print("\nПарето-анализ:")
cells = {(names_A[i], names_B[j]): matrix[i][j] for i in range(2) for j in range(2)}
for c, u in cells.items():
    dominated = any(
        v[0] >= u[0] and v[1] >= u[1] and (v[0] > u[0] or v[1] > u[1])
        for c2, v in cells.items() if c2 != c
    )
    print(f"  {c} = {u}: {'Парето-доминируется' if dominated else 'Парето-оптимально'}")