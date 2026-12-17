"""Audit of the two-by-two transport law for the polar determinant.

Field K = F_3[T]/h, h prime of degree m. q(X) = Tr(c (X^4 + beta X^2)).
B(X, Y) = q(X + Y) - q(X) - q(Y) on the basis 1, T, ..., T^{m-1}.
Claim: det B = Norm(c) * (2 - tr(A_{m-1} ... A_0)) in F_3, with
A_i = [[beta_i, -c_{i-1}/c_i], [1, 0]], y_i = y^(3^i), indices mod m.
Tallies agreement of det B and (-1)^m det B with both product orders.

Usage: verify_transport.py m trials seed
"""
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from spacing import pmod, pmul, trim
from verify_salie_dual import is_prime

P = 3


def det_mod3(rows):
    a = [r[:] for r in rows]
    n = len(a)
    det = 1
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] % P), None)
        if piv is None:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det = (det * a[col][col]) % P
        inv = a[col][col]  # self-inverse mod 3
        for r in range(col + 1, n):
            f = (a[r][col] * inv) % P
            if f:
                a[r] = [(x - f * y) % P for x, y in zip(a[r], a[col])]
    return det % P


def main(m, trials, seed):
    rng = random.Random(seed)
    names = ["detB vs fwd", "detB vs rev", "(-1)^m detB vs fwd", "(-1)^m detB vs rev"]
    agree = [0, 0, 0, 0]
    hist = {0: 0, 1: 0, 2: 0}
    for _ in range(trials):
        while True:
            h = [rng.randrange(P) for _ in range(m)] + [1]
            if is_prime(h, m):
                break
        zero = (0,) * m
        one = (1,) + (0,) * (m - 1)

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
            assert all(v == 0 for v in s[1:])
            return s[0]

        def rand_unit():
            while True:
                x = tuple(rng.randrange(P) for _ in range(m))
                if x != zero:
                    return x

        c, beta = rand_unit(), rand_unit()

        def q(X):
            X2 = mul(X, X)
            return tr(mul(c, add(mul(X2, X2), mul(beta, X2))))

        basis = [tuple(1 if j == i else 0 for j in range(m)) for i in range(m)]
        qb = [q(b) for b in basis]
        B = [[(q(add(basis[i], basis[j])) - qb[i] - qb[j]) % P for j in range(m)]
             for i in range(m)]
        dB = det_mod3(B)
        hist[dB] += 1
        cs = [frob(c, i) for i in range(m)]
        bs = [frob(beta, i) for i in range(m)]
        norm = one
        for x in cs:
            norm = mul(norm, x)
        assert all(v == 0 for v in norm[1:])
        mats = []
        for i in range(m):
            ratio = mul(cs[(i - 1) % m], power(cs[i], 3 ** m - 2))
            mats.append(((bs[i], add(zero, ratio, 2)), (one, zero)))

        def mm(X, Y):
            return tuple(
                tuple(add(mul(X[r][0], Y[0][s]), mul(X[r][1], Y[1][s])) for s in range(2))
                for r in range(2))

        ident = ((one, zero), (zero, one))
        fwd = ident
        for i in range(m):          # A_{m-1} ... A_0
            fwd = mm(mats[i], fwd)
        rev = ident
        for i in range(m):          # A_0 ... A_{m-1}
            rev = mm(rev, mats[i])
        preds = []
        for Mx in (fwd, rev):
            t = add(Mx[0][0], Mx[1][1])
            val = mul(norm, add((2,) + (0,) * (m - 1), t, 2))
            preds.append(val)
        sgn = 1 if m % 2 == 0 else 2
        cands = [dB, dB, (sgn * dB) % P, (sgn * dB) % P]
        for k in range(4):
            pv = preds[k % 2]
            if all(v == 0 for v in pv[1:]) and pv[0] == cands[k]:
                agree[k] += 1
    print(f"m={m} trials={trials} detB histogram={hist}")
    for k in range(4):
        print(f"  {names[k]}: {agree[k]} of {trials}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
