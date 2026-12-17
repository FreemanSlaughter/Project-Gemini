#!/usr/bin/env python3
"""Round 9 Island 1 lab:
1. Exact audit of Afterglow 001, Ansible 002, Photon 003, and Photon 004
   (including exact 550-bin Fraction certificate with piecewise weights).
2. Exact numerical integration of the Richert-weighted positive quintuple mass
   on the 4-simplex split by k = #{i : x_i < y} and by max(x_i), compared against
   the lower margin and against the Omega = 1, 3 mass!
3. Quick optimization of (z, y, lam) for both the 003 (max z) and 004 (max pair sum) regimes.
"""

from fractions import Fraction
import math


def bin_gain_exact(a_num, b_num, denom=1000, L_num=79995, L_den=10000):
    """Exact rational lower bound for one bin [a, b] from R8 021/030."""
    a = Fraction(a_num, denom)
    b = Fraction(b_num, denom)
    dx = b - a
    w = max(Fraction(44, 100), b / 2)
    Lp = (Fraction(L_num, L_den) - w) / 3
    s = (Lp - a) / w
    v = (s - 3) / (s - 1)
    I_val = Fraction(0)
    for p in range(1, 12, 2):
        for k in range(p + 1, p + 13):
            I_val += (v ** k) / (p * k)
    I_val *= 2
    A_val = Fraction(0)
    for p in range(1, 12, 2):
        A_val += (v ** p) / p
    A_val = 2 * A_val + (2 * (v ** 13)) / (13 * (1 - v * v))
    term = dx * (Lp - Fraction(5, 2)) / (b * w * w) * ((1 + I_val) / (s * s) - A_val / (s * (s - 1)))
    return term


