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
    [(4, 3), (1, 4)],
    [(3, 1), (2, 2)],
]
A = [[4, 1], [3, 2]]

print("Чистые NE:", find_pure_ne(matrix))
print("Смешанное NE:", find_mixed_ne_2x2(A))

# Доминирование
def dominates(row_or_col, other):
    return all(x >= y for x, y in zip(row_or_col, other))

p1 = [matrix[0][0][0], matrix[0][1][0]], [matrix[1][0][0], matrix[1][1][0]]
p2 = [matrix[0][0][1], matrix[1][0][1]], [matrix[0][1][1], matrix[1][1][1]]
print("Игрок 1: A1 доминирует A2?", dominates(*p1))
print("Игрок 2: B2 доминирует B1?", dominates(*p2))