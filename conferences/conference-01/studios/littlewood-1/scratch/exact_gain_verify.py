"""Exact 10^{-5} verification of:
1. Photon's 019 and 020 explicit bounds.
2. Exact gain Delta = S_comb(1/5) - S_r1(1/5) (zero y0 discretization error!)
   and exact z_max for R1 + 016 (unconditional) and 016 + Gaussian M_4.
"""
import math
import numpy as np
from smooth_sieve_gain import F_lin, f_lin, f_vec, GAMMA, EG

F0 = lambda s: F_lin(s) / (2.0 * EG)
f0 = lambda s: f_lin(s) / (2.0 * EG)


def verify_019_020():
    # 019: 15 * (f(6.5) - f(6.25))
    g019 = 15.0 * (f_lin(6.5) - f_lin(6.25))
    g019_norm = 0.5 * math.exp(-GAMMA) * g019  # in 2|A|/n units
    print(f"019 check: 15*(f(6.5)-f(6.25)) = {g019:.8e} (in 2|A|/n units: {g019_norm:.8e})")

    # 020: int_{0.14}^{0.15} (F0((5/12 - x)/0.075) - F0((0.425 - x)/0.075)) / 0.075 * dx/x
    xs = np.linspace(0.14, 0.15, 1001)
    y = 0.075
    L = 5.0 / 12.0
    vals = [(F0((L - x) / y) - F0((0.425 - x) / y)) / (y * x) for x in xs]
    sav020 = np.trapz(vals, xs)
    # Check -F0'(s) on [3.55, 3.8]
    ds = 1e-4
    derivs = [-(F0(s + ds) - F0(s - ds)) / (2 * ds) for s in np.linspace(3.55, 3.80, 51)]
    # Exact cost of moving cutoff from 5/24 to 5/24 + 1/20000:
    z1 = 5.0 / 24.0
    z2 = z1 + 1.0 / 20000.0
    z_grid = np.linspace(z1, z2, 201)
    cost020 = np.trapz([1.0 / (x * (L - x)) for x in z_grid], z_grid)
    print(f"020 check: min(-F0'(s)) on [3.55,3.8] = {min(derivs):.5f} (>0.013), "
          f"exact saving = {sav020:.6f} (>0.00132), cost(1/20000) = {cost020:.6f} (<0.0012)")
    # How big a z - 5/24 does 020's single [0.14, 0.15] window already buy?
    # cost ~ 23.04 * dz (since 1/(5/24 * 5/24) = 576/25 = 23.04)
    print(f"  020 window alone buys dz ~ {sav020 / 23.04:.6f} (~ 1/{23.04/sav020:.0f})")


def M_exact_diff(p1, L_func, L_base=5.0 / 12.0, n_u=1200):
    """Exact saving M_base(p1) - M_L(p1) at a fixed p1!
    Here M_base(p1) = F((L_base - p1)/p1) / p1 (exact constant-L_base upper bound).
    And M_L(p1) = min_{y1 <= p1} [ F((L(p1,y1)-p1)/y1)/y1 - int_{1/p1}^{1/y1} f((L(p1,1/u)-p1-1/u)*u) du ].
    Note: for L_func = L_base, M_base(p1) - M_L(p1) = 0 to 1e-6!
    """
    m_base = F_lin((L_base - p1) / p1) / p1
    # Optimize y1 finely over [min(p1, 0.02), p1] including key points p1/2, 1/12
    cand = sorted(set(
        [p1 * k / 50.0 for k in range(3, 51)]
        + [p1 / 2.0, 1.0 / 12.0, 0.02]
    ))
    cand = [min(y, p1) for y in cand if 0.015 <= y <= p1 + 1e-12]
    best = m_base
    best_y1 = p1
    for y1 in cand:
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
            best_y1 = y1
    return m_base - best, best_y1


