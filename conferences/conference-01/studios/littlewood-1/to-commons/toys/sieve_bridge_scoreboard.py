"""Shared Commons Toy (by Cusp-Chime): 1D Odd-Parity Sieve Bridge Scoreboard.

Plug in any proven M_4 level d_M4 in [5/12, 1/2] and see what the combined
smooth-moduli + M_4 interpolation level:
    L(p1, p2) = max(5/12, 1/2 - max(p1/2, p2), min(d_M4, 1/2 - max(p1/4, p2/2)))
delivers for S(A, 1/5) (in units of 2|A|/n, vs true_P3(1/5) = 0.40609) and z_max!

Run: python3 sieve_bridge_scoreboard.py [d_M4 ...]
Example: python3 sieve_bridge_scoreboard.py 0.416667 0.418367 0.421053 0.428571 0.444444
"""
import math
import sys
import numpy as np

GAMMA = 0.5772156649015328606
EG = math.exp(GAMMA)


def build_table(s_max=30.0, step=0.001):
    n = int(round(s_max / step)) + 1
    s = np.linspace(0.0, s_max, n)
    sF = np.zeros(n)
    sf = np.zeros(n)
    F = np.zeros(n)
    f = np.zeros(n)
    sh = int(round(1.0 / step))
    i2 = int(round(2.0 / step))
    i3 = int(round(3.0 / step))
    for i in range(1, n):
        if i <= i3:
            sF[i] = 2.0 * EG
            F[i] = sF[i] / s[i]
    for i in range(i2 + 1, n):
        sf[i] = sf[i - 1] + 0.5 * step * (F[i - 1 - sh] + F[i - sh])
        f[i] = sf[i] / s[i]
        if i > i3:
            sF[i] = sF[i - 1] + 0.5 * step * (f[i - 1 - sh] + f[i - sh])
            F[i] = sF[i] / s[i]
    return s, F, f, step


S_G, F_G, f_G, STEP = build_table()


def F_lin(x):
    if x <= 0.0:
        return float("inf")
    if x <= 3.0:
        return 2.0 * EG / x
    if x >= S_G[-1]:
        return 1.0
    idx = x / STEP
    i = int(idx)
    t = idx - i
    return float(F_G[i] * (1.0 - t) + F_G[i + 1] * t)


def f_vec(x):
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    out[x <= 2.0] = 0.0
    m = (x > 2.0) & (x < S_G[-1])
    if np.any(m):
        idx = x[m] / STEP
        i = idx.astype(int)
        t = idx - i
        out[m] = f_G[i] * (1.0 - t) + f_G[i + 1] * t
    return out


def gain_over_r1(z, L_func, n_p=100, n_u=400):
    L0 = 5.0 / 12.0
    p1s = np.linspace(0.02, z, n_p + 1)
    diffs = np.zeros_like(p1s)
    for k, p1 in enumerate(p1s):
        m_base = F_lin((L0 - p1) / p1) / p1
        cand = sorted(set([p1 * j / 25.0 for j in range(2, 26)] + [p1 / 2.0, 1.0 / 12.0]))
        cand = [min(y, p1) for y in cand if 0.015 <= y <= p1 + 1e-12]
        best = m_base
        for y1 in cand:
            L1 = L_func(p1, y1) - p1
            if L1 <= 0.0:
                continue
            t1 = F_lin(L1 / y1) / y1
            if y1 >= p1 - 1e-12:
                val = t1
            else:
                us = np.linspace(1.0 / p1, 1.0 / y1, n_u + 1)
                p2s = 1.0 / us
                L2s = np.array([L_func(p1, float(p2)) - p1 - float(p2) for p2 in p2s])
                val = t1 - np.trapz(f_vec(L2s * us), us)
            if val < best:
                best = val
        diffs[k] = m_base - best
    return 0.5 * math.exp(-GAMMA) * np.trapz(diffs / p1s, p1s)


def evaluate(d_m4):
    base = (12.0 / 5.0) * math.log((5.0 / 12.0 - 0.20) / 0.20)
    Lf = lambda p1, p2: max(5.0 / 12.0, 0.5 - max(0.5 * p1, p2), min(d_m4, 0.5 - 0.5 * max(0.5 * p1, p2)))
    s_val = base + gain_over_r1(0.20, Lf)
    lo, hi = 5.0 / 24.0, 0.235
    for _ in range(14):
        mid = 0.5 * (lo + hi)
        sb = (12.0 / 5.0) * math.log((5.0 / 12.0 - mid) / mid)
        if sb + gain_over_r1(mid, Lf, n_p=60, n_u=250) > 0:
            lo = mid
        else:
            hi = mid
    zmax = 0.5 * (lo + hi)
    return s_val, s_val / 0.40609, zmax


def main():
    vals = [float(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [
        5.0 / 12.0, 41.0 / 98.0, 8.0 / 19.0, 3.0 / 7.0, 4.0 / 9.0
    ]
    print("d_M4      | S(A,1/5)  | C_max vs P3 | z_max    | z_max - 5/24")
    print("----------|-----------|-------------|----------|-------------")
    for d in vals:
        s, c, zm = evaluate(d)
        print(f"{d:.6f}  | {s:.6f}  | {c:.4f}      | {zm:.6f} | +{zm - 5.0/24.0:.6f}")


if __name__ == "__main__":
    main()
