"""Exact small-field checks. No files or nonstandard modules."""
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product


def balance(q, red):
    def add(x, y):
        return tuple((u + v) % q for u, v in zip(x, y))

    def mul(x, y):
        c = [0] * 5
        for i, u in enumerate(x):
            for j, v in enumerate(y):
                c[i+j] += u*v
        return tuple(t % q for t in c[:4])

    def dot(x, y):
        return sum(u*v for u, v in zip(x, y)) % q

    def norm(c):
        # Squared modulus at a primitive second or third root.
        return (q*sum(t*t for t in c) - sum(c)**2) // (q-1)

    short = list(product(range(q), repeat=2))
    monic = [x + (1,) for x in short]
    space = list(product(range(q), repeat=4))
    # Evaluate mu on monic quartics by counting ordered factorizations
    # via the inverse of the constant-one function.
    mu = {(): 1}
    for m in range(1, 5):
        counts = Counter()
        for u, val in mu.items():
            for v in product(range(q), repeat=m-len(u)):
                # Longer polynomials require full convolution here.
                c = [0] * (m+1)
                for i, x in enumerate(u + (1,)):
                    for j, y in enumerate(v + (1,)):
                        c[i+j] += x*y
                counts[tuple(t % q for t in c[:-1])] -= val
        mu.update(counts)
    assert sum(mu[x]**2 for x in space) == q**4-q**3
    hist = Counter()
    tested = 0
    ad = {(a, d): mul(a, d) for a in monic for d in monic + short}
    for z in space:
        keys = {a: tuple(dot(z, ad[a, d]) for d in short) for a in monic}
        hist[len(set(keys.values()))] += 1
        for h in short:
            rows = {}
            for a in monic:
                c = [0]*q
                for t in space:
                    c[dot(t, z)] += mu[t]*mu[add(t, ad[a, h])]
                rows[a] = c
            lhs = 0
            for d in monic:
                c = [0]*q
                for a in monic:
                    for j, v in enumerate(rows[a]):
                        c[(j-dot(z, ad[a, d])) % q] += v
                lhs += norm(c)
            grouped = {}
            for a in monic:
                c = grouped.setdefault(keys[a], [0]*q)
                for j, v in enumerate(rows[a]):
                    c[(j-dot(z, ad[a, (0, 0, 1)])) % q] += v
            rhs = len(short)*sum(norm(c) for c in grouped.values())
            mult = len(short) // len(grouped)
            bound = len(short)*(mult-int(red))*sum(map(norm, rows.values()))
            if lhs != rhs or lhs > bound:
                return "rank failure", q, z, h, lhs, rhs, bound
            tested += 1
    return "balance", q, tested, sorted(hist.items())


def binary(red):
    def mul(x, y, m):
        out = 0
        while y:
            if y & 1:
                out ^= x
            x <<= 1
            if x.bit_length() == m.bit_length():
                x ^= m
            y >>= 1
        return out

    # E=T, F=T(T+1)^2, M=T^2(T+1)^2. Project two factors.
    m = 20
    hist = [0]*16
    for u, v, w in product(range(1, 16, 2), range(1, 16, 2), range(16)):
        wu = 2*(u.bit_count() % 2)
        wv = 1 if red else 2*(v.bit_count() % 2)
        hist[mul(mul(u, v, m), w, m)] += wu*wv
    # Field with T^5+T^2+1=0, additive character from the high bit.
    m = 37
    units = range(1, 32)
    inv = {x: next(y for y in units if mul(x, y, m) == 1) for x in units}
    def psi(x):
        return 1-2*(x >> 4)
    kl = [sum(psi(x ^ y ^ mul(a, inv[mul(x, y, m)], m))
              for x in inv for y in inv) for a in inv]
    moment = sum(x*x for x in kl)
    assert 31*moment == 1 + 30*32**3
    assert max(map(abs, kl))**2 > 16*32
    if set(hist) != {64}:
        return "projection failure", hist[0], hist[1]
    return "projection", len(hist), hist[0], "Kl3", moment, max(map(abs, kl))


if __name__ == "__main__":
    assert __debug__
    red = "--red" in sys.argv
    with ProcessPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(binary, red)]
        jobs.extend(pool.submit(balance, q, red) for q in (2, 3))
        results = [job.result() for job in jobs]
    print(results)
    assert all("failure" not in r[0] for r in results), results
