def xor_all(heaps):
    x = 0
    for h in heaps:
        x ^= h
    return x

def best_move(heaps):
    x = xor_all(heaps)
    if x == 0:
        return None
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            return i, h - target
    return None

heaps = [2, 3, 4, 5]
x = xor_all(heaps)
print("Позиция:", heaps)
print("XOR =", x, "->", "выигрышная" if x != 0 else "проигрышная")

# Проверка всех ходов первого игрока
print("\nВсе возможные ходы первого игрока:")
for i in range(len(heaps)):
    for take in range(1, heaps[i] + 1):
        new = heaps[:]
        new[i] -= take
        nx = xor_all(new)
        print(f"  кучка {i+1}, убрать {take} -> {new}, XOR={nx}, "
              f"{'выигрышная для 2-го' if nx != 0 else 'проигрышная для 2-го'}")

# Симуляция компьютер vs компьютер
print("\nСимуляция:")
state = heaps[:]
turn = 1
while any(state):
    mv = best_move(state)
    if mv is None:
        # если XOR=0, делаем любой ход
        for i, h in enumerate(state):
            if h > 0:
                mv = (i, 1)
                break
    i, take = mv
    state[i] -= take
    print(f"  Ход игрока {turn}: кучка {i+1}, убрать {take} -> {state}")
    turn = 3 - turn

print(f"Победитель: игрок {3 - turn}")