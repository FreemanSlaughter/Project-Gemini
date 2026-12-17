"""|W_mu| on the sparse frequency set {theta U^2}.

nu(z) = sum_{z_D = z} mu(D) on m = d - 2 digits. Frequencies theta U^2 with
0 != theta, deg theta < d - 2u, 0 != U, deg U < u. Compares sup and mean
square on the sparse set with all frequencies.

Usage: wmu_sparse.py d u [a]
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pdivmod, pgcd, pmod, pmul, trim
from signed_spacing import nullity_frob_minus_one

P = 3


def main(d, u, a):
    m = d - 2
    r = d - 2 * u
    c = trim([0, (-a) % P])
    nu = np.zeros((3,) * m, dtype=np.float64)
    nsq = 0
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        nsq += 1
        cols = []
        rr = [1]
        for _ in range(d):
            cols.append(rr)
            rr = pmod([0, 0, 0] + rr, D)
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        t = cube_root(c, D, cols)
        q, _ = pdivmod([0] * (d + 2) + t, D)
        q = q + [0] * (d + 2 - len(q))
        nu[tuple(q[::-1][:m])] += mu
    W = np.abs(np.fft.fftn(nu))
    N = nsq
    vals = []
    distinct = {}
    for th in itertools.product(range(P), repeat=r):
        th = trim(list(th))
        if not th:
            continue
        for U in itertools.product(range(P), repeat=u):
            U = trim(list(U))
            if not U:
                continue
            f = pmul(th, pmul(U, U))
            assert len(f) <= m
            key = tuple(f + [0] * (m - len(f)))
            w = W[key]
            vals.append(w)
            distinct[key] = w
    vals = np.array(vals)
    dv = np.array(list(distinct.values()))
    print(f"d={d} u={u} r={r} a={a} N={N} sqrt(N)={N ** 0.5:.1f}")
    print(f"  all f: max={W.max():.1f} ({W.max() / N ** 0.5:.2f} sqrtN) "
          f"mean|W|^2/N={(W ** 2).mean() / N:.3f}")
    print(f"  sparse pairs={vals.size} distinct f={dv.size}: "
          f"max={vals.max():.1f} ({vals.max() / N ** 0.5:.2f} sqrtN) "
          f"mean|W|^2/N over pairs={(vals ** 2).mean() / N:.3f} "
          f"over distinct={(dv ** 2).mean() / N:.3f} "
          f"mean|W|/sqrtN over pairs={vals.mean() / N ** 0.5:.3f}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]),
         int(sys.argv[3]) if len(sys.argv) > 3 else 1)
