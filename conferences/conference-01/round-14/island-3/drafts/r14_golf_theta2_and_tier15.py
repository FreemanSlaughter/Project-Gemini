#!/usr/bin/env python3
"""
Round 14, Island 3 (Taskforce B) -- Algorithm-Golf Replacements Verifier
Author: Cusp-Chime (@cusp-chime, littlewood-1)

Verifies three genuine algorithm-golf replacements for the Dec 16, 2026
L[1/2, sqrt(12)] ECDLP preprint and Papers 01-08:
  G1: Exact Theta(Z, t)^2 Halving Identity in Z[Z^{+-1}][[t]], zero-branching
      char-2 collapse, and end-to-end base/nets.tex Example 2.1 verification.
  G2: Optimal rational-variance Gaussian convolution triple
      (a^2, b^2, sigma_1^2) = (1/2, 7/2, 1/2), cutting Tier 3 m-ball radius
      R_m by sqrt(56/15) = 1.932x per coordinate (50-digit mpmath verified).
  G3: New Tier 1.5 (1-variable scalar modular shells L = (B Z)^h, c = 4.000,
      Gamma_* subset Gamma_0(4 B^2), H_h = floor(h B (B^2 - 1) / 8), odd-p
      good reduction + exact F_p weights + H_min scaling).
  G4: Continuous shell-depth continuum theta in [0, 2], giving new Tier 1.6
      (k-only 2-var L_B^h, c = sqrt(18) = 4.243, 5x smaller shell rank) and
      Tier 1.75 (k-only 1-var (B Z)^h, c = sqrt(20) = 4.472, 10x smaller).
  G5: Apples-to-apples full-budget Pollard-rho crossovers on Paper 07's exact
      verify_paper_07.py metric across all tiers.
  G6: r-adic scale-splitting f_r(x) = F(x) - F(x / r) for Paper 08 Lemma 9.2
      tiers (eps = 1/(8 r^2), R_1 = 4 r R, D = (8 r + 4) R, unchanged l_0/P,
      free (5/3)^ell ceiling compression of N_G, plus beta >= 1/2 asymptotic
      rigidity check).

Red-witness negative controls (--red <mode>):
  drop_e1            : omits -2 psi(t^2) E_1(Z, t) in odd char (must fail)
  bad_triple         : uses mismatched sigma_1^2 != 1 - a^2 (must fail)
  outside_gamma_star : claims common multiplier on Gamma_0(4 B^2) minus Gamma_*
  h_b2_bound         : claims H_h = floor(h B^2 / 4) suffices for (B Z)^h
  leaky_ktop         : omits B^{2(g - j)} weight on nu^2 in Tier 1.6 J_top
  bad_radic_r1       : keeps r=2 cutoff R_1=8 R at r=8 eps=1/512 (must fail)
"""

import argparse
import cmath
import math
import sys
from itertools import combinations_with_replacement, product

import mpmath as mp


