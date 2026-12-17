"""Independent second implementation of the R3 040 finite check, from the pseudocode in
round-03/island-3/room/040. Exact arithmetic in tenths. Written without reading the first script."""
import itertools

def parts4(A):
    out = []
    for e in itertools.product(range(A + 1), repeat=4):
        if sum(e) == A and list(e) == sorted(e, reverse=True):
            out.append(e)
    return out

def ceil_div(a, b):
    return -((-a) // b)

def run(maxaq, ycoef=5):
    positives = []
    cases = 0
    for A in range(1, maxaq + 1):
        for q in range(1, maxaq + 1):
            for e in parts4(A):
                if max(e) < A - q:
                    continue
                fs = [0] if A % 2 == 1 else range(0, q + 2)
                for f in fs:
                    C10 = 10 + 5 * (A % 2) if f == 0 else 10 * (2 - f)
                    B = q + 1 - f - A
                    X10, Y10 = [], []
                    for ei in e:
                        z = max(1 if ei == A else 0,
                                ceil_div(ei - max(A - q, min(ei, A - ei)), 2))
                        p = max(B + ei - 2 * z, 0)
                        h = (q + ei - p) % 2
                        x = C10 + max(-10 * q + 4 * h - 10 * ei - 30 * z,
                                      -10 * q - 20 * ei - 20 * z,
                                      -8 * q - 20 * p - 20 * ei - 40 * z)
                        y = None if (p == 0 and (q + ei) % 2 == 1) else \
                            C10 + ycoef * q - 20 * p - 40 * ei - 40 * z
                        X10.append(x)
                        Y10.append(y)
                    gains = sorted([Y10[i] - X10[i] for i in range(4) if Y10[i] is not None],
                                   reverse=True)
                    for l in range(0, len(gains) + 1):
                        cases += 1
                        tot = sum(X10) + sum(gains[:l])
                        if tot > 0:
                            positives.append((A, q, f, e, l, tot / 10))
    return cases, positives

if __name__ == "__main__":
    for m in (7, 10, 12):
        c, p = run(m)
        print(m, c, p)
