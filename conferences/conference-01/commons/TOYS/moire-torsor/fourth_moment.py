"""Moments of the count C(z) over all digit strings z, against sample points.

C(z) = #{U != 0, deg U < u : digits 1..d-k of U^2 z read 0,...,0,1}, where
z = sum_j z_j T^-j has d-2 digits. For a squarefree D of degree d,
#A_D = C(first d-2 digits of t_D / D).

Usage: fourth_moment.py n d samples seed
"""
import itertools
import random
import sys

import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pdivmod, pmod, pmul, trim
from level_check import random_prime, mulmod

P = 3


def stats(name, c, lam):
    c = np.asarray(c, dtype=np.float64)
    m = c.mean()
    e = c - lam
    v = (e ** 2).mean()
    m4 = (e ** 4).mean()
    pois4 = 8 * lam + 12 * lam * lam
    print(f"  {name}: count={len(c)} mean={m:.4f} var/lam={v / lam:.4f} "
          f"m4={m4:.2f} m4/(8lam+12lam^2)={m4 / pois4:.4f} max={c.max():.0f}")


def main(n, d, samples, seed):
    k, u = n // 3, n // 6
    lz = d - 2
    r = d - k
    lam = 3.0 ** (k + u - d)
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
    print(f"n={n} d={d} k={k} u={u} strings=3^{lz} lam={lam:.3f} peak 2*3^(u-1)={2 * 3 ** (u - 1)}")
    stats("all strings ", C, lam)
    top = np.sort(C)[::-1][:8]
    print(f"  top counts over all strings: {top.tolist()}")
    for thr in (4, 8, 16):
        cut = lam + thr * (2 * lam) ** 0.5
        print(f"  strings with C > lam + {thr} sd: {(C > cut).sum()}")
    rng = random.Random(seed)
    vals = []
    c0 = trim([0, 2])  # -a T with a = 1
    for s in range(samples):
        D = random_prime(d, rng)
        cols = []
        rr = [1]
        for _ in range(d):
            cols.append(rr)
            rr = pmod([0, 0, 0] + rr, D)
        t = cube_root(c0, D, cols)
        q, _ = pdivmod([0] * (d + 2) + t, D)
        q = q + [0] * (d + 2 - len(q))
        digits = q[::-1]
        z = sum(digits[j] * 3 ** j for j in range(lz))
        vals.append(int(C[z]))
        if s < 20:
            # red witness: direct count of #A_D
            cnt = 0
            for U in itertools.product(range(P), repeat=u):
                U = trim(list(U))
                if not U:
                    continue
                R = mulmod(t, mulmod(U, U, D), D)
                if len(R) == k + 1 and R[-1] == 1:
                    cnt += 1
            assert cnt == vals[-1], (D, cnt, vals[-1])
    print("  bucket lemma verified on 20 primes by direct count")
    stats("prime moduli", vals, lam)
    sys.stdout.flush()


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:5]))
