"""Hook ladder for twins F = P + 1 over F_3[T].

Monic poly of degree m <-> integer in [0, 3^m): lower coefficients base 3.
For each degree m <= n, a sieve records one prime factor (degree, index) and the cofactor index.
Output per n:
  S_k = sum over monic primes P of degree n of M_k(P+1), k = 0..n-1 (all F, squarefree divisors)
  prediction pi(n) * h_k for the low rungs
  fold check: Lambda(F) = (1 - mu(F)) L(F) on squarefree F
  rough filter (all factors of degree > n/4): N_1, N_2, N_3, A, B, W_2, Pip sum
Usage: python3 -I ladder_f3.py NMAX
"""
import sys
from fractions import Fraction
import numpy as np

Q = 3


def digits(idx, m):
    """Coefficient array (len m+1, monic) for index array idx of degree-m monic polys."""
    idx = np.asarray(idx, dtype=np.int64)
    out = np.empty((idx.size, m + 1), dtype=np.int64)
    x = idx.copy()
    for i in range(m):
        out[:, i] = x % Q
        x //= Q
    out[:, m] = 1
    return out


def to_index(coef):
    m = coef.shape[1] - 1
    idx = np.zeros(coef.shape[0], dtype=np.int64)
    for i in range(m - 1, -1, -1):
        idx = idx * Q + coef[:, i]
    return idx


def build(nmax):
    """pf_deg[m][i], pf_idx[m][i], cof[m][i]: one prime factor and cofactor. pf_deg = m means prime."""
    pf_deg = [None] * (nmax + 1)
    pf_idx = [None] * (nmax + 1)
    cof = [None] * (nmax + 1)
    primes = {}  # degree -> index array
    for m in range(1, nmax + 1):
        size = Q ** m
        pd = np.full(size, m, dtype=np.int16)
        pi_ = np.arange(size, dtype=np.int64)
        cf = np.zeros(size, dtype=np.int64)
        for d in range(m // 2, 0, -1):  # decreasing, so the smallest degree is written last
            e = m - d
            g_idx = np.arange(Q ** e, dtype=np.int64)
            g = digits(g_idx, e)
            for p in primes[d]:
                pc = digits([p], d)[0]
                prod = np.zeros((g.shape[0], m + 1), dtype=np.int64)
                for i, c in enumerate(pc):
                    if c:
                        prod[:, i:i + e + 1] += c * g
                prod %= Q
                t = to_index(prod)
                pd[t] = d
                pi_[t] = p
                cf[t] = g_idx
        pf_deg[m], pf_idx[m], cof[m] = pd, pi_, cf
        primes[m] = np.nonzero(pd == m)[0]
    return pf_deg, pf_idx, cof, primes


def factor(m, i, pf_deg, pf_idx, cof):
    """List of (degree, index) prime factors with multiplicity."""
    out = []
    while m > 0:
        d = int(pf_deg[m][i])
        out.append((d, int(pf_idx[m][i])))
        if d == m:
            break
        i = int(cof[m][i])
        m -= d
    return out


def h_coeffs(primes, kmax):
    """h_k = sum_{deg D <= k} mu(D)/phi(D), exact rationals."""
    g = [Fraction(0)] * (kmax + 1)
    g[0] = Fraction(1)
    for d in range(1, kmax + 1):
        c = Fraction(1, Q ** d - 1)
        for _ in range(len(primes[d])):
            for j in range(kmax, d - 1, -1):
                g[j] -= c * g[j - d]
    h, s = [], Fraction(0)
    for j in range(kmax + 1):
        s += g[j]
        h.append(s)
    return h


def run(n, tabs):
    pf_deg, pf_idx, cof, primes = tabs
    S = [0] * n
    npr = len(primes[n])
    twins = 0
    fold_bad = 0
    nonsf = 0
    N = [0, 0, 0, 0]
    A = B = W2 = PIP = Fraction(0)
    rough_other = 0
    Tw = [Fraction(0)] * n  # sum over squarefree F of mu(F) M_k(F), k < n/2 (twisted low rungs)
    for p in primes[n]:
        p = int(p)
        c0 = p % Q
        f = p - c0 + (c0 + 1) % Q  # F = P + 1
        fac = factor(n, f, pf_deg, pf_idx, cof)
        distinct = sorted(set(fac))
        sf = len(distinct) == len(fac)
        degs = [d for d, _ in distinct]
        # subset-sum polynomial: coefficient of u^j in prod (1 - u^d)
        poly = [0] * (n + 1)
        poly[0] = 1
        for d in degs:
            for j in range(n, d - 1, -1):
                poly[j] -= poly[j - d]
        M, s = [], 0
        for k in range(n):
            s += poly[k]
            M.append(s)
        for k in range(n):
            S[k] += M[k]
        if not sf:
            nonsf += 1
            continue
        mu = (-1) ** len(fac)
        L = sum((Fraction(n, 2) - j) * poly[j] for j in range(n) if 2 * j < n)
        lam = n if len(fac) == 1 else 0
        if lam != (1 - mu) * L:
            fold_bad += 1
        if len(fac) == 1:
            twins += 1
        for k in range(n):
            if 2 * k < n - 1 or (2 * k == n - 1):
                Tw[k] += mu * M[k]
        if all(4 * d > n for d in degs):
            r = len(fac)
            if r <= 3:
                N[r] += 1
            else:
                rough_other += 1
            V = sum(max(Fraction(1) - Fraction(2 * d, n), 0) for d in degs)
            A += 1 - V
            B += mu * (1 - V)
            PIP += mu * (V - Fraction(1, 2))
            if r == 2:
                W2 += 1 - V
    h = h_coeffs(primes, n - 1)
    print(f"=== n = {n}: primes {npr}, twins {twins}, F nonsquarefree {nonsf}")
    print(f"sum_k S_k = {sum(S)}, n * twins = {n * twins}  (difference is from nonsquarefree F)")
    print(f"fold failures on squarefree F: {fold_bad}")
    print(" k    S_k   pi(n)*h_k    S_k/pi(n)      h_k   | twisted sum mu*M_k / pi(n)")
    for k in range(n):
        tw = f"{float(Tw[k]) / npr:+.4f}" if 2 * k <= n - 1 else ""
        print(f"{k:2d} {S[k]:7d} {float(npr * h[k]):10.1f} {S[k] / npr:+10.5f} {float(h[k]):+10.5f} | {tw}")
    sing = float(sum(h))
    print(f"partial sum of h_k to n-1: {sing:.5f}, n*twins/pi(n) = {n * twins / npr:.5f}")
    print(f"rough filter: N_1 {N[1]}, N_2 {N[2]}, N_3 {N[3]}, other {rough_other}")
    print(f"  A = {float(A):.3f}, B = {float(B):.3f}, W_2 = {float(W2):.3f}, (A-B)/2 = {float((A - B) / 2):.3f}")
    print(f"  Pip sum mu(V-1/2) = {float(PIP):.3f}")


def main():
    nmax = int(sys.argv[1])
    tabs = build(nmax)
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    for n in range(nmin, nmax + 1):
        run(n, tabs)


if __name__ == "__main__":
    main()
