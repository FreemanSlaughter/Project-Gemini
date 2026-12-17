"""Test the cubic law (Round 4 Island 2 note 037) at prime degree m >= 1.

K = F_3[t]/h0 of degree m, K_s its extension of degree s.
G_s = sum_{X in K_s} psi(Tr_{K_s/F_3}(c (X^4 + beta X^2) - d X)), c, beta, d in K.
k = (-i sqrt 3)^m chi_K(c), A = G_1/k, D = psi(Tr_{K/F_3}(c beta^2)).
Claim: G_s / k^s = -(r1^s + r2^s + r3^s), r_i the roots of
X^3 + A X^2 - D conj(A) X - D, and every r_i has order dividing 36.

Usage: verify_cubic_law.py m smax trials seed   (needs 3^(m*smax) small)
"""
import cmath
import itertools
import random
import sys

import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from spacing import pmod, pmul, trim
from verify_salie_dual import is_prime

P = 3
OM = cmath.exp(2j * cmath.pi / 3)


def rand_prime(deg, rng):
    while True:
        M = [rng.randrange(P) for _ in range(deg)] + [1]
        if is_prime(M, deg):
            return M


class Field:
    def __init__(self, H):
        self.H = H
        self.n = n = len(H) - 1
        # power sums p_k = Tr(T^k), k < n, by Newton's identities
        p = [n % P]
        for k in range(1, n):
            v = -k * H[n - k]
            for j in range(1, k):
                v -= H[n - j] * p[k - j]
            p.append(v % P)
        self.p = p
        self.zero = (0,) * n
        self.one = (1,) + (0,) * (n - 1)

    def mul(self, x, y):
        r = pmod(pmul(trim(list(x)), trim(list(y))), self.H)
        return tuple(r + [0] * (self.n - len(r)))

    def add(self, x, y, s=1):
        return tuple((i + s * j) % P for i, j in zip(x, y))

    def tr(self, x):
        return sum(a * b for a, b in zip(x, self.p)) % P

    def elems(self):
        return (tuple(c) for c in itertools.product(range(P), repeat=self.n))

    def power(self, x, e):
        r = self.one
        while e:
            if e & 1:
                r = self.mul(r, x)
            x = self.mul(x, x)
            e >>= 1
        return r

    def gsum(self, c, beta, d):
        tot = 0
        for X in self.elems():
            X2 = self.mul(X, X)
            y = self.add(self.mul(c, self.add(self.mul(X2, X2), self.mul(beta, X2))),
                         self.mul(d, X), 2)
            tot += OM ** self.tr(y)
        return tot


def evalpoly(F, coeffs, rho):
    acc = F.zero
    for a in reversed(coeffs):
        acc = F.add(F.mul(acc, rho), tuple([a] + [0] * (F.n - 1)))
    return acc


def main(m, smax, trials, seed):
    rng = random.Random(seed)
    worst = {s: 0.0 for s in range(2, smax + 1)}
    worst_order = 0.0
    big = 0.0
    done = 0
    for _ in range(trials):
        h0 = rand_prime(m, rng)
        K = Field(h0)
        nz = [x for x in K.elems() if x != K.zero]
        c = rng.choice(nz)
        beta = rng.choice(list(K.elems()))
        d = rng.choice(list(K.elems()))
        chi = 1 if K.power(c, (3 ** m - 1) // 2) == K.one else -1
        k = (-1j * 3 ** 0.5) ** m * chi
        A = K.gsum(c, beta, d) / k
        D = OM ** K.tr(K.mul(c, K.mul(beta, beta)))
        roots = np.roots([1, A, -D * A.conjugate(), -D])
        worst_order = max(worst_order, max(abs(r ** 36 - 1) for r in roots))
        for s in range(2, smax + 1):
            Ks = Field(rand_prime(m * s, rng))
            rho = next(x for x in Ks.elems() if evalpoly(Ks, h0, x) == Ks.zero)
            cs, bs, ds = (evalpoly(Ks, list(v), rho) for v in (c, beta, d))
            val = Ks.gsum(cs, bs, ds) / k ** s
            pred = -sum(r ** s for r in roots)
            worst[s] = max(worst[s], abs(val - pred))
            big = max(big, abs(val))
        done += 1
    print(f"m={m} trials={done} max |root^36 - 1|={worst_order:.2e} "
          f"max abs normalized G_s={big:.3f}")
    for s in range(2, smax + 1):
        print(f"  s={s}: max abs (G_s/k^s + power sum)={worst[s]:.2e}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:5]))
