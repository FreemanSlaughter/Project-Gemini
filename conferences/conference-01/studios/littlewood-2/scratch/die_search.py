"""Search 6-face dice (nonnegative, sum 30) against the house dice."""
from fractions import Fraction

HOUSE = {
    "B": [1, 1, 6, 6, 8, 8],
    "C": [3, 3, 5, 5, 7, 7],
    "U": [5] * 6,
    "A": [2, 2, 4, 4, 9, 9],
}


def win(x, y):
    return Fraction(sum(a > b for a in x for b in y), 36)


def parts(total, k, lo):
    if k == 1:
        if total >= lo:
            yield [total]
        return
    for a in range(lo, total // k + 1):
        for rest in parts(total - a, k - 1, a):
            yield [a] + rest


best = []
for d in parts(30, 6, 0):
    w = {k: win(d, h) for k, h in HOUSE.items()}
    l = {k: win(h, d) for k, h in HOUSE.items()}
    beats = sum(w[k] > l[k] for k in HOUSE)
    best.append((beats, sum(w.values()) / 4, d, w))
best.sort(key=lambda t: (t[0], t[1]), reverse=True)
for beats, avg, d, w in best[:8]:
    print(beats, float(avg), d, {k: str(v) for k, v in w.items()})
