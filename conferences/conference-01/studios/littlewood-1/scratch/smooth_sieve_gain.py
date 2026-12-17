"""Exact continuous Buchstab / Rosser-Iwaniec calculation with Photon's 016
variable level L(p_1, p_2) = max(5/12, 1/2 - max(p_1/2, p_2)).

Integrates in u = 1/p (so dp / p^2 = -du has ZERO curvature error!).
"""
import math
import numpy as np

GAMMA = 0.5772156649015328606
EG = math.exp(GAMMA)


def build_linear_sieve_table(s_max=40.0, step=0.0005):
    n = int(round(s_max / step)) + 1
    s = np.linspace(0.0, s_max, n)
    sF = np.zeros(n)
    sf = np.zeros(n)
    F = np.zeros(n)
    f = np.zeros(n)

    shift = int(round(1.0 / step))
    i2 = int(round(2.0 / step))
    i3 = int(round(3.0 / step))

    for i in range(1, n):
        if i <= i3:
            sF[i] = 2.0 * EG
            F[i] = sF[i] / s[i]
        if i <= i2:
            sf[i] = 0.0
            f[i] = 0.0

    for i in range(i2 + 1, n):
        sf[i] = sf[i - 1] + 0.5 * step * (F[i - 1 - shift] + F[i - shift])
        f[i] = sf[i] / s[i]
        if i > i3:
            sF[i] = sF[i - 1] + 0.5 * step * (f[i - 1 - shift] + f[i - shift])
            F[i] = sF[i] / s[i]

    return s, F, f, step


S_GRID, F_GRID, f_GRID, STEP = build_linear_sieve_table()


def F_vec(x):
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    m_bad = x <= 0.0
    m_low = (x > 0.0) & (x <= 3.0)
    m_mid = (x > 3.0) & (x < S_GRID[-1])
    out[m_bad] = np.inf
    out[m_low] = 2.0 * EG / x[m_low]
    if np.any(m_mid):
        idx = x[m_mid] / STEP
        i = idx.astype(int)
        t = idx - i
        out[m_mid] = F_GRID[i] * (1.0 - t) + F_GRID[i + 1] * t
    return out


def f_vec(x):
    x = np.asarray(x, dtype=float)
    out = np.ones_like(x)
    m_low = x <= 2.0
    m_mid = (x > 2.0) & (x < S_GRID[-1])
    out[m_low] = 0.0
    if np.any(m_mid):
        idx = x[m_mid] / STEP
        i = idx.astype(int)
        t = idx - i
        out[m_mid] = f_GRID[i] * (1.0 - t) + f_GRID[i + 1] * t
    return out


def F_lin(x):
    return float(F_vec(np.array([x]))[0])


def f_lin(x):
    return float(f_vec(np.array([x]))[0])


def upper_bound_Ap(p1, L_func, n_u=600):
    """Exact optimal upper bound M(p1) where
       S(A_{p1}, p1) <= |A_{p1}| * (e^{-gamma} / n) * M(p1).
    Uses exact Buchstab identity for any y1 in (0, p1]:
       M(p1) <= F(L1(p1, y1) / y1) / y1 - int_{1/p1}^{1/y1} f(L2(p1, 1/u) * u) du
    where L1(p1, y1) = L_func(p1, y1) - p1, L2(p1, p2) = L_func(p1, p2) - p1 - p2.
    """
    best = float("inf")
    cand_y1 = [p1]
    for frac in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9]:
        cand_y1.append(p1 * frac)
    if p1 > 0.015:
        cand_y1.append(0.015)

    for y1 in cand_y1:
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
            vals = f_vec(L2s * us)
            val = term1 - np.trapz(vals, us)
        if val < best:
            best = val
    return best


def lower_bound_SA(z, L_func, y0=0.015, n_u=300):
    """Lower bound on S(A, z) / (2 |A| / n) using u = 1/p1 integration:
       S(A, z) = S(A, y0) - sum_{y0 <= p1 < z} S(A_{p1}, p1).
    Notice dp1 / p1 = du / u, and M(p1) * dp1 / p1 = (p1 * M(p1)) * (dp1 / p1^2) = (p1 * M(p1)) * du!
    Integrating (p1 * M(p1)) in du from 1/z to 1/y0 is COMPLETELY FLAT!
    """
    L0 = L_func(y0, y0)
    term0 = f_lin(L0 / y0) / y0
    us = np.linspace(1.0 / z, 1.0 / y0, n_u + 1)
    p1s = 1.0 / us
    Ms = np.array([upper_bound_Ap(float(p1), L_func) for p1 in p1s])
    sub = np.trapz(p1s * Ms, us)
    return 0.5 * math.exp(-GAMMA) * (term0 - sub), p1s, Ms


