"""Test: primitive non-spike winners have kernel-bundle jump e_3 > m.

Usage: python3 -I jumpcheck.py M BETA SEED MAXQ
Prime B of degree BETA over F_3, c = BETA - M, v = BETA - M/2.
Winner w at a: deg(a w^2 mod B) < c. For primitive quadruples of
winners (max degree j), count syzygies sum s_i g_i^2 = 0 with
deg s_i < M. Prediction: dimension > 3M - 2j off the spike.
Control: random primitive quadruples from V_v.
"""
import itertools
import random
import sys


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def mul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                r[i + k] = (r[i + k] + x * y) % 3
    return trim(r)


def mod(a, b):
    a = a[:]
    db = len(b) - 1
    inv = 1 if b[-1] == 1 else 2
    while len(a) - 1 >= db and a:
        f = (a[-1] * inv) % 3
        s = len(a) - 1 - db
        for i, y in enumerate(b):
            a[s + i] = (a[s + i] - f * y) % 3
        trim(a)
    return a


def gcd(a, b):
    a, b = a[:], b[:]
    while b:
        a, b = b, mod(a, b)
    return a


def from_idx(n):
    p = []
    while n:
        p.append(n % 3)
        n //= 3
    return p


def is_prime(b):
    d = len(b) - 1
    for e in range(1, d // 2 + 1):
        for n in range(3 ** e, 2 * 3 ** e):
            if not mod(b, from_idx(n)):
                return False
    return True


def nullity(cols, nrows):
    rows = [[c[r] if r < len(c) else 0 for c in cols] for r in range(nrows)]
    ncols = len(cols)
    rank = 0
    for col in range(ncols):
        piv = None
        for r in range(rank, nrows):
            if rows[r][col]:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = 1 if rows[rank][col] == 1 else 2
        rows[rank] = [(x * inv) % 3 for x in rows[rank]]
        for r in range(nrows):
            if r != rank and rows[r][col]:
                f = rows[r][col]
                rows[r] = [(x - f * y) % 3 for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return ncols - rank


def syz_dim(gs, m):
    j = max(len(g) - 1 for g in gs)
    cols = []
    for g in gs:
        sq = mul(g, g)
        for k in range(m):
            cols.append([0] * k + sq)
    return nullity(cols, 2 * j + m), j


def primitive(gs):
    d = gs[0]
    for g in gs[1:]:
        d = gcd(d, g)
    return len(d) == 1


def main():
    m, beta, seed, maxq = (int(x) for x in sys.argv[1:5])
    rng = random.Random(seed)
    c, v = beta - m, beta - m // 2
    while True:
        b = [rng.randrange(3) for _ in range(beta)] + [1]
        if b[0] and is_prime(b):
            break
    print("m=%d beta=%d c=%d v=%d B=%s" % (m, beta, c, v, b))
    ws = [from_idx(n) for n in range(1, 3 ** v)]
    sqs = [mod(mul(w, w), b) for w in ws]
    tested = fails = spike = 0
    hist = {}
    for n in range(1, 3 ** beta):
        a = from_idx(n)
        win = [ws[i] for i, s in enumerate(sqs) if len(mod(mul(a, s), b)) <= c]
        if len(win) ** 4 <= maxq:
            quads = itertools.product(win, repeat=4)
        else:
            quads = (tuple(rng.choice(win) for _ in range(4)) for _ in range(maxq))
        for q in quads:
            if not primitive(q):
                continue
            dim, j = syz_dim(q, m)
            if len(a) - 1 < c - 2 * j:
                spike += 1
                continue
            tested += 1
            ex = dim - max(0, 3 * m - 2 * j)
            hist[(j, ex)] = hist.get((j, ex), 0) + 1
            if ex <= 0:
                fails += 1
    print("primitive non-spike winners tested: %d  spike: %d" % (tested, spike))
    print("failures (no jump): %d" % fails)
    print("(j, excess dim) histogram: %s" % sorted(hist.items()))
    ctl = jump = 0
    while ctl < 5000:
        q = tuple(rng.choice(ws) for _ in range(4))
        if not primitive(q):
            continue
        dim, j = syz_dim(q, m)
        ctl += 1
        if dim > max(0, 3 * m - 2 * j):
            jump += 1
    print("control: random primitive quadruples %d  with jump: %d" % (ctl, jump))


main()
