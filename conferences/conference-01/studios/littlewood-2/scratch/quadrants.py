"""Divisor-degree hook matrix and the four quadrants for twins F, F-1 over F_3[T]. No squarefree restriction.

p_F[i] = sum_{D | F, deg D = i} mu(D).  C[i][j] = sum_F p_F[i] p_{F-1}[j], F monic of degree n.
Lambda(F) = sum_i (n/2 - i) p_F[i] = L(F) - Lstar(F), L uses i < n/2, Lstar(F) = sum_{i > n/2} (i - n/2) p_F[i].
S_00 = sum L L, S_10 = sum Lstar(F) L(F-1), S_01 = sum L(F) Lstar(F-1), S_11 = sum Lstar Lstar.
CRT: for i + j <= n, C[i][j] = q^(n-i-j) c(i,j), c = coefficients of prod_P (1 - u^deg P - v^deg P).
Usage: python3 -I quadrants.py NMAX NMIN
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from ladder_f3 import Q as QQ, build, h_coeffs  # noqa: E402


def divisor_polys(nmax, tabs):
    pf_deg, pf_idx, cof, primes = tabs
    P = [None] * (nmax + 1)
    for m in range(1, nmax + 1):
        size = QQ ** m
        X = np.zeros((size, m + 1), dtype=np.int32)
        pd = pf_deg[m]
        pr = np.nonzero(pd == m)[0]
        X[pr, 0] = 1
        X[pr, m] = -1
        for d in range(1, m // 2 + 1):
            idx = np.nonzero(pd == d)[0]
            if idx.size == 0:
                continue
            c = cof[m][idx]
            base = P[m - d][c]
            rep = (pf_deg[m - d][c] == d) & (pf_idx[m - d][c] == pf_idx[m][idx])
            out = np.zeros((idx.size, m + 1), dtype=np.int32)
            out[:, : m - d + 1] = base
            shifted = np.zeros_like(out)
            shifted[:, d:] = base
            shifted[rep] = 0
            X[idx] = out - shifted
        P[m] = X
    return P


def crt_coeffs(primes, n):
    c = np.zeros((n + 1, n + 1), dtype=object)
    c[0, 0] = 1
    for d in range(1, n + 1):
        for _ in range(len(primes[d])):
            new = c.copy()
            new[d:, :] -= c[:-d, :]
            new[:, d:] -= c[:, :-d]
            c = new
    return c


def run(n, tabs, P):
    pf_deg, _, _, primes = tabs
    X = P[n].astype(np.int64)
    N = QQ ** n
    idx = np.arange(N, dtype=np.int64)
    c0 = idx % QQ
    perm = idx - c0 + (c0 - 1) % QQ  # index of F - 1
    Y = X[perm]
    C = X.T @ Y
    w2 = np.array([n - 2 * i for i in range(n + 1)], dtype=np.int64)  # 2 * (n/2 - i)
    lam2 = X @ w2
    total4 = int(lam2 @ lam2[perm])
    prime = pf_deg[n] == n
    twins = int(np.count_nonzero(prime & prime[perm]))
    lo = [i for i in range(n + 1) if 2 * i < n]
    hi = [i for i in range(n + 1) if 2 * i > n]

    def quad(rows, cols, cond=None):
        s = 0
        for i in rows:
            for j in cols:
                if cond is None or cond(i, j):
                    s += abs(int(w2[i])) * abs(int(w2[j])) * int(C[i, j])
        return Fraction(s, 4)

    S00 = quad(lo, lo)
    S10 = quad(hi, lo)
    S01 = quad(lo, hi)
    S11 = quad(hi, hi)
    S10_tri = quad(hi, lo, lambda i, j: i + j <= n)
    S01_tri = quad(lo, hi, lambda i, j: i + j <= n)
    # CRT check on the triangle i + j <= n (only small d matter up to n)
    c = crt_coeffs(primes, n)
    bad = 0
    for i in range(n + 1):
        for j in range(n + 1 - i):
            if int(C[i, j]) != QQ ** (n - i - j) * int(c[i, j]):
                bad += 1
    h = h_coeffs(primes, n - 1)
    sing = float(sum(h))
    f = lambda x: f"{float(x) / N:+.5f}"
    print(f"=== n = {n}: twins {twins}, n^2 twins / q^n = {n * n * twins / N:.5f}, S = {sing:.5f}")
    print(f"  sum Lambda Lambda / q^n = {total4 / 4 / N:.5f}  (prime powers included)")
    print(f"  CRT mismatches on triangle i + j <= n: {bad}")
    print(f"  S_00 {f(S00)}   S_10 {f(S10)}   S_01 {f(S01)}   S_11 {f(S11)}")
    print(f"  S_00 - S_10 - S_01 + S_11 = {f(S00 - S10 - S01 + S11)}")
    print(f"  S_10 split: triangle (deg D >= deg B) {f(S10_tri)}, anti-triangle {f(S10 - S10_tri)}")
    print(f"  S_01 split: triangle {f(S01_tri)}, anti-triangle {f(S01 - S01_tri)}")
    tri = sum(Fraction(int(w2[i]) * int(w2[j]) * int(C[i, j]), 4) for i in range(n + 1) for j in range(n + 1 - i))
    print(f"  whole triangle i + j <= n: {f(tri)}, whole anti-triangle: {f(Fraction(total4, 4) - tri)}")


def main():
    nmax = int(sys.argv[1])
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    tabs = build(nmax)
    P = divisor_polys(nmax, tabs)
    for n in range(nmin, nmax + 1):
        run(n, tabs, P)


if __name__ == "__main__":
    main()
