def xor_all(heaps):
    x = 0
    for h in heaps:
        x ^= h
    return x

def normal_nim(heaps):
    x = xor_all(heaps)
    if x == 0:
        return "Второй", None
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            return "Первый", (i, h - target)
    return "Первый", None

def misere_nim_winner(heaps):
    if all(h <= 1 for h in heaps):
        return "Первый" if len(heaps) % 2 == 0 else "Второй"
    return "Первый" if xor_all(heaps) != 0 else "Второй"

# Обычный Ним (7, 7, 7)
heaps = [7, 7, 7]
winner, move = normal_nim(heaps)
print("Обычный Ним (7, 7, 7):")
print("  XOR =", xor_all(heaps), "-> победитель:", winner)
if move:
    i, take = move
    print(f"  Выигрышный ход: кучка {i+1}, убрать {take}")

# Misère Nim (7, 7, 7)
print("\nMisère Nim (7, 7, 7):")
print("  Победитель:", misere_nim_winner(heaps))

# Проверка на пяти позициях
print("\nПроверка misere_nim_winner:")
for pos in [(1,1,1), (1,1), (2,2), (3,4,5), (1,2,3)]:
    print(f"  {pos}: победитель — {misere_nim_winner(list(pos))}")