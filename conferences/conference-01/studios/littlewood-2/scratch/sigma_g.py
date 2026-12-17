"""Brute-force Sigma(g) = sum over s in ker_m(g), all deg s_i = m-1,
of chi_3(product of leading coefficients).

Usage: python3 -I sigma_g.py M J SAMPLES SEED EXACT
EXACT=1: all g_i of exact degree J. EXACT=0: max degree J.
Prediction: Sigma(g) = 2 t 3^n with t in {0,1,2,3}, never negative.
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
    while a and len(a) - 1 >= db:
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


def nullspace(cols, nrows):
    ncols = len(cols)
    rows = [[c[r] if r < len(c) else 0 for c in cols] for r in range(nrows)]
    pivots = []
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
        pivots.append(col)
        rank += 1
    free = [c for c in range(ncols) if c not in pivots]
    basis = []
    for fc in free:
        vec = [0] * ncols
        vec[fc] = 1
        for r, pc in enumerate(pivots):
            vec[pc] = (-rows[r][fc]) % 3
        basis.append(vec)
    return basis


CHI = {0: 0, 1: 1, 2: -1}


def sigma(gs, m, j):
    cols = []
    for g in gs:
        sq = mul(g, g)
        for k in range(m):
            cols.append([0] * k + sq)
    basis = nullspace(cols, 2 * j + m)
    tops = [[b[i * m + m - 1] for i in range(4)] for b in basis]
    total = 0
    for coef in itertools.product(range(3), repeat=len(basis)):
        prod = 1
        for i in range(4):
            u = sum(c * t[i] for c, t in zip(coef, tops)) % 3
            prod *= CHI[u]
            if not prod:
                break
        total += prod
    return total, len(basis)


def main():
    m, j, samples, seed, exact = (int(x) for x in sys.argv[1:6])
    rng = random.Random(seed)
    hist = {}
    bad = 0
    done = 0
    while done < samples:
        gs = []
        for i in range(4):
            g = [rng.randrange(3) for _ in range(j)] + [rng.randrange(1, 3)]
            if not exact and i > 0:
                g = trim([rng.randrange(3) for _ in range(j + 1)])
                if not g:
                    g = [1]
            gs.append(g)
        d = gs[0]
        for g in gs[1:]:
            d = gcd(d, g)
        if len(d) != 1:
            continue
        done += 1
        val, dim = sigma(gs, m, j)
        hist[(dim, val)] = hist.get((dim, val), 0) + 1
        ok = val >= 0
        if val > 0:
            w = val
            while w % 3 == 0:
                w //= 3
            ok = w in (2, 4)
        if not ok:
            bad += 1
    print("m=%d j=%d samples=%d exact=%d" % (m, j, samples, exact))
    print("values not of the form 2 t 3^n, t in {0,1,2,3}: %d" % bad)
    print("(dim ker, Sigma) histogram: %s" % sorted(hist.items()))
    mean = sum(v * c for (_, v), c in hist.items()) / float(samples)
    print("mean Sigma: %.4f" % mean)


main()
