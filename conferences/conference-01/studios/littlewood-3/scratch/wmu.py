"""Fourier transform of the Moebius-signed bucket measure.

nu(z) = sum_{z_D = z} mu(D) on strings z of m = d - 2 digits.
W_mu(f) = sum_z nu(z) omega^{<f, z>} for f in (Z/3)^m, f_i the coefficient
of T^i of the frequency polynomial. Reports sup, second and fourth moments,
split by the degree of the frequency.

Usage: wmu.py d [a]
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pdivmod, pgcd, pmod, trim
from signed_spacing import nullity_frob_minus_one

P = 3


def main(d, a):
    m = d - 2
    c = trim([0, (-a) % P])
    nu = np.zeros((3,) * m, dtype=np.float64)
    cnt = np.zeros((3,) * m, dtype=np.float64)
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
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        t = cube_root(c, D, cols)
        q, _ = pdivmod([0] * (d + 2) + t, D)
        q = q + [0] * (d + 2 - len(q))
        digits = tuple(q[::-1][:m])
        nu[digits] += mu
        cnt[digits] += 1
    W = np.abs(np.fft.fftn(nu))
    Wraw = np.abs(np.fft.fftn(cnt))
    N = nsq
    print(f"d={d} m={m} N={N} sqrt(N)={N ** 0.5:.1f}")
    print(f"  W_mu(0)={W[(0,) * m]:.1f}  W_raw(0)={Wraw[(0,) * m]:.1f}")
    print(f"  all f: max|W_mu|={W.max():.1f} ({W.max() / N ** 0.5:.2f} sqrtN) "
          f"mean|W|^2/N={(W ** 2).mean() / N:.3f} "
          f"mean|W|^4/N^2={(W ** 4).mean() / N ** 2:.3f}")
    Wr = Wraw.copy()
    Wr[(0,) * m] = 0
    print(f"  raw, f != 0: max|W_raw|={Wr.max():.1f} ({Wr.max() / N ** 0.5:.2f} sqrtN) "
          f"mean|W|^4/N^2={(Wr ** 4).sum() / (3 ** m - 1) / N ** 2:.3f}")
    # split by degree of the frequency: degree j means f_j != 0, f_i = 0 for i > j
    for j in range(m):
        idx = [slice(None)] * j + [slice(1, 3)] + [0] * (m - j - 1)
        sub = W[tuple(idx)]
        print(f"  deg f={j}: count={sub.size} max={sub.max():.1f} ({sub.max() / N ** 0.5:.2f} sqrtN) "
              f"mean|W|^2/N={(sub ** 2).mean() / N:.3f} mean|W|^4/N^2={(sub ** 4).mean() / N ** 2:.3f}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
