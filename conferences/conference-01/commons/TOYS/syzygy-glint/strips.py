"""Anti-triangle of the hook matrix split by strip a = i + j - n, F_3[T], shift 1.

Prints, for each a >= 1: sum_{i+j=n+a} w_i w_j C[i][j] / q^n, and max |C[i][j]| / q^n on the strip,
plus the normalized matrix C[i][j] / q^n for i + j > n.
Usage: python3 -I strips.py N
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np  # noqa: E402
from ladder_f3 import Q as QQ, build  # noqa: E402
from quadrants import divisor_polys  # noqa: E402


def main():
    n = int(sys.argv[1])
    tabs = build(n)
    P = divisor_polys(n, tabs)
    X = P[n].astype(np.int64)
    N = QQ ** n
    idx = np.arange(N, dtype=np.int64)
    c0 = idx % QQ
    perm = idx - c0 + (c0 - 1) % QQ
    C = X.T @ X[perm]
    w = [n / 2 - i for i in range(n + 1)]
    print(f"n = {n}, values divided by q^n = {N}")
    print(" a   strip sum of w_i w_j C   max |C| on strip   (i,j) of max")
    tot = 0.0
    for a in range(1, n + 1):
        s, mx, arg = 0.0, 0.0, None
        for i in range(a, n + 1):
            j = n + a - i
            if j < 0 or j > n:
                continue
            v = int(C[i, j]) / N
            s += w[i] * w[j] * v
            if abs(v) >= mx:
                mx, arg = abs(v), (i, j)
        tot += s
        print(f"{a:2d}   {s:+.5f}                {mx:.5f}             {arg}")
    print(f"Anti_n / q^n = {tot:+.5f}")
    print("C[i][j] / q^n * 1000 for i + j > n (rows i, cols j), blank on the CRT triangle")
    print("     " + "".join(f"{j:7d}" for j in range(1, n + 1)))
    for i in range(1, n + 1):
        row = ""
        for j in range(1, n + 1):
            row += f"{1000 * int(C[i, j]) / N:+7.2f}" if i + j > n else "       "
        print(f"{i:3d}  {row}")


if __name__ == "__main__":
    main()
