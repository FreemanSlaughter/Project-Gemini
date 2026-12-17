"""Test the period-36 prediction (room note 030) with m = 1.

For c, beta, d in F_3, c != 0, and K_s = F_{3^s}:
  G_s = sum_{X in K_s} psi(Tr(c (X^4 + beta X^2) - d X)),
  a_s = G_s / ((-i sqrt 3)^s chi_3(c)^s).
Claim: a_s is periodic in s with period dividing 36, and a_36 = -3.
G_s is computed exactly by diagonalizing the quadratic function over F_3.

Usage: verify_period36.py smax seed
"""
import cmath
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from signed_spacing import nullity_frob_minus_one
from spacing import pgcd, pmod, trim

P = 3
OM = cmath.exp(2j * cmath.pi / 3)


def field(s, rng):
    """Return tau[k] = Tr(T^k) for 0 <= k <= 4s in F_3[T]/h, h prime of degree s."""
    while True:
        h = [rng.randrange(P) for _ in range(s)] + [1]
        der = trim([(i * x) % P for i, x in enumerate(h)][1:])
        if not der or len(pgcd(h, der)) > 1:
            continue
        cols = []
        r = [1]
        for _ in range(s):
            cols.append(r + [0] * (s - len(r)))
            r = pmod([0, 0, 0] + r, h)
        if nullity_frob_minus_one([trim(c[:]) for c in cols], s) == 1:
            break

    def frob(y):
        out = [0] * s
        for i, yi in enumerate(y):
            if yi:
                ci = cols[i]
                for j in range(s):
                    out[j] = (out[j] + yi * ci[j]) % P
        return out

    tbasis = []
    for i in range(s):
        y = [1 if j == i else 0 for j in range(s)]
        acc = [0] * s
        for _ in range(s):
            acc = [(p + q) % P for p, q in zip(acc, y)]
            y = frob(y)
        assert not any(acc[1:])
        tbasis.append(acc[0])
    tau = []
    r = [1]
    for _ in range(4 * s + 1):
        rr = r + [0] * (s - len(r))
        tau.append(sum(x * t for x, t in zip(rr, tbasis)) % P)
        r = pmod([0] + r, h)
    return tau


def gauss(A, l):
    """sum over x in F_3^n of psi(x^T A x + l.x), A symmetric mod 3."""
    n = len(A)
    A = [row[:] for row in A]
    l = l[:]
    total = 1
    for k in range(n):
        if A[k][k] % P == 0:
            j = next((j for j in range(k + 1, n) if A[j][j] % P), None)
            if j is not None:
                A[k], A[j] = A[j], A[k]
                for row in A:
                    row[k], row[j] = row[j], row[k]
                l[k], l[j] = l[j], l[k]
            else:
                j = next((j for j in range(k + 1, n) if A[k][j] % P), None)
                if j is None:
                    total *= 3 if l[k] % P == 0 else 0
                    continue
                # x_j -> x_j + x_k : add row/col j to row/col k
                for c in range(n):
                    A[k][c] = (A[k][c] + A[j][c]) % P
                for row in A:
                    row[k] = (row[k] + row[j]) % P
                l[k] = (l[k] + l[j]) % P
        a = A[k][k] % P
        total *= sum(OM ** ((a * y * y + l[k] * y) % P) for y in range(P))
        inv = a
        for j in range(k + 1, n):
            f = (A[j][k] * inv) % P
            if f:
                for c in range(n):
                    A[j][c] = (A[j][c] - f * A[k][c]) % P
                for row in A:
                    row[j] = (row[j] - f * row[k]) % P
                l[j] = (l[j] - f * l[k]) % P
    return total


def main(smax, seed):
    rng = random.Random(seed)
    triples = [(c, b, d) for c in (1, 2) for b in range(3) for d in range(3)]
    seq = {t: {} for t in triples}
    for s in range(1, smax + 1):
        tau = field(s, rng)
        for (c, beta, d) in triples:
            B = [[(c * (tau[3 * i + j] + tau[i + 3 * j]) + 2 * c * beta * tau[i + j]) % P
                  for j in range(s)] for i in range(s)]
            A = [[(2 * x) % P for x in row] for row in B]
            l = [(-d * tau[i]) % P for i in range(s)]
            G = gauss(A, l)
            chi = 1 if c == 1 else -1
            seq[(c, beta, d)][s] = G / ((-1j * 3 ** 0.5) ** s * chi ** s)
    bad36 = 0
    for t in triples:
        a = seq[t]
        per = next((p for p in range(1, smax) if all(
            abs(a[s] - a[s + p]) < 1e-6 * max(1, abs(a[s])) for s in range(1, smax - p + 1))), None)
        a36 = a.get(36)
        if per is None or 36 % per:
            bad36 += 1
        print(f"c={t[0]} beta={t[1]} d={t[2]} period={per} "
              f"a_36={a36.real:+.3f}{a36.imag:+.3f}i" if a36 is not None
              else f"c={t[0]} beta={t[1]} d={t[2]} period={per}")
    print(f"smax={smax} triples={len(triples)} period not dividing 36: {bad36}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]))