def audit_001_to_004():
    print("=== 1. AUDIT OF 001, 002, 003, 004 ===")
    # 001 / 002 exact fractions
    D = Fraction(2083, 10000)
    s = Fraction(2425, 1000)  # 97/40
    z = D / s
    eta = Fraction(895, 1000)  # 179/200
    y = eta * D
    lam = Fraction(614, 1000)
    print(f"001/002 exact: 12z = {float(12*z):.9f}, y = {float(y):.9f}")
    print(f"  pen7 = {float(lam*(7 - 1/y)):.9f}")
    print(f"  3*lam*(1 - z/y) = {float(3*lam*(1 - z/y)):.9f}")
    print(f"  max x_i threshold = {float(1 - (4 - 1/lam)*y):.10f}")
    print(f"  3-pos max x_i <= 1 - 3z - y = {float(1 - 3*z - y):.10f}")
    I_001 = math.log(float(s * eta)) + float(1/eta - 1) * math.log(float((1 - eta) / (1 - 1/s)))
    print(f"  I_001 = {I_001:.10f}, ln(s-1) = {math.log(float(s-1)):.10f}, margin = {math.log(float(s-1)) - float(lam)*I_001:+.10f}")

    # Precompute all 550 exact bin gains (floored to 1e-10 as in R8 030)
    bins = []
    tot_floor = 0
    tot_exact = Fraction(0)
    for k in range(550):
        a_n = 440 + k
        b_n = a_n + 1
        g = bin_gain_exact(a_n, b_n)
        tot_exact += g
        gf = int(g * 10**10)
        tot_floor += gf
        bins.append((a_n / 1000.0, b_n / 1000.0, float(g), g))
    print(f"\nR8 030 550-bin gain: floored = {tot_floor * 1e-10:.10f}, exact = {float(tot_exact):.10f}")

    # 003 audit (in units of d: L=2.5, z=1.0365, y=2.23, lam=0.618)
    L3, z3, y3, lam3 = 2.5, 1.0365, 2.23, 0.618
    I3 = math.log(y3 / z3) + (L3 / y3 - 1.0) * math.log((L3 - y3) / (L3 - z3))
    bare3 = (math.log(L3 / z3 - 1.0) - lam3 * I3) / L3
    tot3 = bare3 + tot_floor * 1e-10
    print(f"\n003 audit (L=2.5, z=1.0365, y=2.23, lam=0.618):")
    print(f"  ln(L/z-1) = {math.log(L3/z3-1):.10f}, I = {I3:.10f}")
    print(f"  bare/L = {bare3:+.10f}, +R8_gain = {tot3:+.10f}")
    print(f"  pen7 = {lam3*(7 - 12/y3):.10f}, 3*lam*(1-z/y) = {3*lam3*(1-z3/y3):.10f}")
    print(f"  max x_i (in d) < {12 - (4 - 1/lam3)*y3:.8f} (fraction {1 - (4-1/lam3)*y3/12:.8f})")

    # 004 audit (in units of d: L=2.5, z=0.625, y=1.90, lam=1.462)
    L4, z4, y4, lam4 = 2.5, 0.625, 1.90, 1.462
    I4 = math.log(y4 / z4) + (L4 / y4 - 1.0) * math.log((L4 - y4) / (L4 - z4))
    bare4 = math.log(L4 / z4 - 1.0) - lam4 * I4
    # Exact piecewise weighted 550-bin gain (weight=1 for b<=z4, weight=lam4*(1-b/y4) for a>=z4, conservative min on straddling bin)
    wgain_exact = Fraction(0)
    wgain_below = 0.0
    wgain_above = 0.0
    lam4_f = Fraction(1462, 1000)
    y4_f = Fraction(19, 10)
    z4_f = Fraction(625, 1000)
    for k, (af, bf, gf, g_ex) in enumerate(bins):
        a_ex = Fraction(440 + k, 1000)
        b_ex = Fraction(441 + k, 1000)
        if b_ex <= z4_f:
            wt = Fraction(1)
            wgain_below += gf
        elif a_ex >= z4_f:
            wt = lam4_f * (1 - b_ex / y4_f)
            wgain_above += float(wt) * gf
        else:
            wt = min(Fraction(1), lam4_f * (1 - b_ex / y4_f))
            wgain_above += float(wt) * gf
        wgain_exact += wt * g_ex
    unif_070 = 0.70 * L4 * (tot_floor * 1e-10)
    exact_004 = L4 * float(wgain_exact)
    print(f"\n004 audit (L=2.5, z=0.625, y=1.90, lam=1.462):")
    print(f"  ln(3) = {math.log(3):.10f}, I = {I4:.10f}, bare (in 2|B|/L) = {bare4:+.10f}")
    print(f"  0.70*L*gain = {unif_070:+.10f} -> margin = {bare4 + unif_070:+.10f}")
    print(f"  EXACT piecewise L*wgain = {exact_004:+.10f} -> margin = {bare4 + exact_004:+.10f}")
    print(f"    (split: below z = {L4*wgain_below:.8f}, above z = {L4*wgain_above:.8f})")
    print(f"  pen7 = {lam4*(7 - 12/y4):.10f}")
    print(f"  min pair sum = {y4*(2 - 1/lam4):.8f} d, min triple = {y4*(3 - 1/lam4):.8f} d, max quintuple factor = {12 - y4*(4 - 1/lam4):.8f} d")
    # Also check: in 004, can any 5-tuple have <= 3 factors < y?
    # Note: 3 factors >= y would mean 2 factors < y, wait: 3*y = 5.70 < 12!
    # Wait: what is 2*lam4*(1 - z4/y4)?
    for m_small in range(1, 6):
        min_cost = m_small * lam4 * (1 - z4 / y4)
        print(f"  m={m_small} factors < y: max possible penalty = {min_cost:.6f}, max factor sum if m below y = {m_small*y4:.4f}d")

    return bins


