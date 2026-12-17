"""Per-denominator variance of C(a/q) over unit numerators a.

C(z) as in fourth_moment.py. For q of degree h, reports
(1/phi) sum_{(a,q)=1} (C(a/q) - lam)^2 / lam and the max.

Usage: denominator_variance.py n d h seed
"""
import itertools
import random
import sys

import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import pdivmod, pgcd, pmul, trim

P = 3


def table(n, d):
    k, u = n // 3, n // 6
    lz, r = d - 2, d - k
    idx = np.arange(3 ** lz, dtype=np.int64)
    Z = np.empty((3 ** lz, lz), dtype=np.float32)
    for j in range(lz):
        Z[:, j] = (idx // 3 ** j) % 3
    C = np.zeros(3 ** lz, dtype=np.int32)
    for U in itertools.product(range(P), repeat=u):
        U = trim(list(U))
        if not U:
            continue
        c = pmul(U, U)
        M = np.zeros((lz, r), dtype=np.float32)
        for j in range(1, r + 1):
            for i, ci in enumerate(c):
                M[i + j - 1, j - 1] = ci
        V = np.rint(Z @ M).astype(np.int64) % 3
        mask = V[:, r - 1] == 1
        for j in range(r - 1):
            mask &= V[:, j] == 0
        C += mask
    return C


def report(name, q, C, lz, lam):
    h = len(q) - 1
    vals = []
    for low in itertools.product(range(P), repeat=h):
        a = trim(list(low))
        if not a or len(pgcd(a, q)) > 1:
            continue
        quo, _ = pdivmod([0] * lz + a, q)
        quo = quo + [0] * (lz - len(quo))
        # digit j (coefficient of T^-j) is quo[lz - j]
        z = sum(quo[lz - 1 - j] * 3 ** j for j in range(lz))
        vals.append(int(C[z]))
    v = np.array(vals, dtype=np.float64)
    print(f"  {name} q={q} units={len(v)} mean={v.mean():.3f} "
          f"var/lam={((v - lam) ** 2).mean() / lam:.3f} max={v.max():.0f}")


def main(n, d, h, seed):
    k, u = n // 3, n // 6
    lz = d - 2
    lam = 3.0 ** (k + u - d)
    C = table(n, d)
    rng = random.Random(seed)
    print(f"n={n} d={d} u={u} r={d - k} h={h} lam={lam:.2f}")
    done = 0
    while done < 6:
        q = [rng.randrange(3) for _ in range(h)] + [1]
        der = trim([(i * x) % P for i, x in enumerate(q)][1:])
        if not der or len(pgcd(q, der)) > 1:
            continue
        report("squarefree", q, C, lz, lam)
        done += 1
    # excluded shapes: perfect square (h even) or linear times square (h odd)
    for _ in range(2):
        c = [rng.randrange(3) for _ in range(h // 2)] + [1]
        q = pmul(c, c)
        if h % 2:
            q = pmul(q, [rng.randrange(3), 1])
        report("square-ish", q, C, lz, lam)
    sys.stdout.flush()


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:5]))