def main():
    # Sanity check against EXACT analytic values!
    L_r1 = lambda p1, p2: 5.0 / 12.0
    L_half = lambda p1, p2: 0.5
    direct_r1 = (math.exp(-GAMMA) / (2.0 * 0.20)) * f_lin((5.0 / 12.0) / 0.20)
    direct_half = (math.exp(-GAMMA) / (2.0 * 0.20)) * f_lin(0.5 / 0.20)
    v_r1, p1s_r1, M_r1 = lower_bound_SA(0.20, L_r1, y0=0.015, n_u=300)
    v_half, _, M_half = lower_bound_SA(0.20, L_half, y0=0.015, n_u=300)
    print(f"Sanity L=5/12: exact={direct_r1:.6f}, buchstab={v_r1:.6f}, diff={abs(direct_r1 - v_r1):.2e}")
    print(f"Sanity L=1/2 : exact={direct_half:.6f}, buchstab={v_half:.6f}, diff={abs(direct_half - v_half):.2e}")
    print()

    L_016_only = lambda p1, p2: 0.5 - max(0.5 * p1, p2)
    L_comb = lambda p1, p2: max(5.0 / 12.0, 0.5 - max(0.5 * p1, p2))
    L_p1_zero = lambda p1, p2: max(5.0 / 12.0, 0.5 - p2)
    L_p2_zero = lambda p1, p2: max(5.0 / 12.0, 0.5 - 0.5 * p1)
    L_016_p1_third = lambda p1, p2: max(5.0 / 12.0, 0.5 - max(p1 / 3.0, p2))

    configs = [
        ("Round 1 only (L = 5/12)", L_r1),
        ("016 only (L = 1/2 - max(p1/2, p2))", L_016_only),
        ("COMBINED (max(5/12, 1/2 - max(p1/2, p2)))", L_comb),
        ("What-if p1 base=p1/3 (max(5/12,1/2-max(p1/3,p2)))", L_016_p1_third),
        ("What-if p1 base=0 (max(5/12, 1/2 - p2))", L_p1_zero),
        ("What-if p2 cost=0 (max(5/12, 1/2 - p1/2))", L_p2_zero),
        ("Full half level (L = 1/2)", L_half),
    ]

    print("=== 1D S(A, 1/5) lower bound (units of 2|A|/n; true P3(1/5) = 0.40609) ===")
    results = {}
    for name, Lf in configs:
        val, p1s, Ms = lower_bound_SA(0.20, Lf, y0=0.015, n_u=300)
        results[name] = (val, p1s, Ms)
        lo, hi = 0.14, 0.26
        for _ in range(22):
            mid = 0.5 * (lo + hi)
            vm, _, _ = lower_bound_SA(mid, Lf, y0=0.015, n_u=120)
            if vm > 0:
                lo = mid
            else:
                hi = mid
        zmax = 0.5 * (lo + hi)
        print(f"  {name:50s}: S(A,1/5) >= {val:+.6f} | z_max = {zmax:.6f} (1/z = {1.0/zmax:.4f})")

    print("\n=== Prime-band breakdown of S(A, 1/5) gain and remaining gap to L = 1/2 ===")
    _, p1s, M_r1 = results["Round 1 only (L = 5/12)"]
    _, _, M_comb = results["COMBINED (max(5/12, 1/2 - max(p1/2, p2)))"]
    _, _, M_p1z = results["What-if p1 base=0 (max(5/12, 1/2 - p2))"]
    _, _, M_p2z = results["What-if p2 cost=0 (max(5/12, 1/2 - p1/2))"]
    _, _, M_half = results["Full half level (L = 1/2)"]

    # Note: p1s is decreasing because us = 1/p1s is increasing! Reverse to ascending p1.
    p1_asc = p1s[::-1]
    u_desc = 1.0 / p1_asc
    c = 0.5 * math.exp(-GAMMA)

    def band_diff(Ma, Mb, lo, hi):
        # Integrate (p1 * (Ma - Mb)) * du over p1 in [lo, hi]
        mask = (p1s >= lo - 1e-9) & (p1s <= hi + 1e-9)
        ps = p1s[mask]
        us = 1.0 / ps
        return c * np.trapz(ps * (Ma[mask] - Mb[mask]), us)

    bands = [(0.015, 1.0/12.0), (1.0/12.0, 0.125), (0.125, 1.0/6.0), (1.0/6.0, 0.20)]
    tot_gain = 0.0
    tot_gap = 0.0
    for lo, hi in bands:
        g_comb = band_diff(M_r1, M_comb, lo, hi)
        gap_h = band_diff(M_comb, M_half, lo, hi)
        g_p1z = band_diff(M_comb, M_p1z, lo, hi)
        g_p2z = band_diff(M_comb, M_p2z, lo, hi)
        tot_gain += g_comb
        tot_gap += gap_h
        print(f"  p1 in [{lo:.4f}, {hi:.4f}]: 016 gain = {g_comb:+.6f} | gap to 1/2 = {gap_h:+.6f} | "
              f"if p1_base=0: {g_p1z:+.6f} | if p2_cost=0: {g_p2z:+.6f}")
    print(f"  TOTAL                     : 016 gain = {tot_gain:+.6f} | gap to 1/2 = {tot_gap:+.6f}")

    print("\n=== Pointwise check of p1 * M(p1) (in standard F(s) units: equals F((L-p1)/p1)) ===")
    for p1 in [0.05, 0.08, 0.10, 0.12, 0.14, 0.15, 0.16, 0.18, 0.20]:
        mr = p1 * upper_bound_Ap(p1, L_r1)
        mc = p1 * upper_bound_Ap(p1, L_comb)
        mp1 = p1 * upper_bound_Ap(p1, L_p1_zero)
        mp2 = p1 * upper_bound_Ap(p1, L_p2_zero)
        mh = p1 * upper_bound_Ap(p1, L_half)
        print(f"  p1={p1:.2f}: F_r1={mr:.5f}, F_comb={mc:.5f}, F_p1z={mp1:.5f}, F_p2z={mp2:.5f}, F_half={mh:.5f}")


if __name__ == "__main__":
    main()
