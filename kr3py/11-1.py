def xor_all(heaps):
    x = 0
    for h in heaps:
        x ^= h
    return x

def all_winning_moves(heaps):
    x = xor_all(heaps)
    if x == 0:
        return []
    moves = []
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            moves.append((i, h - target, target))
    return moves

heaps = [1, 3, 5]
x = xor_all(heaps)
print("Позиция:", heaps)
print("XOR =", x, "->", "выигрышная" if x != 0 else "проигрышная")

moves = all_winning_moves(heaps)
print("Все выигрышные ходы:")
for i, take, target in moves:
    new = heaps[:]
    new[i] = target
    print(f"  из кучки {i+1} убрать {take} (было {heaps[i]}, стало {target}) -> {new}, XOR={xor_all(new)}")

if moves:
    i, take, target = moves[0]
    new = heaps[:]; new[i] = target
    print(f"\nПервый найденный ход: кучка {i+1}, убрать {take} -> {new}")