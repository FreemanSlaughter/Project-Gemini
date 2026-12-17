"""Sanity check of Type I counts for A = {G^3 + a T U^6} over F_3.

For prime D of degree d > n/3: D | F iff G = t U^2 mod D with t^3 = -a T.
G is monic of degree n/3, so we need R = t U^2 mod D to have degree
exactly n/3 with leading coefficient 1 (deg D > n/3 means G = R).
Count over U of degree < n/6, compare with main term 3^{n/2 - d}.
"""
import itertools
import random
import sys
sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from slice_census import cycle_type, divmod_poly, trim, P


def mulmod(a, b, D):
    out = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[i + j] = (out[i + j] + x * y) % P
    return divmod_poly(trim(out), D)[1]


def cube_root_of(c, D):
    d = len(D) - 1
    t = c[:]
    for _ in range(d - 1):
        t = mulmod(mulmod(t, t, D), t, D)
    return t


def random_prime(d, rng):
    while True:
        D = [rng.randrange(3) for _ in range(d)] + [1]
        if D[0] == 0:
            continue
        g = [(i * c) % P for i, c in enumerate(D)][1:]
        if not trim(g[:]):
            continue
        from slice_census import gcd_poly
        if len(gcd_poly(D, trim(g))) > 1:
            continue
        if len(cycle_type(D)) == 1:
            return D


def run(n, a, d, samples, rng):
    m, u = n // 3, n // 6
    Us = [trim(list(c)) for c in itertools.product(range(3), repeat=u)]
    main = 3.0 ** (n / 2 - d)
    errs = []
    for _ in range(samples):
        D = random_prime(d, rng)
        t = cube_root_of([0, (-a) % P], D)
        # verify t^3 = -aT mod D
        assert mulmod(mulmod(t, t, D), t, D) == [0, (-a) % P]
        cnt = 0
        for U in Us:
            if not U:
                R = []
            else:
                R = mulmod(t, mulmod(U, U, D), D)
            if len(R) == m + 1 and R[-1] == 1:
                cnt += 1
        errs.append(cnt - main)
    rms = (sum(e * e for e in errs) / len(errs)) ** 0.5
    mx = max(abs(e) for e in errs)
    mean = sum(errs) / len(errs)
    print(f"n={n} d={d} d/n={d / n:.3f} main={main:.2f} mean_err={mean:+.2f} rms={rms:.2f} max={mx:.2f} "
          f"sqrt(main)={main ** 0.5:.2f} bound 3^(n/12)={3 ** (n / 12):.2f}")
    sys.stdout.flush()


if __name__ == "__main__":
    rng = random.Random(20261214)
    for n, ds in ((24, (9, 10, 11)), (30, (11, 12, 13)), (36, (13, 14, 15, 16))):
        for d in ds:
            run(n, 1, d, 200, rng)
