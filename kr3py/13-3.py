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

def find_mixed_ne_2x2(A):
    a, b = A[0]
    c, d = A[1]
    denom1 = (b - d) + (c - a)
    denom2 = (d - c) + (a - b)
    if denom1 == 0 or denom2 == 0:
        return None
    q = (b - d) / denom1
    p = (d - c) / denom2
    if 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q)
    return None

matrix = [
    [(5, 5), (0, 3), (4, 2)],
    [(3, 0), (4, 4), (1, 5)],
    [(2, 4), (5, 1), (3, 3)],
]
names_A = ["Top", "Middle", "Bottom"]
names_B = ["Left", "Center", "Right"]

ne = find_pure_ne(matrix)
print("Чистые NE:")
for i, j in ne:
    print(f"  ({names_A[i]}, {names_B[j]}) = {matrix[i][j]}")

# Проверка доминирования
def strictly_dominates(row, other):
    return all(x >= y for x, y in zip(row, other)) and any(x > y for x, y in zip(row, other))

A_rows = [[matrix[i][j][0] for j in range(3)] for i in range(3)]
B_cols = [[matrix[i][j][1] for i in range(3)] for j in range(3)]

print("\nСтрогие доминирования у A:")
found = False
for i in range(3):
    for k in range(3):
        if i != k and strictly_dominates(A_rows[i], A_rows[k]):
            print(f"  {names_A[i]} доминирует {names_A[k]}")
            found = True
if not found:
    print("  нет")

print("Строгие доминирования у B:")
found = False
for j in range(3):
    for k in range(3):
        if j != k and strictly_dominates(B_cols[j], B_cols[k]):
            print(f"  {names_B[j]} доминирует {names_B[k]}")
            found = True
if not found:
    print("  нет")

# Упрощение невозможно -> смешанное 2x2 не считается
print("\nСтрогих доминирований нет -> упростить до 2x2 нельзя.")
print("Смешанное NE для 2x2: не применимо (игра остаётся 3x3).")