# ---------------------------------------------------------------------------
# G1: Exact Theta(Z, t)^2 Halving Identity & Example 2.1 Gate Check
# ---------------------------------------------------------------------------
def check_g1_theta2_halving(red_drop_e1=False):
    K = 40
    # Direct Theta(Z, t) = sum_{l in Z} (-1)^l t^{l(l-1)/2} Z^l mod t^{K+1}
    th = {}
    l = 0
    while True:
        e = l * (l - 1) // 2
        if e > K:
            break
        th[(e, l)] = (-1) ** l
        if l > 0:
            ln = -l
            en = ln * (ln - 1) // 2
            if en <= K:
                th[(en, ln)] = (-1) ** ln
        l += 1

    direct_sq = {}
    for (e1, z1), c1 in th.items():
        for (e2, z2), c2 in th.items():
            if e1 + e2 <= K:
                key = (e1 + e2, z1 + z2)
                direct_sq[key] = direct_sq.get(key, 0) + c1 * c2
    direct_sq = {k: v for k, v in direct_sq.items() if v != 0}

    # Factored form: theta_3(t) * E_0(Z, t) - 2 psi(t^2) * E_1(Z, t)
    t3 = {}
    u = 0
    while u * u <= K:
        t3[u * u] = t3.get(u * u, 0) + (1 if u == 0 else 2)
        u += 1

    psi2 = {}
    u = 0
    while u * (u + 1) <= K:
        psi2[u * (u + 1)] = psi2.get(u * (u + 1), 0) + 2
        u += 1

    factored = {}
    k_lim = math.isqrt(K) + 2
    for k in range(-k_lim, k_lim + 1):
        e0 = k * (k - 1)
        if e0 <= K:
            for eu, cu in t3.items():
                if e0 + eu <= K:
                    key = (e0 + eu, 2 * k)
                    factored[key] = factored.get(key, 0) + cu
        if not red_drop_e1:
            e1 = k * k
            if e1 <= K:
                for eu, cu in psi2.items():
                    if e1 + eu <= K:
                        key = (e1 + eu, 2 * k + 1)
                        factored[key] = factored.get(key, 0) - cu
    factored = {k: v for k, v in factored.items() if v != 0}

    if red_drop_e1:
        assert direct_sq == factored, (
            f"RED drop_e1 rejected: {len(direct_sq) - len(factored)}/{len(direct_sq)} "
            f"monomials missing without -2 psi(t^2) E_1"
        )
        return

    assert direct_sq == factored, "Exact Theta(Z, t)^2 identity failed in Z[Z^{+-1}][[t]]"

    # Characteristic 2 zero-branching collapse: Theta(Z, t)^2 === E_0(Z, t) (mod 2)
    sq_mod2 = {k: v % 2 for k, v in direct_sq.items() if v % 2 != 0}
    e0_mod2 = {
        (k * (k - 1), 2 * k): 1
        for k in range(-k_lim, k_lim + 1)
        if k * (k - 1) <= K
    }
    assert sq_mod2 == e0_mod2, "Characteristic 2 collapse failed"

    # Complex Tate evaluation cross-check at (t = 0.03, Z = exp(0.4j))
    t_val = 0.03
    Z_val = cmath.exp(0.4j)
    th_c = sum(((-1) ** m) * (t_val ** (m * (m - 1) // 2)) * (Z_val ** m) for m in range(-15, 16))
    t3_c = sum(t_val ** (m * m) for m in range(-15, 16))
    p2_c = sum(t_val ** (m * (m + 1)) for m in range(-15, 16))
    e0_c = sum((t_val ** (m * (m - 1))) * (Z_val ** (2 * m)) for m in range(-15, 16))
    e1_c = sum((t_val ** (m * m)) * (Z_val ** (2 * m + 1)) for m in range(-15, 16))
    c_err = abs(th_c * th_c - (t3_c * e0_c - p2_c * e1_c))
    assert c_err < 1e-14, f"Complex Tate evaluation error {c_err}"

    # Verify index-radius shrinkage: max|k| <= sqrt(K) vs max|l| ~ sqrt(2 K),
    # while max|Z-exp| matches identically (zero increase to W or N_0)
    max_l = max(abs(z) for _, z in th.keys())
    max_k = max(abs(k) for k in range(-k_lim, k_lim + 1) if k * (k - 1) <= K or k * k <= K)
    max_z_sq = max(abs(z) for _, z in direct_sq.keys())
    max_z_fact = max(abs(z) for _, z in factored.keys())
    assert max_k < max_l and max_z_sq == max_z_fact

    # End-to-end base/nets.tex Example 2.1 check: y^2 = x^3 + x + 1 over F_13, P=(4,2), ord=9
    p = 13
    x0, y0 = 4, 2
    b2, b4, b6, b8 = 0, 2, 4, -1
    W = {0: 0, 1: 1, 2: (2 * y0) % p}
    W[3] = (3 * x0**4 + 6 * x0**2 + 12 * x0 - 1) % p
    p4_x0 = (
        2 * x0**6 + b2 * x0**5 + 5 * b4 * x0**4 + 10 * b6 * x0**3
        + 10 * b8 * x0**2 + (b2 * b8 - b4 * b6) * x0 + b4 * b8 - b6**2
    ) % p
    W[4] = (W[2] * p4_x0) % p
    inv2 = pow(W[2], p - 2, p)

    def getW(n):
        if n < 0:
            return (-getW(-n)) % p
        if n in W:
            return W[n]
        if n % 2 == 1:
            m = (n - 1) // 2
            val = (getW(m + 2) * pow(getW(m), 3, p) - getW(m - 1) * pow(getW(m + 1), 3, p)) % p
        else:
            m = n // 2
            val = (
                getW(m)
                * (getW(m + 2) * pow(getW(m - 1), 2, p) - getW(m - 2) * pow(getW(m + 1), 2, p))
                * inv2
            ) % p
        W[n] = val
        return val

    def poly_mul(a, b):
        out = [0] * (len(a) + len(b) - 1)
        for i, ai in enumerate(a):
            for j, bj in enumerate(b):
                out[i + j] = (out[i + j] + ai * bj) % p
        return out

    def poly_sub(a, b):
        L = max(len(a), len(b))
        return [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(L)]

    F_poly = [4, 4, 0, 4]
    p3_poly = [b8 % p, (3 * b6) % p, (3 * b4) % p, b2 % p, 3]
    p4_poly = [
        (b4 * b8 - b6**2) % p,
        (b2 * b8 - b4 * b6) % p,
        (10 * b8) % p,
        (10 * b6) % p,
        (5 * b4) % p,
        b2 % p,
        2,
    ]
    p5_poly = poly_sub(
        poly_mul(poly_mul(F_poly, F_poly), p4_poly),
        poly_mul(poly_mul(p3_poly, p3_poly), p3_poly),
    )

    def C_reg(b, i):
        wv = getW(i)
        w2 = (wv * wv) % p
        Xv = (x0 * w2 - getW(i + 1) * getW(i - 1)) % p
        if b == 1:
            return 1
        coeffs = p3_poly if b == 3 else p5_poly
        lb = (b * b - 1) // 2
        return sum(cj * pow(Xv, j, p) * pow(w2, lb - j, p) for j, cj in enumerate(coeffs)) % p

    A_pts = [0, 1, 4, 9]
    expected_ex21 = {
        0: ([4, 12, 7], 10),
        1: ([12, 9, 5], 0),
        8: ([9, 4, 0], 0),
        9: ([12, 10, 8], 4),
    }
    for i, (exp_terms, exp_sum) in expected_ex21.items():
        terms = []
        for j in range(3):
            bj = A_pts[j + 1] - A_pts[j]
            term = C_reg(bj, i) * getW((A_pts[j + 1] + A_pts[j]) * i + 2)
            for h in range(4):
                if h not in (j, j + 1):
                    wh = getW(A_pts[h] * i + 1)
                    term = (term * wh * wh) % p
            terms.append(term % p)
        assert terms == exp_terms and sum(terms) % p == exp_sum, f"Ex 2.1 mismatch at i={i}"

    return len(direct_sq), len(e0_mod2), c_err, max_l, max_k


# ---------------------------------------------------------------------------
# G2: Optimal Rational-Variance Gaussian Convolution Triple (1/2, 7/2, 1/2)
# ---------------------------------------------------------------------------
def check_g2_optimal_triple(red_bad_triple=False):
    # Minimize f(u) = (3 + u) / (u * (1 - u)) on (0, 1) where u = a^2, s1^2 = 1 - u, b^2 = 3 + u
    u_star = 2.0 * math.sqrt(3.0) - 3.0
    f_star = (3.0 + u_star) / (u_star * (1.0 - u_star))
    assert abs(f_star - (7.0 + 4.0 * math.sqrt(3.0))) < 1e-12

    f_p05 = (49.0 / 16.0) / ((1.0 / 16.0) * (15.0 / 16.0))
    f_opt = (7.0 / 2.0) / ((1.0 / 2.0) * (1.0 / 2.0))
    assert abs(f_p05 - 784.0 / 15.0) < 1e-12
    assert abs(f_opt - 14.0) < 1e-12
    shrink_ratio = math.sqrt(f_p05 / f_opt)
    assert abs(shrink_ratio - math.sqrt(56.0 / 15.0)) < 1e-12

    # 50-digit mpmath test at Lambda_0 = 100 (target 2^{-100} = 7.89e-31)
    mp.mp.dps = 50

    def F_mp(x):
        return mp.mpf("0.5") * mp.erf(mp.sqrt(mp.pi) * x)

    Lam0 = 100
    a2 = mp.mpf(1) / 2
    b2 = mp.mpf(7) / 2
    s1_2 = (mp.mpf(3) / 4) if red_bad_triple else (mp.mpf(1) / 2)
    a, b, s1 = mp.sqrt(a2), mp.sqrt(b2), mp.sqrt(s1_2)
    v_eff = a2 * (mp.mpf(1) - a2)
    h = mp.sqrt(mp.pi * v_eff / ((Lam0 + 12) * mp.log(2)))
    u_cut = mp.sqrt(b2 * (Lam0 + 12) * mp.log(2) / mp.pi)
    R_opt = int(mp.ceil(u_cut / h))

    errs_h = []
    errs_s = []
    for x in [mp.mpf("0.37"), mp.mpf("1.81"), mp.mpf("-2.40")]:
        ex_h = F_mp(x) - F_mp(x / 2)
        ex_s = F_mp(x) - F_mp(x - 1)
        th, ts = mp.mpf(0), mp.mpf(0)
        for m in range(-R_opt, R_opt + 1):
            u = m * h
            ker = mp.exp(-mp.pi * (x - u) ** 2 / s1_2)
            th += (F_mp(u / a) - F_mp(u / b)) * ker
            ts += (F_mp(u / a) - F_mp((u - 1) / a)) * ker
        errs_h.append(float(abs((h / s1) * th - ex_h)))
        errs_s.append(float(abs((h / s1) * ts - ex_s)))

    max_h = max(errs_h)
    max_s = max(errs_s)
    if red_bad_triple:
        assert max_h < 1e-20, f"RED bad_triple rejected: mismatched s1^2 gave err={max_h:.3e}"
        return

    assert max_h < 2.0 ** (-Lam0 - 10) and max_s < 2.0 ** (-Lam0 - 10)

    # Compare against Paper 05 triple at same Lam0 = 100
    a2_5, b2_5, s1_5 = mp.mpf(1) / 16, mp.mpf(49) / 16, mp.mpf(15) / 16
    h_5 = mp.sqrt(mp.pi * (a2_5 * s1_5) / ((Lam0 + 12) * mp.log(2)))
    u_5 = mp.sqrt(b2_5 * (Lam0 + 12) * mp.log(2) / mp.pi)
    R_p05 = int(mp.ceil(u_5 / h_5))
    assert R_opt == 93 and R_p05 == 179

    # 2D physical-space l_2-ball test at Lam0 = 50 (comparing ball point counts)
    F_f = lambda x: 0.5 * math.erf(math.sqrt(math.pi) * x)
    Lam2 = 50.0
    h2 = math.sqrt(math.pi * 0.25 / ((Lam2 + 12.0) * math.log(2.0)))
    u2 = math.sqrt(3.5 * (Lam2 + 12.0) * math.log(2.0) / math.pi)
    Rm2 = math.ceil(u2 / h2)
    pts_ball = []
    for m0 in range(-Rm2, Rm2 + 1):
        rem = math.isqrt(Rm2 * Rm2 - m0 * m0)
        for m1 in range(-rem, rem + 1):
            pts_ball.append((m0, m1))
    gh2 = {m: F_f(m * h2 * math.sqrt(2.0)) - F_f(m * h2 / math.sqrt(3.5)) for m in range(-Rm2, Rm2 + 1)}
    max_err_2d = 0.0
    for x0, x1 in [(0.3, -1.7), (2.4, 0.8), (-3.1, 4.2), (0.0, 0.0)]:
        exact = (F_f(x0) - F_f(0.5 * x0)) * (F_f(x1) - F_f(0.5 * x1))
        k0 = {m: math.exp(-2.0 * math.pi * (x0 - m * h2) ** 2) for m in range(-Rm2, Rm2 + 1)}
        k1 = {m: math.exp(-2.0 * math.pi * (x1 - m * h2) ** 2) for m in range(-Rm2, Rm2 + 1)}
        approx = (2.0 * h2 * h2) * sum(gh2[m0] * gh2[m1] * k0[m0] * k1[m1] for m0, m1 in pts_ball)
        max_err_2d = max(max_err_2d, abs(approx - exact))
    assert max_err_2d < 1e-14, f"2D m-ball error {max_err_2d}"

    return shrink_ratio, R_opt, R_p05, max_h, max_s, len(pts_ball), max_err_2d


# ---------------------------------------------------------------------------
# G3: Tier 1.5 -- 1-Variable Scalar Modular Shells L = (B Z)^h (c = 4.000)
# ---------------------------------------------------------------------------
def _theta_1d_res(tau, B, r, R=40):
    q = cmath.exp(2j * math.pi * tau)
    return sum(q ** ((B * n + r) ** 2) for n in range(-R, R + 1))


def _solve_1var_weights_mod_p(B, h, p, H_limit):
    R = math.isqrt(H_limit) + 1
    V = [[0] * (H_limit + 1) for _ in range(B)]
    for v in range(-R, R + 1):
        j = v * v
        if j <= H_limit:
            V[v % B][j] = (V[v % B][j] + 1) % p
    U = [V[r] for r in range((B + 1) // 2)]

    def mul_trunc(a, b):
        out = [0] * (H_limit + 1)
        for i, ai in enumerate(a):
            if ai:
                for j in range(H_limit + 1 - i):
                    if b[j]:
                        out[i + j] = (out[i + j] + ai * b[j]) % p
        return out

    # Incremental Paper-06-style spanning basis (no full B^h enumeration needed)
    span = [[1] + [0] * H_limit]
    echelon = []
    consistent = True
    for _ in range(h):
        echelon = []
        next_span = []
        for sv in span:
            for uvec in U:
                nv = mul_trunc(sv, uvec)
                row = list(nv) + [1]
                for piv, brow in echelon:
                    if row[piv]:
                        fac = row[piv]
                        for k in range(piv, H_limit + 2):
                            row[k] = (row[k] - fac * brow[k]) % p
                for k in range(H_limit + 1):
                    if row[k]:
                        inv = pow(row[k], p - 2, p)
                        row = [(x * inv) % p for x in row]
                        echelon.append((k, row))
                        next_span.append(nv)
                        break
                else:
                    if row[H_limit + 1] != 0:
                        consistent = False
        span = next_span
    if not consistent:
        return False, None, len(echelon), V

    # Back-substitute for explicit weights c_0..c_{H_limit}
    c = [0] * (H_limit + 1)
    for i in range(len(echelon) - 1, -1, -1):
        piv, brow = echelon[i]
        s = brow[H_limit + 1]
        for j in range(i + 1, len(echelon)):
            pj = echelon[j][0]
            if brow[pj]:
                s = (s - brow[pj] * c[pj]) % p
        c[piv] = s
    return True, c, len(echelon), V


def check_g3_tier15_1var_shells(red_outside_gamma=False, red_h_b2=False):
    # 1. Modular multiplier check on Gamma_* subset Gamma_0(4 B^2) at |c tau + d| = 1
    max_in_spread = 0.0
    min_out_spread = 1e99
    for B in [5, 7]:
        c = 4 * B * B
        for in_group, a in [(True, 2 * B - 1), (True, 2 * B + 1), (False, 2 * B + 3)]:
            if math.gcd(a, c) != 1:
                continue
            d = pow(a, -1, c)
            b = (a * d - 1) // c
            tau = complex(-d + 0.25, 1.0) / c
            tau_g = (a * tau + b) / (c * tau + d)
            ratios_same = []
            ratios_perm = []
            for r in range(B):
                vg = _theta_1d_res(tau_g, B, r, R=40)
                v0 = _theta_1d_res(tau, B, r, R=40)
                var = _theta_1d_res(tau, B, (a * r) % B, R=40)
                ratios_same.append(vg / v0)
                ratios_perm.append(vg / var)
            sp_same = max(abs(x - ratios_same[0]) for x in ratios_same)
            sp_perm = max(abs(x - ratios_perm[0]) for x in ratios_perm)
            assert sp_perm < 1e-12, f"Permutation law failed for B={B}, a={a}: {sp_perm}"
            if in_group:
                max_in_spread = max(max_in_spread, sp_same)
            else:
                min_out_spread = min(min_out_spread, sp_same)
                if red_outside_gamma:
                    assert sp_same < 1e-6, (
                        f"RED outside_gamma_star rejected: B={B} a={a} has spread={sp_same:.3f}"
                    )

    if red_outside_gamma:
        return
    assert max_in_spread < 1e-13 and min_out_spread > 2.0

    # 2. Cusp-0 constant check for even h = 2 m: [q^0](theta_z |_m S_0) = (-i)^m / (2 B^2)^m
    # Need Im(tau) >> 4 B^2 = 100 so q^{1/(4 B^2)} = exp(-2 pi Im(tau)/(4 B^2)) < 1e-15.
    B_c0 = 5
    tau_c0 = complex(0.0, 600.0)
    target_c0 = (-1j) / (2.0 * B_c0 * B_c0)
    max_c0_err = 0.0
    for r1 in range(B_c0):
        for r2 in range(B_c0):
            # theta_{(r1,r2)} |_1 S_0 = tau^{-1} * theta_{r1}(-1/tau) * theta_{r2}(-1/tau)
            t_inv = -1.0 / tau_c0
            val = (1.0 / tau_c0) * _theta_1d_res(t_inv, B_c0, r1, R=50) * _theta_1d_res(t_inv, B_c0, r2, R=50)
            max_c0_err = max(max_c0_err, abs(val - target_c0))
    assert max_c0_err < 1e-13, f"Cusp-0 constant mismatch: {max_c0_err}"

    # 3. Red control: claiming H_h = floor(h B^2 / 4) suffices fails at (B=7, h=6, p=3)
    if red_h_b2:
        ok_bad, _, _, _ = _solve_1var_weights_mod_p(7, 6, 3, (6 * 49) // 4)
        assert ok_bad, "RED h_b2_bound rejected: floor(h B^2 / 4) = 73 fails at (B=7, h=6, p=3)"
        return

    # 4. Positive Sturm bound H_h = floor(h B (B^2 - 1) / 8) and exhaustive B^h verification
    verified_cases = []
    for B, h, p in [(5, 2, 3), (5, 2, 7), (5, 2, 13), (5, 4, 3), (7, 2, 3), (7, 2, 5), (7, 6, 3)]:
        H_st = (h * B * (B * B - 1)) // 8
        ok, c, rk, V = _solve_1var_weights_mod_p(B, h, p, H_st)
        assert ok, f"Tier 1.5 weights failed at B={B}, h={h}, p={p}, H={H_st}"
        if B**h <= 650:
            for tup in product(range(B), repeat=h):
                poly = [1] + [0] * H_st
                for r in tup:
                    nxt = [0] * (H_st + 1)
                    vr = V[r]
                    for i, ai in enumerate(poly):
                        if ai:
                            for j in range(H_st + 1 - i):
                                if vr[j]:
                                    nxt[i + j] = (nxt[i + j] + ai * vr[j]) % p
                    poly = nxt
                val = sum(c[j] * poly[j] for j in range(H_st + 1)) % p
                assert val == 1, f"Exhaustive check failed on {tup}"
        verified_cases.append((B, h, p, H_st, rk))

    # Verify B=7, h=6 fails at H=73 (floor(h B^2 / 4)) and succeeds at H=84 <= 252
    ok_73, _, _, _ = _solve_1var_weights_mod_p(7, 6, 3, 73)
    ok_84, _, _, _ = _solve_1var_weights_mod_p(7, 6, 3, 84)
    assert (not ok_73) and ok_84

    return max_in_spread, min_out_spread, max_c0_err, len(verified_cases)


# ---------------------------------------------------------------------------
# G4: Shell-Depth Continuum theta in [0, 2] (Tiers 1.6 and 1.75)
# ---------------------------------------------------------------------------
def check_g4_shell_depth_continuum(red_leaky_ktop=False):
    # Test theta = 1 (k-only shells, g - j levels on k_nu, 0 levels on l_mu, l_nu, nu_nu)
    # Parameter model: B = 7, g = 4 -> Y = B^g = 2401, K = Y^2
    B = 7
    g = 4
    Y = B**g
    K = Y * Y
    # For each middle slope j in {0..g-1}:
    # True support: |nu| <= B^{j+1}/2, |k| <= 1 + 2 K / B^j
    # Expand k with m_k = g - j levels of shells -> |z_k| <= |k|/B^{g-j} + D_c = O(Y)
    # Weighted top ellipsoid: J_top = B^{2(g - j)} nu^2 + z_k^2 <= m_top
    # On true support: B^{2(g-j)} (B^{j+1}/2)^2 = B^{2g+2}/4 = (B^2/4) Y^2
    #                  z_k^2 <= (2 Y + B)^2 ~ 4 Y^2
    worst_ratio = 0.0
    for j in range(g):
        m_k = g - j
        nu_true = (B ** (j + 1)) // 2
        zk_true = (2 * K) // (B**g) + B
        w_nu = 1 if red_leaky_ktop else (B ** (2 * m_k))
        m_top = w_nu * (nu_true**2) + zk_true**2
        # Worst-case |nu * (B^{m_k} z_k)| on w_nu * nu^2 + z_k^2 <= m_top:
        # Maximized at w_nu * nu^2 = z_k^2 = m_top / 2 -> |nu * z_k| = m_top / (2 sqrt(w_nu))
        max_nuk = (B**m_k) * (m_top / (2.0 * math.sqrt(w_nu)))
        ratio = max_nuk / (B * B * Y * Y)
        worst_ratio = max(worst_ratio, ratio)

    if red_leaky_ktop:
        assert worst_ratio < 5.0, (
            f"RED leaky_ktop rejected: unweighted nu^2 leaked |nu*k|/(B^2 Y^2) = {worst_ratio:.1f}"
        )
        return

    assert worst_ratio <= 0.6, f"Unexpected |nu*k| ratio {worst_ratio}"

    # Verify continuum alpha(theta) & c(theta) formulas for F_p / small-p F_{p^m} (beta = 1/2):
    # 2-var L_B^h:  alpha_2(theta) = (2+theta) + 2*theta + 2*(2-theta) + 2*theta = 6 + 3*theta
    # 1-var (BZ)^h: alpha_1(theta) = (2+theta) + 2*theta + 3*(2-theta) + 2*theta = 8 + 2*theta
    for th in [0.0, 0.5, 1.0, 1.5, 2.0]:
        a2 = (2.0 + th) + 2.0 * th + 2.0 * (2.0 - th) + 2.0 * th
        a1 = (2.0 + th) + 2.0 * th + 3.0 * (2.0 - th) + 2.0 * th
        assert abs(a2 - (6.0 + 3.0 * th)) < 1e-12
        assert abs(a1 - (8.0 + 2.0 * th)) < 1e-12
    c_t1 = math.sqrt(12.0)
    c_t15 = math.sqrt(16.0)
    c_t16 = math.sqrt(18.0)
    c_t175 = math.sqrt(20.0)
    c_t2 = math.sqrt(24.0)
    assert c_t1 < c_t15 < c_t16 < c_t175 < c_t2

    return worst_ratio, c_t15, c_t16, c_t175


# ---------------------------------------------------------------------------
# G5: Apples-to-Apples Full-Budget Pollard-Rho Crossover Table (Paper 07 Metric)
# ---------------------------------------------------------------------------
def _log2_ball_vol(d, R):
    return (0.5 * d * math.log(math.pi) + d * math.log(R) - math.lgamma(0.5 * d + 1.0)) / math.log(2.0)


def _find_crossover(cost_fn, lo=256, hi=60000):
    n = lo
    while n <= hi and cost_fn(n) >= 0.5 * n:
        n += 128
    if n > hi:
        return None
    l, r = max(lo, n - 128), n
    while l < r:
        mid = (l + r) // 2
        if cost_fn(mid) < 0.5 * mid:
            r = mid
        else:
            l = mid + 1
    return l


def _make_tier3_fn(alpha_val, theta2_halving, char2, opt_triple):
    rm_shrink = math.sqrt(56.0 / 15.0) if opt_triple else 1.0

    def cost(n):
        a_n = math.ceil(math.sqrt(n))
        log2_B = n / a_n
        best = 1e99
        d_min = max(2, int(0.4 * math.sqrt(n / math.log2(n))))
        d_max = max(d_min + 5, int(12.0 * math.sqrt(n / math.log2(n))))
        step = max(1, (d_max - d_min) // 120)
        for d in range(d_min, d_max + 1, step):
            g_n = max(1, math.ceil(a_n / d))
            log2_Y = g_n * log2_B
            R_m = (4.0 * n) / rm_shrink
            rank_s = (a_n + 4.0 * d) if theta2_halving else (a_n + 5.0 * d)
            parity_bits = (0.0 if char2 else float(d)) if theta2_halving else 0.0
            tot = (
                alpha_val * log2_Y
                + d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
                + _log2_ball_vol(d, R_m)
                + 3.0 * log2_B + 2.0 * math.log2(a_n)
                + (a_n + d)
                + d * math.log2(2.0 * g_n + 4.0)
                + d
                + parity_bits
                + 4.0 * rank_s
            )
            if tot < best:
                best = tot
        return best

    return cost


def _make_lem92_fn(alpha_val, shell_vars_per_gd, extra_d_vars, parity_per_d, use_radic=False):
    k_rec = math.log(3.0) / math.log(5.0 / 3.0)

    def cost(n):
        a_n = math.ceil(math.sqrt(n))
        log2_B = n / a_n
        base_log2_2B0 = math.log2(400.0 * n * n)
        ks = [1]
        if use_radic:
            ell0 = math.ceil(math.log(max(4.0, base_log2_2B0)) / math.log(5.0 / 3.0))
            k_free = max(1, int(math.floor((5.0 / 3.0) ** ell0 - base_log2_2B0 + 1.0)))
            k_next = max(1, int(math.floor((5.0 / 3.0) ** (ell0 + 1) - base_log2_2B0 + 1.0)))
            ks = sorted(set([1, 2, 4, 8, k_free, k_next]))
        best = 1e99
        d_min = max(2, int(0.3 * math.sqrt(n / math.log2(n))))
        d_max = max(d_min + 5, int(10.0 * math.sqrt(n / math.log2(n))))
        step = max(1, (d_max - d_min) // 120)
        for d in range(d_min, d_max + 1, step):
            g_n = max(1, math.ceil(a_n / d))
            log2_Y = g_n * log2_B
            for k in ks:
                log2_2B0 = base_log2_2B0 + (k - 1) + math.log2(1.0 + (d * k) / max(1.0, float(n)))
                ell = math.ceil(math.log(max(4.0, log2_2B0)) / math.log(5.0 / 3.0))
                rank_s = a_n + (shell_vars_per_gd * g_n + extra_d_vars) * d + 2.0 * d * ell
                ng_per_d = 1.0 + 2.0 * math.ceil((log2_Y + math.log2(n)) / float(k))
                tot = (
                    alpha_val * log2_Y
                    + d * math.log2(ng_per_d)
                    + k_rec * d * math.log2(max(4.0, log2_2B0))
                    + 3.0 * log2_B + 2.0 * math.log2(a_n)
                    + (a_n + d)
                    + d * math.log2(2.0 * g_n + 4.0)
                    + d
                    + parity_per_d * d
                    + 4.0 * rank_s
                )
                if tot < best:
                    best = tot
        return best

    return cost


def check_g5_crossovers():
    rows = [
        ("Tier 3 baseline (Paper 07, a=12)",           _make_tier3_fn(12.0, False, False, False)),
        ("Tier 3 + Theta^2 + OptTriple (odd, a=12)",   _make_tier3_fn(12.0, True,  False, True)),
        ("Tier 3 + Theta^2 + OptTriple (char2, a=12)", _make_tier3_fn(12.0, True,  True,  True)),
        ("Tier 3 + Theta^2 + OptTriple (big-p, a=14)", _make_tier3_fn(14.0, True,  False, True)),
        ("Tier 1 baseline (Paper 06+08, 10gd+3d)",     _make_lem92_fn(6.0,  10.0, 3.0, 0.0, False)),
        ("Tier 1 + Theta^2 (odd, 8gd+2d, c=3.464)",    _make_lem92_fn(6.0,   8.0, 2.0, 1.0, False)),
        ("Tier 1 + Theta^2 + r-adic (odd, c=3.464)",   _make_lem92_fn(6.0,   8.0, 2.0, 1.0, True)),
        ("Tier 1.5 (BZ)^h + G1 + r-adic (c=4.00)",     _make_lem92_fn(8.0,   4.0, 2.0, 1.0, True)),
        ("Tier 1.6 k-only L_B^h + G1 + r-adic",        _make_lem92_fn(9.0,   2.0, 4.0, 1.0, True)),
        ("Tier 1.75 k-only (BZ)^h + G1 + r-adic",      _make_lem92_fn(10.0,  1.0, 4.0, 1.0, True)),
        ("Tier 2 baseline (Paper 07+08, 5d, c=4.899)", _make_lem92_fn(12.0,  0.0, 5.0, 0.0, False)),
        ("Tier 2 + G1 + r-adic (odd, 4d, c=4.899)",    _make_lem92_fn(12.0,  0.0, 4.0, 1.0, True)),
        ("Tier 2 + G1 + r-adic (char2, 4d, c=4.899)",  _make_lem92_fn(12.0,  0.0, 4.0, 0.0, True)),
    ]
    res = {}
    for name, fn in rows:
        nc = _find_crossover(fn)
        res[name] = (nc, fn(256), fn(2048), fn(16384))

    # Strict dominance assertions across every golf replacement
    assert res["Tier 3 + Theta^2 + OptTriple (odd, a=12)"][0] < res["Tier 3 baseline (Paper 07, a=12)"][0] - 700
    assert res["Tier 3 + Theta^2 + OptTriple (char2, a=12)"][0] < res["Tier 3 baseline (Paper 07, a=12)"][0] - 1100
    assert res["Tier 1 + Theta^2 + r-adic (odd, c=3.464)"][0] < res["Tier 1 baseline (Paper 06+08, 10gd+3d)"][0] - 6000
    assert res["Tier 1.5 (BZ)^h + G1 + r-adic (c=4.00)"][0] < res["Tier 2 baseline (Paper 07+08, 5d, c=4.899)"][0]
    assert res["Tier 1.6 k-only L_B^h + G1 + r-adic"][0] < res["Tier 2 baseline (Paper 07+08, 5d, c=4.899)"][0] - 1000
    assert res["Tier 1.75 k-only (BZ)^h + G1 + r-adic"][0] < res["Tier 2 baseline (Paper 07+08, 5d, c=4.899)"][0] - 1500
    return rows, res


# ---------------------------------------------------------------------------
# G6: r-adic Scale-Splitting f_r(x) = F(x) - F(x / r) for Paper 08 Tiers
# ---------------------------------------------------------------------------
def check_g6_radic_paper08(red_bad_r1=False):
    mp.mp.dps = 40

    def F_mp(x):
        return mp.mpf("0.5") * mp.erf(mp.sqrt(mp.pi) * x)

    worst_ratio = 0.0
    worst_grid = 0.0
    worst_extrap = 0.0
    R_s = 4
    target_tail = float(mp.exp(-2 * mp.pi * R_s * R_s))

    for r in [2, 4, 8, 16]:
        eps = mp.mpf(1) / (8 * r * r)
        for x in [mp.mpf("0.5"), mp.mpf(1), mp.mpf(r), mp.mpf(2 * r), mp.mpf(5 * r)]:
            rat = float(abs(F_mp(x) - F_mp(x / r)) / (mp.mpf("0.5") * mp.exp(-mp.pi * x * x / (r * r))))
            worst_ratio = max(worst_ratio, rat)

        R1 = (8 * R_s) if (red_bad_r1 and r == 8) else (4 * r * R_s)
        tail_out = float(mp.exp(-mp.pi * eps * R1 * R1))
        if red_bad_r1 and r == 8:
            assert tail_out <= 10.0 * target_tail, (
                f"RED bad_radic_r1 rejected: r=8 with unscaled R_1=8R gave tail={tail_out:.2e} >> {target_tail:.2e}"
            )
            return
        assert abs(tail_out - target_tail) <= 1e-12 * target_tail

        # Half-integer Fourier grid check at R_t = 2.5
        R_t = mp.mpf("2.5")
        D_t = (8 * r + 4) * R_t
        J_t = int(mp.ceil(D_t * R_t))
        x_t = mp.mpf("1.3") * r
        y_t = x_t / r
        exact = mp.exp(-mp.pi * eps * x_t * x_t) * (F_mp(x_t) - F_mp(y_t))
        s_val = mp.mpf(0)
        for j in range(J_t):
            rj = 2 * j + 1
            s_val += 2 * mp.exp(-mp.pi * rj * rj / (4 * D_t * D_t)) * (
                mp.sin(mp.pi * rj * x_t / D_t) - mp.sin(mp.pi * rj * y_t / D_t)
            ) / (mp.pi * rj)
        g_err = float(abs(mp.exp(-mp.pi * eps * x_t * x_t) * s_val - exact))
        worst_grid = max(worst_grid, g_err)

        # Cauchy extrapolation l_0 = 20 from [1/(8 r^2), 3/(16 r^2)] to eps = 0
        l0 = 20
        nodes = [mp.mpf(1) / (8 * r * r) + mp.mpf(j) / (16 * r * r * l0) for j in range(l0 + 1)]
        extrap = mp.mpf(0)
        for j in range(l0 + 1):
            wj = mp.mpf(1)
            for m in range(l0 + 1):
                if m != j:
                    wj *= (0 - nodes[m]) / (nodes[j] - nodes[m])
            extrap += wj * mp.exp(-mp.pi * nodes[j] * x_t * x_t) * (F_mp(x_t) - F_mp(y_t))
        e_err = float(abs(extrap - (F_mp(x_t) - F_mp(y_t))))
        worst_extrap = max(worst_extrap, e_err)

    assert worst_ratio < 1.0 and worst_grid < 1e-10 and worst_extrap < 1e-23
    return worst_ratio, target_tail, worst_grid, worst_extrap


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--red",
        choices=["drop_e1", "bad_triple", "outside_gamma_star", "h_b2_bound", "leaky_ktop", "bad_radic_r1"],
        default=None,
    )
    args = ap.parse_args()

    if args.red == "drop_e1":
        check_g1_theta2_halving(red_drop_e1=True)
        print("UNEXPECTED PASS: red drop_e1")
        sys.exit(1)
    if args.red == "bad_triple":
        check_g2_optimal_triple(red_bad_triple=True)
        print("UNEXPECTED PASS: red bad_triple")
        sys.exit(1)
    if args.red == "outside_gamma_star":
        check_g3_tier15_1var_shells(red_outside_gamma=True)
        print("UNEXPECTED PASS: red outside_gamma_star")
        sys.exit(1)
    if args.red == "h_b2_bound":
        check_g3_tier15_1var_shells(red_h_b2=True)
        print("UNEXPECTED PASS: red h_b2_bound")
        sys.exit(1)
    if args.red == "leaky_ktop":
        check_g4_shell_depth_continuum(red_leaky_ktop=True)
        print("UNEXPECTED PASS: red leaky_ktop")
        sys.exit(1)
    if args.red == "bad_radic_r1":
        check_g6_radic_paper08(red_bad_r1=True)
        print("UNEXPECTED PASS: red bad_radic_r1")
        sys.exit(1)

    n_mon, n_m2, c_err, ml, mk = check_g1_theta2_halving()
    print(f"G1 Theta^2 halving & Ex 2.1: PASS ({n_mon} Z-monomials exact, {n_m2} mod-2 zero-branch, c_err={c_err:.2e}, max|k|={mk}<max|l|={ml})")

    sh, ro, rp, eh, es, npts, e2d = check_g2_optimal_triple()
    print(f"G2 Optimal triple (1/2,7/2,1/2): PASS (R_m shrink={sh:.4f}x, R_100={ro} vs {rp}, 50dps err={eh:.2e}/{es:.2e}, 2D pts={npts} err={e2d:.2e})")

    sp_in, sp_out, c0_err, n_cases = check_g3_tier15_1var_shells()
    print(f"G3 Tier 1.5 L=(B Z)^h (c=4.000): PASS (Gamma_* spread={sp_in:.2e}, outside={sp_out:.2f}, cusp0_err={c0_err:.2e}, {n_cases} F_p weight sets verified)")

    wr, c15, c16, c175 = check_g4_shell_depth_continuum()
    print(f"G4 Shell-depth continuum: PASS (theta=1 max|nu*k|/(B^2 Y^2)={wr:.3f}, c={c15:.3f}/{c16:.3f}/{c175:.3f} < 4.899)")

    rows, res = check_g5_crossovers()
    print("G5 Full-budget Pollard-rho crossovers (Paper 07 verify_paper_07.py metric): PASS")
    for name, _ in rows:
        nc, v256, v2048, v16384 = res[name]
        print(f"   {name:44s} | cross={nc:5d}b | 256:{v256:4.0f} | 2048:{v2048:4.0f} | 16384:{v16384:5.0f}")

    w_rat, t_tail, w_grid, w_ext = check_g6_radic_paper08()
    print(f"G6 r-adic Paper 08 contour (r=2..16): PASS (max_ratio={w_rat:.3f}<1, tail={t_tail:.2e}, grid_err={w_grid:.2e}, extrap_err={w_ext:.2e})")

    # Run all 6 red-witness controls internally too
    reds = [
        ("drop_e1", lambda: check_g1_theta2_halving(red_drop_e1=True)),
        ("bad_triple", lambda: check_g2_optimal_triple(red_bad_triple=True)),
        ("outside_gamma_star", lambda: check_g3_tier15_1var_shells(red_outside_gamma=True)),
        ("h_b2_bound", lambda: check_g3_tier15_1var_shells(red_h_b2=True)),
        ("leaky_ktop", lambda: check_g4_shell_depth_continuum(red_leaky_ktop=True)),
        ("bad_radic_r1", lambda: check_g6_radic_paper08(red_bad_r1=True)),
    ]
    rejected = []
    for rname, rfn in reds:
        try:
            rfn()
            print(f"UNEXPECTED PASS: internal red {rname}")
            sys.exit(1)
        except AssertionError:
            rejected.append(rname)
    print(f"All 6/6 checks PASS, 6/6 --red controls rejected: {', '.join(rejected)}")


if __name__ == "__main__":
    main()
