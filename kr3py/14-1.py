bids = {'A': 120, 'B': 150, 'C': 90, 'D': 175}

def vickrey(bids):
    s = sorted(bids.items(), key=lambda x: -x[1])
    winner, top = s[0]
    second = s[1][1]
    return winner, second, top - second

def first_price(bids):
    s = sorted(bids.items(), key=lambda x: -x[1])
    winner, top = s[0]
    return winner, top

def dutch(bids, start=200, step=25):
    price = start
    top_player = max(bids, key=bids.get)
    while price > 0:
        if bids[top_player] >= price:
            return top_player, price
        price -= step
    return top_player, 0

def english(bids):
    s = sorted(bids.items(), key=lambda x: -x[1])
    winner = s[0][0]
    second = s[1][1]
    return winner, second + 1  # чуть больше второй

w, p, surplus = vickrey(bids)
print("Викри: победитель", w, "цена", p, "излишек", surplus)
print("Закрытый первый:", first_price(bids))
print("Голландский:", dutch(bids))
print("Английский:", english(bids))

# Для B при разных ставках
true_b = 150
for b in [150, 200]:
    s = sorted([('A',120),('B',b),('C',90),('D',175)], key=lambda x:-x[1])
    if s[0][0] == 'B':
        price = s[1][1]
        print(f"B ставит {b}: выигрывает, платит {price}, излишек {true_b - price}")
    else:
        print(f"B ставит {b}: проигрывает, излишек 0")