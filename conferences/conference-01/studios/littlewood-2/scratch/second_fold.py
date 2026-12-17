"""Second fold on the switched side, F_3[T].

Population: rough pairs F = Q E (both prime, deg Q in (n/4, n/2], squarefree), weight 2 deg Q / n.
G = F - 1. For squarefree G: Lambda(G) = L(G) - mu(G) L(G).
  U = sum w L(G) / n,  T = sum w mu(G) L(G) / n,  W_2 = U - T on squarefree G.
Cut version: Lambda(G) = (1 - mu(G)) L_y(G) + Win_y(G).
Usage: python3 -I second_fold.py NMAX NMIN
"""
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from ladder_f3 import Q as QQ, build, factor, h_coeffs  # noqa: E402


def run(n, tabs):
    pf_deg, pf_idx, cof, primes = tabs
    pd = pf_deg[n].astype(np.int64)
    cand = np.nonzero((4 * pd > n) & (pd < n))[0]
    Wpairs = U = T = W2 = Fraction(0)
    nonsf_w = Fraction(0)
    npairs = 0
    ys = [y for y in (n // 2 - 1, n // 2 - 2, n // 2 - 3) if y >= 0]
    Uy = {y: Fraction(0) for y in ys}
    Ty = {y: Fraction(0) for y in ys}
    Wy = {y: Fraction(0) for y in ys}
    for f in cand:
        f = int(f)
        d = int(pd[f])
        c = int(cof[n][f])
        if int(pf_deg[n - d][c]) != n - d:
            continue  # cofactor not prime
        if 2 * d == n and int(pf_idx[n][f]) == c:
            continue  # square
        npairs += 1
        w = Fraction(2 * d, n)
        Wpairs += w
        c0 = f % QQ
        g = f - c0 + (c0 - 1) % QQ
        fac = factor(n, g, pf_deg, pf_idx, cof)
        distinct = sorted(set(fac))
        if len(distinct) != len(fac):
            nonsf_w += w
            continue
        degs = [dd for dd, _ in distinct]
        poly = [0] * (n + 1)
        poly[0] = 1
        for dd in degs:
            for j in range(n, dd - 1, -1):
                poly[j] -= poly[j - dd]
        mu = (-1) ** len(fac)
        M, s = [], 0
        for k in range(n):
            s += poly[k]
            M.append(s)
        L = sum((Fraction(n, 2) - j) * poly[j] for j in range(n) if 2 * j < n)
        U += w * L / n
        T += w * mu * L / n
        if len(fac) == 1:
            W2 += w
        for y in ys:
            Ly = sum(M[: y + 1])
            win = sum(M[y + 1: n - 1 - y])  # middle rungs y < k < n-1-y
            assert (n if len(fac) == 1 else 0) == (1 - mu) * Ly + win
            Uy[y] += w * Ly / n
            Ty[y] += w * mu * Ly / n
            Wy[y] += w * win / n
    h = h_coeffs(primes, n - 1)
    sing = float(sum(h))
    pred = float(Wpairs) * sing / n
    print(f"=== n = {n}: rough pairs {npairs}, weight {float(Wpairs):.1f}, nonsquarefree-G weight {float(nonsf_w):.1f}")
    print(f"  W_2 = {float(W2):.1f}   U = {float(U):.2f}   T = {float(T):.2f}   U - T = {float(U - T):.2f}")
    print(f"  prediction U ~ weight * S / n = {pred:.2f}   (S = {sing:.4f})   T / U = {float(T / U):+.4f}")
    for y in ys:
        print(f"  cut y = {y}: U_y = {float(Uy[y]):.2f}, T_y = {float(Ty[y]):.2f}, window = {float(Wy[y]):.2f},"
              f" U_y - T_y + window = {float(Uy[y] - Ty[y] + Wy[y]):.2f}")


def main():
    nmax = int(sys.argv[1])
    nmin = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    tabs = build(nmax)
    for n in range(nmin, nmax + 1):
        run(n, tabs)


if __name__ == "__main__":
    main()
