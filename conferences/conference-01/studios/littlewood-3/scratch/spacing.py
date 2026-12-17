"""Spacing of cube-root fractions t_D/D over F_3[T].

For every squarefree monic D of degree d, t = t_D solves t^3 = -a T mod D.
Bucket D by the first j digits of t/D (coefficients of T^-1 .. T^-j).
Report occupancy statistics. Also asserts the thirds lemma
d0 - a t d1 + t^2 d2 = 0 mod D with D = d0^3 + T d1^3 + T^2 d2^3.

Usage: spacing.py d [a]
"""
import itertools
import sys
from collections import Counter

P = 3


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def pmod(a, D):
    a = a[:]
    d = len(D) - 1
    for i in range(len(a) - 1, d - 1, -1):
        c = a[i]
        if c:
            for j in range(d + 1):
                a[i - d + j] = (a[i - d + j] - c * D[j]) % P
    return trim(a[:d])


def pdivmod(a, D):
    a = a[:]
    d = len(D) - 1
    q = [0] * max(len(a) - d, 0)
    for i in range(len(a) - 1, d - 1, -1):
        c = a[i]
        if c:
            q[i - d] = c
            for j in range(d + 1):
                a[i - d + j] = (a[i - d + j] - c * D[j]) % P
    return q, trim(a[:d])


def pgcd(a, b):
    a, b = trim(a[:]), trim(b[:])
    while b:
        inv = b[-1]  # 1 or 2, self-inverse mod 3
        bm = [(x * inv) % P for x in b]
        a, b = b, pmod(a, bm)
    return a


def pmul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % P
    return out


def padd(a, b, sb=1):
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] = x
    for i, y in enumerate(b):
        out[i] = (out[i] + sb * y) % P
    return trim(out)


def cube_root(c, D, cols):
    d = len(D) - 1

    def cube(x):
        out = [0] * d
        for i, xi in enumerate(x):
            if xi:
                col = cols[i]
                for j, v in enumerate(col):
                    out[j] = (out[j] + xi * v) % P
        return trim(out)

    x = c[:]
    for _ in range(10000):
        y = cube(x)
        if y == c:
            return x
        x = y
    raise RuntimeError("no cube root orbit")


def main(d, a):
    c = trim([0, (-a) % P])
    buckets = {j: Counter() for j in (d - 2, d - 1, d, d + 1, d + 2)}
    nsq = 0
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        nsq += 1
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        t = cube_root(c, D, cols)
        # thirds lemma
        d0, d1, d2 = trim(D[0::3]), trim(D[1::3]), trim(D[2::3])
        lhs = padd(padd(d0, pmul(t, d1), (-a) % P), pmul(pmul(t, t), d2))
        assert not pmod(lhs, D), (D, t)
        q, _ = pdivmod([0] * (d + 2) + t, D)
        # q has degree < d + 2, digits T^-1 .. T^-(d+2) are q[d+1] .. q[0]
        q = q + [0] * (d + 2 - len(q))
        digits = tuple(q[::-1])
        for j in buckets:
            buckets[j][digits[:j]] += 1
    print(f"d={d} a={a} squarefree={nsq} thirds lemma holds for all")
    for j in sorted(buckets):
        b = buckets[j]
        s2 = sum(v * v for v in b.values())
        mx = max(b.values())
        lam = nsq / 3 ** j
        hist = Counter(b.values())
        print(f"  digits={j} buckets_used={len(b)} sum_b2={s2} sum_b2/N={s2 / nsq:.4f} "
              f"poisson={1 + lam:.4f} max={mx} hist={sorted(hist.items())}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
