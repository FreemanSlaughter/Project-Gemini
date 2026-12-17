"""Audit of the exact Gauss sum table (room note 019).

K = F_3[T]/h, h prime of degree m, q(X) = Tr(c (X^4 + beta X^2)),
G = sum_X psi(q(X)), N = A_{m-1} ... A_0, r = nullity of the polar form.
Claim: G / ((-i sqrt 3)^m chi_K(c)) equals chi_3(2 - tr N) for r = 0,
+- i sqrt 3 for r = 1, and -3 for r = 2.

Usage: verify_weil_trace.py m trials seed
"""
import cmath
import itertools
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from spacing import pmod, pmul, trim
from verify_salie_dual import is_prime

P = 3
OM = cmath.exp(2j * cmath.pi / 3)


def nullity_mod3(rows):
    a = [r[:] for r in rows]
    n = len(a)
    rank = 0
    for col in range(n):
        piv = next((r for r in range(rank, n) if a[r][col] % P), None)
        if piv is None:
            continue
        a[rank], a[piv] = a[piv], a[rank]
        inv = a[rank][col]
        for r in range(n):
            if r != rank and a[r][col] % P:
                f = (a[r][col] * inv) % P
                a[r] = [(x - f * y) % P for x, y in zip(a[r], a[rank])]
        rank += 1
    return n - rank


def main(m, trials, seed):
    rng = random.Random(seed)
    elems = [tuple(c) for c in itertools.product(range(P), repeat=m)]
    zero = (0,) * m
    one = (1,) + (0,) * (m - 1)
    count = {0: 0, 1: 0, 2: 0}
    ok = {0: 0, 1: 0, 2: 0}
    worst = 0.0
    for _ in range(trials):
        while True:
            h = [rng.randrange(P) for _ in range(m)] + [1]
            if is_prime(h, m):
                break

        def mul(x, y):
            r = pmod(pmul(trim(list(x)), trim(list(y))), h)
            return tuple(r + [0] * (m - len(r)))

        def add(x, y, s=1):
            return tuple((i + s * j) % P for i, j in zip(x, y))

        def power(x, n):
            r = one
            while n:
                if n & 1:
                    r = mul(r, x)
                x = mul(x, x)
                n >>= 1
            return r

        def frob(x, i):
            for _ in range(i % m):
                x = mul(x, mul(x, x))
            return x

        def tr(x):
            s = zero
            for i in range(m):
                s = add(s, frob(x, i))
            return s[0]

        nz = [x for x in elems if x != zero]
        c, beta = rng.choice(nz), rng.choice(nz)

        def q(X):
            X2 = mul(X, X)
            return tr(mul(c, add(mul(X2, X2), mul(beta, X2))))

        G = sum(OM ** q(X) for X in elems)
        basis = [tuple(1 if j == i else 0 for j in range(m)) for i in range(m)]
        qb = [q(b) for b in basis]
        B = [[(q(add(basis[i], basis[j])) - qb[i] - qb[j]) % P for j in range(m)]
             for i in range(m)]
        r = nullity_mod3(B)
        cs = [frob(c, i) for i in range(m)]
        bs = [frob(beta, i) for i in range(m)]
        norm = one
        for x in cs:
            norm = mul(norm, x)
        chi_c = 1 if norm[0] == 1 else -1
        N = ((one, zero), (zero, one))
        for i in range(m):
            ratio = mul(cs[(i - 1) % m], power(cs[i], 3 ** m - 2))
            A = ((bs[i], add(zero, ratio, 2)), (one, zero))
            N = tuple(
                tuple(add(mul(A[a][0], N[0][s]), mul(A[a][1], N[1][s])) for s in range(2))
                for a in range(2))
        t = add(N[0][0], N[1][1])
        val = G / ((-1j * 3 ** 0.5) ** m * chi_c)
        count[r] += 1
        if r == 0:
            x = (2 - t[0]) % P
            pred = {1: 1, 2: -1}.get(x)
            good = pred is not None and abs(val - pred) < 1e-9
        elif r == 1:
            good = abs(val.real) < 1e-9 and abs(abs(val.imag) - 3 ** 0.5) < 1e-9
        else:
            good = abs(val + 3) < 1e-9
        if good:
            ok[r] += 1
        else:
            worst = max(worst, abs(val))
    print(f"m={m} trials={trials} by nullity r: count={count} agree={ok}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
