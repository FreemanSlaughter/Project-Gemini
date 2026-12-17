"""Fast high-precision check of:
1. Exact unconditional 1D sieve bound S(A, 1/5) under Round 1 (5/12) + Photon 016 (M_2).
2. Conditional M_4 + Photon 016 (L = max(5/12, 1/2 - max(p1/4, p2/2))) and M_6 + 016!
   Checks whether M_4 + 016 ALONE crosses the Round 1 prime threshold true_P3(1/5) = 0.40609!
"""
import math
import numpy as np
from smooth_sieve_gain import F_lin, f_vec, f_lin, GAMMA


def upper_bound_Ap_exact(p1, L_func, n_u=800):
    # Fine grid of y1 in [0.01, p1] (including key kinks p1/2, 1/12, etc.)
    cand = sorted(set(
        [p1 * k / 40.0 for k in range(2, 41)]
        + [0.01, 0.015, p1 / 2.0, 1.0 / 12.0]
    ))
    cand = [y for y in cand if 0.008 <= y <= p1 + 1e-12]
    best = float("inf")
    for y1 in cand:
        y1 = min(y1, p1)
        L1 = L_func(p1, y1) - p1
        if L1 <= 0.0:
            continue
        term1 = F_lin(L1 / y1) / y1
        if y1 >= p1 - 1e-12:
            val = term1
        else:
            us = np.linspace(1.0 / p1, 1.0 / y1, n_u + 1)
            p2s = 1.0 / us
            L2s = np.array([L_func(p1, float(p2)) - p1 - float(p2) for p2 in p2s])
            val = term1 - np.trapz(f_vec(L2s * us), us)
        if val < best:
            best = val
    return best


def lower_bound_SA_exact(z, L_func, y0=0.01, n_u=250):
    L0 = L_func(y0, y0)
    term0 = f_lin(L0 / y0) / y0
    us = np.linspace(1.0 / z, 1.0 / y0, n_u + 1)
    p1s = 1.0 / us
    Ms = np.array([upper_bound_Ap_exact(float(p1), L_func, n_u=500) for p1 in p1s])
    sub = np.trapz(p1s * Ms, us)
    return 0.5 * math.exp(-GAMMA) * (term0 - sub)


def main():
    L_r1 = lambda p1, p2: 5.0 / 12.0
    L_016_m2 = lambda p1, p2: max(5.0 / 12.0, 0.5 - max(0.5 * p1, p2))
    L_016_m4 = lambda p1, p2: max(5.0 / 12.0, 0.5 - 0.5 * max(0.5 * p1, p2))
    L_016_m6 = lambda p1, p2: max(5.0 / 12.0, 0.5 - (1.0 / 3.0) * max(0.5 * p1, p2))
    L_016_m4_pure = lambda p1, p2: 0.5 - 0.5 * max(0.5 * p1, p2)
    L_half = lambda p1, p2: 0.5

    configs = [
        ("Round 1 only (L = 5/12, exact=0.19210)", L_r1),
        ("UNCONDITIONAL: R1 + 016 (M_2, d+u<1/2)", L_016_m2),
        ("HYBRID: 016 + Gaussian M_4 (d+u/2<1/2)", L_016_m4),
        ("HYBRID: 016 + M_4 pure (no 5/12)", L_016_m4_pure),
        ("HYBRID: 016 + Gaussian M_6 (d+u/3<1/2)", L_016_m6),
        ("Full L = 1/2 (exact=0.81093)", L_half),
    ]

    print("Target true_P3(1/5) = 0.40609 (units of 2|A|/n)")
    for name, Lf in configs:
        v = lower_bound_SA_exact(0.20, Lf, y0=0.01, n_u=200)
        # Also compute C_max = v / 0.40609
        cmax = v / 0.40609
        print(f"  {name:44s}: S(A,1/5) >= {v:.5f}  |  C_max = {cmax:.4f}")


if __name__ == "__main__":
    main()