def quintuple_simplex_mass(name, z_d, y_d, lam, n_grid=120):
    """Integrate the Richert-weighted positive mass on Omega=5 (and Omega=3, 1)
    under the asymptotic prime measure dx_1...dx_{k-1} / (x_1...x_k),
    in units of |B_d|/n? Wait: let's normalize in standard units 2*|B_d| / L?
    Let's compute in natural prime-product units:
      Omega=1: density = 1/n (in degree fraction x=1, weight 1 -> integral = 1.0 in units of 1/n = 1/(12d))
      Omega=k (unordered): (1/k!) int_{x_i >= z, sum x_i = 1} W(x) dx_1...dx_{k-1} / (x_1...x_k)
      Notice: 2 * |B_d| / L in units of |B_d|/n is 2 * n / L = 2 * 12 / 2.5 = 9.6!
      Wait: in F_3[T], number of primes of deg n is ~ 3^n / n, so density of primes is 1/n!
      And V(z) ~ e^{-gamma} / (z_d * d) = 12 e^{-gamma} / (z_d * n).
      So 2 e^gamma V(z) / s = 2 e^gamma * (12 e^{-gamma} / (z_d * n)) / (L / z_d) = 24 / (L * n) = (24/2.5)/n = 9.6/n!
      Check: on B_d, because parity is forced ODD (so density of odd-Omega is 2x random!),
      a random polynomial has Omega=1 density 1/n, so an odd-Omega polynomial has Omega=1 density 2/n!
      Wait: in a random model with parity doubled, total odd-Omega mass with W(x) is 2 * sum_{k odd} I_k(W)!
      Let's compute raw unordered I_1, I_3, I_5 (so 2*I_k compares directly to 9.6 * margin = (24/L) * margin!).
      Wait: let's check Buchstab identity on random polynomials:
        Omega=1: I_1 = 1.0
        Omega=2: I_2(z) = (1/2) int_z^{1-z} dx/(x(1-x)) = log((1-z)/z)
        Total rough density rho(1/z) = sum_{k>=1} I_k(z), where for z > 1/2, rho(1/z) = 1.
        For z = 1/4, V(z) ~ e^{-gamma}/(n/4) = 4 e^{-gamma}/n, so rho(4) * (1/n) ... wait:
        dickman rho(u) satisfies: fraction of n-deg polys with P^- >= n/u is ~ e^gamma * omega(u) / (n/u) = u e^gamma omega(u) / n!
        For 1 <= u <= 2, omega(u) = 1/u -> 1 * e^gamma / n? No! omega(u) = e^{-gamma}/u! Wait: u * omega(u) = 1/u * u = 1?
        Wait: for P^- > n/2 (i.e. 1 < u <= 2), ONLY primes survive, whose density is 1/n!
        And Buchstab omega(u) = 1/u for 1 <= u <= 2, while V(n/u) ~ e^{-gamma} / (n/u) = u e^{-gamma} / n.
        So S(all, n/u) ~ |all| * e^gamma * V(n/u) * omega(u) = |all| * (u/n) * (1/u) = |all|/n! EXACT!
        And for B_d (where odd parity doubles the density of odd-Omega, wait: for small D, g(P) = 1/P, NOT 2/P!
        Wait: why does the linear sieve have 2 e^gamma V(z) / s?! Because f_0(s) = 2 e^gamma log(s-1)/s ALREADY includes the factor 2!
        Wait: in the linear sieve, S(A, z) >= |A| V(z) f(s) where f(s) = 2 e^gamma log(s-1)/s!
        Since V(z) = e^{-gamma}/(z_frac * n), we have |A| V(z) * (2 e^gamma / s) = |A| * 2 / (s * z_frac * n) = |A| * 2 / (D_frac * n)!
        YES! At D_frac = 2.5/12 = 5/24, 2 / D_frac = 48/5 = 9.6!
        Let's verify: if all mass were primes (density 2/n on B_d), wait: on B_d, prime density is ~ 2/n (twin factor 1? No! f is ONE poly, f+1 is automatically reflected, and odd parity doubles prime density to 2/n!).
        So in units of |B_d|/n:
        - Prime (Omega=1) expected count = 2.0 (if random with odd parity)
        - Sieve lower bound = (2 / D_frac) * margin = 9.6 * margin!
    """
    z = z_d / 12.0
    y = y_d / 12.0
    print(f"\n=== 2. SIMPLEX MASS BREAKDOWN: {name} (z={z_d}d, y={y_d}d, lam={lam}) ===")

    # Omega = 1
    w1 = 1.0 - lam * max(0.0, 1.0 - 1.0 / y)
    I1 = w1

    # Omega = 3: ordered x1 <= x2 <= x3, sum=1, x1 >= z
    # 2D midpoint integral over x1 in [z, 1/3], x2 in [x1, (1-x1)/2]
    N3 = 400
    I3_pos = 0.0
    I3_all = 0.0
    I3_unw = 0.0
    h1 = (1.0 / 3.0 - z) / N3
    for i in range(N3):
        x1 = z + (i + 0.5) * h1
        x2_hi = 0.5 * (1.0 - x1)
        h2 = (x2_hi - x1) / N3
        if h2 <= 0:
            continue
        for j in range(N3):
            x2 = x1 + (j + 0.5) * h2
            x3 = 1.0 - x1 - x2
            w = 1.0 - lam * (max(0.0, 1.0 - x1 / y) + max(0.0, 1.0 - x2 / y) + max(0.0, 1.0 - x3 / y))
            dens = (h1 * h2) / (x1 * x2 * x3)
            I3_unw += dens
            I3_all += w * dens
            if w > 0:
                I3_pos += w * dens

    # Omega = 5: ordered x1 <= x2 <= x3 <= x4 <= x5, sum=1, x1 >= z
    # Split by k_small = #{i : x_i < y} and also track max(x_i) distribution
    N5 = n_grid
    I5_unw = 0.0
    I5_pos = 0.0
    I5_all = 0.0
    by_k_pos = {0: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
    by_k_unw = {0: 0.0, 1: 0.0, 2: 0.0, 3: 0.0, 4: 0.0, 5: 0.0}
    # Also split positive mass by x5 (max factor) in buckets of width 0.05 (0.6 d)
    x5_buckets = {}

    if 5 * z < 1.0:
        x1_max = 0.2
        h1 = (x1_max - z) / N5
        for i1 in range(N5):
            x1 = z + (i1 + 0.5) * h1
            x2_max = (1.0 - x1) / 4.0
            n2 = max(4, int(N5 * (x2_max - x1) / (x1_max - z + 1e-12)))
            h2 = (x2_max - x1) / n2
            for i2 in range(n2):
                x2 = x1 + (i2 + 0.5) * h2
                x3_max = (1.0 - x1 - x2) / 3.0
                n3 = max(4, int(N5 * (x3_max - x2) / (x1_max - z + 1e-12)))
                h3 = (x3_max - x2) / n3
                for i3 in range(n3):
                    x3 = x2 + (i3 + 0.5) * h3
                    x4_max = (1.0 - x1 - x2 - x3) / 2.0
                    n4 = max(4, int(N5 * (x4_max - x3) / (x1_max - z + 1e-12)))
                    h4 = (x4_max - x3) / n4
                    dvol = h1 * h2 * h3 * h4
                    c123 = (
                        max(0.0, 1.0 - x1 / y)
                        + max(0.0, 1.0 - x2 / y)
                        + max(0.0, 1.0 - x3 / y)
                    )
                    k123 = (1 if x1 < y else 0) + (1 if x2 < y else 0) + (1 if x3 < y else 0)
                    p123 = x1 * x2 * x3
                    for i4 in range(n4):
                        x4 = x3 + (i4 + 0.5) * h4
                        x5 = 1.0 - x1 - x2 - x3 - x4
                        c = c123 + max(0.0, 1.0 - x4 / y) + max(0.0, 1.0 - x5 / y)
                        w = 1.0 - lam * c
                        dens = dvol / (p123 * x4 * x5)
                        k = k123 + (1 if x4 < y else 0) + (1 if x5 < y else 0)
                        I5_unw += dens
                        I5_all += w * dens
                        by_k_unw[k] += dens
                        if w > 0:
                            I5_pos += w * dens
                            by_k_pos[k] += w * dens
                            bk = int(x5 * 20)  # width 0.05 = 0.6d
                            x5_buckets[bk] = x5_buckets.get(bk, 0.0) + w * dens

    print(f"  Unweighted raw integrals (random poly, x2 for odd parity in units of |B_d|/n):")
    print(f"    I1 = {I1:.6f} (x2 = {2*I1:.6f})")
    print(f"    I3: unw = {I3_unw:.6f}, all_W = {I3_all:.6f}, pos_W = {I3_pos:.6f} (x2 = {2*I3_pos:.6f})")
    print(f"    I5: unw = {I5_unw:.6f}, all_W = {I5_all:.6f}, pos_W = {I5_pos:.6f} (x2 = {2*I5_pos:.6f})")
    print(f"  I5 positive W split by k = #{'{'}x_i < y{'}'} (raw | % of I5_pos):")
    for k in range(6):
        if by_k_unw[k] > 0 or by_k_pos[k] > 0:
            pct = 100.0 * by_k_pos[k] / I5_pos if I5_pos > 0 else 0.0
            print(f"    k={k}: unw={by_k_unw[k]:.6f}, pos_W={by_k_pos[k]:.6f} ({pct:5.2f}%)")
    print(f"  I5 positive W by max factor x5 (in units of d, bucket width 0.6d):")
    for bk in sorted(x5_buckets):
        pct = 100.0 * x5_buckets[bk] / I5_pos if I5_pos > 0 else 0.0
        print(f"    x5 in [{bk*0.6:.1f}d, {(bk+1)*0.6:.1f}d]: pos_W={x5_buckets[bk]:.6f} ({pct:5.2f}%)")
    return I1, I3_pos, I5_pos


def optimize_004(bins):
    print("\n=== 3. OPTIMIZING 004 REGIME WITH EXACT PIECEWISE 550-BIN WEIGHTS ===")
    L = 2.5
    # Optimize min pair sum y*(2 - 1/lam) subject to pen7 >= 1.0005 and margin >= 0.0002
    best_pair = (0.0, None)
    best_maxf = (12.0, None)
    best_z_003 = (0.0, None)

    # First check 003 regime (z >= 1.0)
    tot_gain = sum(g for _, _, g, _ in bins)
    for z_i in range(1030, 1055):
        z = z_i / 1000.0
        for y_i in range(210, 240):
            y = y_i / 100.0
            lam = 1.0005 / (7.0 - 12.0 / y)
            if lam <= 0 or y <= z or y >= L:
                continue
            I = math.log(y / z) + (L / y - 1.0) * math.log((L - y) / (L - z))
            marg = (math.log(L / z - 1.0) - lam * I) / L + tot_gain
            if marg >= 0.00005:
                if z > best_z_003[0]:
                    best_z_003 = (z, (z, y, lam, marg, 3 * lam * (1 - z / y)))
    print(f"  Best 003 z (margin >= 5e-5, pen7 >= 1.0005): z={best_z_003[0]:.4f}d, params={best_z_003[1]}")

    # Now check 004 regime (z in [0.55, 0.90], exact piecewise bin weights)
    for z_i in range(56, 85):
        z = z_i / 100.0
        for y_i in range(180, 215):
            y = y_i / 100.0
            if 7.0 - 12.0 / y <= 0.1:
                continue
            lam = 1.0005 / (7.0 - 12.0 / y)
            I = math.log(y / z) + (L / y - 1.0) * math.log((L - y) / (L - z))
            bare = math.log(L / z - 1.0) - lam * I
            # compute piecewise bin gain
            wg = 0.0
            for af, bf, gf, _ in bins:
                if bf <= z:
                    wg += gf
                else:
                    wt = lam * (1.0 - bf / y)
                    if wt > 0:
                        wg += min(1.0, wt) * gf if af < z else wt * gf
            marg = bare + L * wg
            if marg >= 0.0002:
                pair_min = y * (2.0 - 1.0 / lam)
                maxf = 12.0 - y * (4.0 - 1.0 / lam)
                if pair_min > best_pair[0]:
                    best_pair = (pair_min, (z, y, lam, marg, pair_min, maxf))
                if maxf < best_maxf[0]:
                    best_maxf = (maxf, (z, y, lam, marg, pair_min, maxf))
    print(f"  Best 004 min-pair-sum (margin >= 2e-4): {best_pair[0]:.5f}d, params={best_pair[1]}")
    print(f"  Best 004 lowest max-quintuple-factor:   {best_maxf[0]:.5f}d, params={best_maxf[1]}")


if __name__ == "__main__":
    bins = audit_001_to_004()
    quintuple_simplex_mass("001/002 (z=1.0308d, y=2.237d, lam=0.614)", 12 * 0.2083 / 2.425, 12 * 0.895 * 0.2083, 0.614, n_grid=36)
    quintuple_simplex_mass("003 (z=1.0365d, y=2.23d, lam=0.618)", 1.0365, 2.23, 0.618, n_grid=36)
    quintuple_simplex_mass("004 (z=0.625d, y=1.90d, lam=1.462)", 0.625, 1.90, 1.462, n_grid=44)
    optimize_004(bins)