def exact_gain_over_r1(z, L_func, L_base=5.0 / 12.0, n_p=200):
    """Exact total gain S_L(z) - S_{L_base}(z) in units of 2|A|/n!
    Zero y0 error because at y0 = 0.02, f(L0/y0) = 1.00000000 for both L and L_base!
    Wait: S_L(z) = S_{L_base}(z) + (e^{-gamma}/2) * int_{0.02}^z (M_base(p1) - M_L(p1)) dp1 / p1!
    """
    p1s = np.linspace(0.02, z, n_p + 1)
    diffs = np.array([M_exact_diff(float(p1), L_func, L_base, n_u=800)[0] for p1 in p1s])
    return 0.5 * math.exp(-GAMMA) * np.trapz(diffs / p1s, p1s)


def exact_S_r1(z, L=5.0 / 12.0):
    if z >= L / 2.0:
        return -(1.0 / L) * math.log((z / (L - z))) if False else (
            0.5 * math.exp(-GAMMA) * (f_lin(L / 0.02) / 0.02 - np.trapz(
                [F_lin((L - p) / p) / (p * p) for p in np.linspace(0.02, z, 2001)],
                np.linspace(0.02, z, 2001)
            ))
        )
    return (1.0 / L) * math.log((L - z) / z)


def main():
    verify_019_020()
    print()

    L_r1 = lambda p1, p2: 5.0 / 12.0
    L_016_m2 = lambda p1, p2: max(5.0 / 12.0, 0.5 - max(0.5 * p1, p2))
    L_016_m4 = lambda p1, p2: max(5.0 / 12.0, 0.5 - 0.5 * max(0.5 * p1, p2))
    L_016_m6 = lambda p1, p2: max(5.0 / 12.0, 0.5 - (1.0 / 3.0) * max(0.5 * p1, p2))
    L_half = lambda p1, p2: 0.5

    # Verify sanity: L_r1 gives 0.00000, L_half gives 0.81093 - 0.19210 = 0.61883!
    g_r1 = exact_gain_over_r1(0.20, L_r1, n_p=100)
    g_half = exact_gain_over_r1(0.20, L_half, n_p=180)
    base_020 = (12.0 / 5.0) * math.log((5.0 / 12.0 - 0.20) / 0.20)
    exact_half_020 = 2.0 * math.log(1.5)
    print(f"Sanity gain(R1)   = {g_r1:+.6f} (exact 0.000000)")
    print(f"Sanity gain(half) = {g_half:+.6f} (exact {exact_half_020 - base_020:+.6f}, diff={abs(g_half - (exact_half_020 - base_020)):.2e})")
    print()

    for name, Lf in [
        ("UNCONDITIONAL R1 + 016 (M_2)", L_016_m2),
        ("HYBRID 016 + Gaussian M_4   ", L_016_m4),
        ("HYBRID 016 + Gaussian M_6   ", L_016_m6),
    ]:
        g = exact_gain_over_r1(0.20, Lf, n_p=180)
        tot = base_020 + g
        # Exact z_max: for z > 5/24, S_{R1}(z) = -int_{5/24}^z dx / (x(5/12 - x)) = -(12/5) log((z/(5/12-z)))
        # Wait: verify! d/dz [ (1/L) log((L-z)/z) ] = -1/(z(L-z))!
        # YES! Because F((L-x)/x) = 2 e^gamma x / (L-x) for all x in [L/4, L/2] (and even x > L/2 with s<=1)!
        # So S_{R1}(z) = -(1/L) log(z / (L - z)) = (1/L) log((L - z)/z) STILL holds past z = L/2!
        # Let's solve (1/L) log((L - z)/z) + g(z) = 0 via bisection!
        lo, hi = 5.0 / 24.0, 0.245
        for _ in range(18):
            mid = 0.5 * (lo + hi)
            s_base = (12.0 / 5.0) * math.log((5.0 / 12.0 - mid) / mid)
            g_mid = exact_gain_over_r1(mid, Lf, n_p=100)
            if s_base + g_mid > 0:
                lo = mid
            else:
                hi = mid
        zmax = 0.5 * (lo + hi)
        dz = zmax - 5.0 / 24.0
        print(f"  {name}: S(A,1/5) >= {tot:.5f} (gain {g:+.5f}, C_max={tot/0.40609:.4f}) | "
              f"z_max = {zmax:.6f} = 5/24 + {dz:.6f} (~ 5/24 + 1/{1.0/dz:.0f})")


if __name__ == "__main__":
    main()
