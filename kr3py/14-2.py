import matplotlib.pyplot as plt
import numpy as np

def nash_bargaining(M, d):
    d1, d2 = d
    u1 = (M + d1 - d2) / 2
    u2 = (M - d1 + d2) / 2
    return u1, u2

M = 8
d = (1, 1)
u1, u2 = nash_bargaining(M, d)
print(f"d=(1,1): u1={u1}, u2={u2}, сумма={u1+u2}")

for dd in [(2, 2), (3, 1)]:
    a, b = nash_bargaining(M, dd)
    print(f"d={dd}: u1={a}, u2={b}, сумма={a+b}")

# График
u1_vals = np.linspace(1, 7, 100)
u2_pareto = M - u1_vals
plt.fill_between([0, 8], 0, 8, alpha=0.1)
plt.plot(u1_vals, u2_pareto, 'b-', label='Граница Парето')
plt.scatter(*d, color='red', zorder=5, label=f'Точка разногласия {d}')
plt.scatter(u1, u2, color='green', zorder=5, label=f'Решение Нэша ({u1}, {u2})')
plt.xlabel('Выигрыш игрока 1'); plt.ylabel('Выигрыш игрока 2')
plt.title('Задача торга: решение Нэша')
plt.legend(); plt.grid(True); plt.show()