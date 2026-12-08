from itertools import combinations
from math import factorial

def shapley_value(players, v):
    n = len(players)
    shapley = {p: 0.0 for p in players}
    for p in players:
        others = [q for q in players if q != p]
        for k in range(n):
            for subset in combinations(others, k):
                S = frozenset(subset)
                S_with_p = S | {p}
                coef = factorial(k) * factorial(n - k - 1) / factorial(n)
                shapley[p] += coef * (v.get(S_with_p, 0) - v.get(S, 0))
    return shapley

players = ['A', 'B', 'C', 'D']
v = {
    frozenset(): 0,
    frozenset(['A']): 5, frozenset(['B']): 3,
    frozenset(['C']): 2, frozenset(['D']): 1,
    frozenset(['A','B']): 10, frozenset(['A','C']): 9,
    frozenset(['A','D']): 8, frozenset(['B','C']): 6,
    frozenset(['B','D']): 5, frozenset(['C','D']): 4,
    frozenset(['A','B','C']): 14, frozenset(['A','B','D']): 13,
    frozenset(['A','C','D']): 12, frozenset(['B','C','D']): 11,
    frozenset(['A','B','C','D']): 20,
}

phi = shapley_value(players, v)
print("Значения Шепли:")
for p in players:
    print(f"  phi({p}) = {phi[p]:.4f}")
print("Сумма:", sum(phi.values()), "v(ABCD) =", v[frozenset(players)])

# Проверка ядра
print("\nПроверка ядра (sum phi_i >= v(S)):")
ok = True
for r in range(1, 5):
    for combo in combinations(players, r):
        S = frozenset(combo)
        s = sum(phi[p] for p in combo)
        status = s >= v[S] - 1e-9
        if not status: ok = False
        print(f"  {sorted(S)}: sum={s:.4f}, v(S)={v[S]}, {'OK' if status else 'НАРУШЕНО'}")
print("Распределение в ядре:", ok)

# Диаграмма
import matplotlib.pyplot as plt
plt.bar(players, [phi[p] for p in players], color=['red','blue','green','orange'])
plt.title("Распределение Шепли")
plt.ylabel("phi_i")
plt.show()