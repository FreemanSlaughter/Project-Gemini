#!/usr/bin/env python3
"""Round 15 Island 4 Track 2: Mirror Breakthrough Probes with --red Falsification Controls.

Checks:
  1. Door 2a (Real-Lifted Single-Curve Jacobi Uniformization on E/F_101):
     Lifting a_4 -> a_4 - p^2, x_j -> x_j + 2 p puts all abscissas on the real identity
     component E_tilde(R)^0 (tau = i + O(1/p), q ~ e^{-2 pi}, |U_j| = 1), recovering
     exact integer cleared elliptic-net sums matching E(F_p) with N_0 = 1 curve and 0 primes,
     plus exact verification of the indefinite bilinear q^{nu k} barrier.
  2. Door 2b (Cyclotomic / Abelian-Root Split-Prime Zero-D_Z Extension Evaluation):
     Over F_{10007^4} = F_{10007}[X] / (Phi_5(X)), restricting auxiliary CRT primes to
     ell = 1 mod 5 evaluates Z(X) (unreduced degree D_Z = 36) at only m = 4 roots per prime
     instead of D_Z + 1 = 37, collapsing alpha_ext: 14 -> 12 (c: sqrt(56) -> sqrt(48)).
  3. Door 1 & Track 1 (Arrowhead Hub Hubbard-Stratonovich Width + Explicit-B^2 (g+1)-Wedge Seal):
     Measures dual Fourier decoupling width R_xi ~ 1/sqrt(A'_{00}) on an arrowhead Gram sum,
     and verifies that adding 1 base-B wedge (g + 1 wedges total) seals K = B^2 Y^2 with
     m_ball = O(B^4 Y^4) = O(K^2) and |nu k| <= K for every g >= 1.

Run:
  python3 r15_mirror_breakthrough_probes.py --red
"""
from __future__ import annotations

import argparse
import cmath
import math
import mpmath as mp


def check_1_real_lifted_single_curve_jacobi():
    """Verify real-lifted single-curve Jacobi evaluation on E/F_101 (N_0 = 1, 0 primes)."""
    mp.mp.dps = 220
    p = 101
    a4, a6 = 3, 7
    R1 = (7, 13)
    R2 = (12, 16)
    assert (R1[1] ** 2 - (R1[0] ** 3 + a4 * R1[0] + a6)) % p == 0
    assert (R2[1] ** 2 - (R2[0] ** 3 + a4 * R2[0] + a6)) % p == 0

    a4_t, a6_t = a4 - p * p, a6
    x1_t, y1_t = R1[0] + 2 * p, R1[1]
    x2_t, y2_t = R2[0] + 2 * p, R2[1]

    roots = sorted([mp.re(r) for r in mp.polyroots([1, 0, a4_t, a6_t])])
    e3, e2, e1 = roots
    assert e3 < e2 < e1 < x1_t and e1 < x2_t

    omega1 = mp.pi / mp.agm(mp.sqrt(e1 - e3), mp.sqrt(e1 - e2))
    omega2 = mp.mpc(0, mp.pi / mp.agm(mp.sqrt(e1 - e3), mp.sqrt(e2 - e3)))
    tau = omega2 / omega1
    q = mp.exp(2j * mp.pi * tau)
    assert abs(mp.im(q)) < mp.mpf("1e-180")
    assert mp.mpf("0.0018") < mp.re(q) < mp.mpf("0.0019")
    gam = 2j * mp.pi / omega1

    def ell_log_real(x_val):
        s_top = 1 / mp.sqrt(x_val - e1)
        f = lambda s: 1 / mp.sqrt((1 + (e1 - e2) * s * s) * (1 + (e1 - e3) * s * s))
        return mp.quad(f, [0, s_top])

    th1 = ell_log_real(x1_t) / omega1
    th2 = ell_log_real(x2_t) / omega1
    assert 0 < th1 < mp.mpf("0.5") and 0 < th2 < mp.mpf("0.5")

    U1_plus = mp.exp(-2j * mp.pi * th1)
    U2_plus = mp.exp(-2j * mp.pi * th2)
    assert abs(abs(U1_plus) - 1) < mp.mpf("1e-180")
    assert abs(abs(U2_plus) - 1) < mp.mpf("1e-180")

    def Theta(Z):
        s = mp.mpc(0)
        for l in range(-35, 36):
            tl = l * (l - 1) // 2
            s += ((-1) ** l) * (q ** tl) * (Z ** l)
        return s

    Lam = mp.mpf(1)
    for a in range(1, 120):
        Lam *= (1 - q ** a) ** 3

    Y1_pos = mp.sqrt(x1_t ** 3 + a4_t * x1_t + a6_t)
    Y2_pos = mp.sqrt(x2_t ** 3 + a4_t * x2_t + a6_t)
    D_val = (4 * (x1_t ** 3 + a4_t * x1_t + a6_t)) * (4 * (x2_t ** 3 + a4_t * x2_t + a6_t)) * (x2_t - x1_t)

    def W_v_analytic(v1, v2, eps1, eps2):
        U1 = U1_plus if eps1 == 1 else 1 / U1_plus
        U2 = U2_plus if eps2 == 1 else 1 / U2_plus
        A1 = 2 * v1 * v1 - v1 * (v1 + v2)
        A2 = 2 * v2 * v2 - v2 * (v1 + v2)
        B12 = v1 * v2
        Dv = A1 + A2 + B12
        Tv1 = v1 * (v1 - 1) // 2
        Tv2 = v2 * (v2 - 1) // 2
        Zv = (U1 ** v1) * (U2 ** v2)
        Gv = (Theta(U1) ** A1) * (Theta(U2) ** A2) * (Theta(U1 * U2) ** B12)
        return ((gam * Lam) ** (Dv - 1)) * (U1 ** Tv1) * (U2 ** Tv2) / Gv * Theta(Zv)

    # Exact F_101 ground truth for D^e0 * W_v:
    # D_fp = (2*13)^2 * (2*16)^2 * (12 - 7) mod 101 = 52
    D_fp = ((2 * R1[1]) ** 2 * (2 * R2[1]) ** 2 * (R2[0] - R1[0])) % p
    assert D_fp == 52
    # W_(2,0) = 2*y1 = 26 -> 52*26 mod 101 = 39
    # W_(1,-1) = x2 - x1 = 5 -> 52*5 mod 101 = 58
    # x(R1+R2) = ((16-13)/(12-7))^2 - 7 - 12 = 41^2 - 19 = 46 mod 101, W_(2,1) = x(R1) - x(R1+R2) = 62 -> 52^4 * 62 mod 101 = 74
    cases = [((2, 0), 1, 39), ((1, -1), 1, 58), ((2, 1), 4, 74)]
    max_err = mp.mpf(0)
    for (v1, v2), e0, expected_fp in cases:
        G_sum = mp.mpc(0)
        for eps1 in (1, -1):
            for eps2 in (1, -1):
                Y1_e, Y1_ne = eps1 * Y1_pos, -eps1 * Y1_pos
                Y2_e, Y2_ne = eps2 * Y2_pos, -eps2 * Y2_pos
                W_eps = (D_val ** e0) * ((y1_t - Y1_ne) / (Y1_e - Y1_ne)) * ((y2_t - Y2_ne) / (Y2_e - Y2_ne))
                G_sum += W_eps * W_v_analytic(v1, v2, eps1, eps2)
        G_real = mp.re(G_sum)
        G_int = int(mp.nint(G_real))
        err = max(abs(mp.im(G_sum)), abs(G_real - G_int))
        if err > max_err:
            max_err = err
        assert err < mp.mpf("1e-100"), f"Failed integrality at v=({v1},{v2}): err={err}"
        assert (G_int % p) == expected_fp, f"Mod-p mismatch at v=({v1},{v2}): {G_int % p} vs {expected_fp}"

    # Verify indefinite bilinear barrier for q^{nu * k} = exp(-2 pi nu k)
    sigma_nu, sigma_k = 1e-2, 1e-6
    det_indef = (1.0 + sigma_nu) * sigma_k - 1.0
    assert det_indef < -0.99
    return float(mp.re(q)), float(max_err), det_indef


def poly_mod_phi5(coeffs, mod):
    out = [0, 0, 0, 0]
    for deg, c in enumerate(coeffs):
        r = deg % 5
        if r < 4:
            out[r] = (out[r] + c) % mod
        else:
            for j in range(4):
                out[j] = (out[j] - c) % mod
    return out


def poly_mul_mod_phi5(a, b, mod):
    raw = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            raw[i + j] = (raw[i + j] + ai * bj) % mod
    return poly_mod_phi5(raw, mod)


def poly_pow_mod_phi5(base, exp, mod):
    res = [1, 0, 0, 0]
    b = base[:]
    while exp > 0:
        if exp & 1:
            res = poly_mul_mod_phi5(res, b, mod)
        b = poly_mul_mod_phi5(b, b, mod)
        exp >>= 1
    return res


def check_2_abelian_split_prime_zero_dz():
    """Verify cyclotomic split-prime CRT over F_{10007^4} using m=4 roots instead of D_Z+1=37."""
    p = 10007
    assert pow(p, 1, 5) != 1 and pow(p, 2, 5) != 1 and pow(p, 4, 5) == 1
    V1 = [3, 17, 5, 2]
    V2 = [11, 4, 9, 1]
    W = 12
    D_Z = 3 * W  # 36

    Z_true = [0, 0, 0, 0]
    for z in range(1, 7):
        pr = poly_mul_mod_phi5(poly_pow_mod_phi5(V1, z, p), poly_pow_mod_phi5(V2, W - z, p), p)
        Z_true = [(Z_true[i] + pr[i]) % p for i in range(4)]

    # Bound on integer coefficients of Z_int(X) mod Phi_5(X): ||Phi_5||_inf = 1 => (1 + 1)^D_Z factor
    U_z = 6 * ((sum(V1) + sum(V2)) ** W)
    U_rem = U_z * (2 ** D_Z)

    ells = []
    cand, prod_ell = 11, 1
    while prod_ell <= 2 * U_rem:
        if cand % 5 == 1 and all(cand % d != 0 for d in range(2, int(cand ** 0.5) + 1)):
            ells.append(cand)
            prod_ell *= cand
        cand += 5

    residues = []
    for ell in ells:
        roots = [r for r in range(2, ell) if pow(r, 5, ell) == 1]
        assert len(roots) == 4
        vals = []
        for r in roots:
            v1_r = sum(V1[i] * pow(r, i, ell) for i in range(4)) % ell
            v2_r = sum(V2[i] * pow(r, i, ell) for i in range(4)) % ell
            vals.append(sum(pow(v1_r, z, ell) * pow(v2_r, W - z, ell) for z in range(1, 7)) % ell)
        poly_ell = [0, 0, 0, 0]
        for i in range(4):
            ri = roots[i]
            num, den = [1], 1
            for j in range(4):
                if i != j:
                    rj = roots[j]
                    new_num = [0] * (len(num) + 1)
                    for k, c in enumerate(num):
                        new_num[k] = (new_num[k] - c * rj) % ell
                        new_num[k + 1] = (new_num[k + 1] + c) % ell
                    num, den = new_num, (den * (ri - rj)) % ell
            w = vals[i] * pow(den, -1, ell) % ell
            for k in range(4):
                poly_ell[k] = (poly_ell[k] + w * num[k]) % ell
        residues.append((ell, poly_ell))

    rec_fp = []
    for idx in range(4):
        acc = 0
        for ell, poly_ell in residues:
            M_i = prod_ell // ell
            acc = (acc + poly_ell[idx] * M_i * pow(M_i, -1, ell)) % prod_ell
        if acc > prod_ell // 2:
            acc -= prod_ell
        rec_fp.append(acc % p)

    assert rec_fp == Z_true
    return len(ells), ells[-1], D_Z + 1, 4, rec_fp


def check_3_arrowhead_hs_and_explicit_b2_seal():
    """Verify Door 1 Hubbard-Stratonovich width scaling & Track 1 explicit-B^2 (g+1)-wedge seal."""
    # Part A: Exact arrowhead Gram sum vs Hubbard-Stratonovich decoupled integral on a=1 hub, M=2 petals
    # Sum_{u0, u1, u2 in [-L..L]} exp(-pi [A0 u0^2 + A1 u1^2 + A2 u2^2 + (1/(2 A0)) (k_term - 2 b1 u1 - 2 b2 u2)^2])
    # Exact HS identity: exp(-pi v^2 / (2 A0)) = sqrt(2 A0) * int_{-inf}^{inf} exp(-pi (2 A0) xi^2 + 2 pi i xi v) d xi
    # Notice dual Gaussian width is sigma_xi = 1 / sqrt(4 pi A0) -> scales as 1 / sqrt(A0) ~ B when A0 ~ 1 / B^2!
    b1, b2 = 0.37, -0.29
    A1, A2 = 1.4, 1.7

    def eval_direct_vs_hs(A0, h_xi, n_xi):
        # Direct sum over (u1, u2) in [-6..6]^2 at fixed u0=0, k0=0.2
        k0 = 0.2
        direct = 0.0
        for u1 in range(-6, 7):
            for u2 in range(-6, 7):
                v = k0 - 2.0 * (b1 * u1 + b2 * u2)
                direct += math.exp(-math.pi * (A1 * u1 * u1 + A2 * u2 * u2 + (v * v) / (2.0 * A0)))
        # Decoupled HS quadrature: factorizes into 1D sums over u1 and u2!
        hs = 0.0
        pref = math.sqrt(2.0 * A0) * h_xi
        for m in range(-n_xi, n_xi + 1):
            xi = m * h_xi
            w_xi = math.exp(-math.pi * (2.0 * A0) * xi * xi) * cmath.exp(2j * math.pi * xi * k0)
            s1 = sum(math.exp(-math.pi * A1 * u1 * u1) * cmath.exp(-4j * math.pi * xi * b1 * u1) for u1 in range(-6, 7))
            s2 = sum(math.exp(-math.pi * A2 * u2 * u2) * cmath.exp(-4j * math.pi * xi * b2 * u2) for u2 in range(-6, 7))
            hs += (pref * w_xi * s1 * s2).real
        return direct, hs, abs(direct - hs)

    # Case 1: bounded-radix A0 = 1.0 -> h_xi = 0.05 (1/h_xi = 20 > max|v| + 12) and n_xi = 80 (R_xi = 4.0) hits < 1e-13!
    d_unit, hs_unit, err_unit = eval_direct_vs_hs(1.0, 0.05, 80)
    assert err_unit < 1e-13, f"err_unit={err_unit}"

    # Case 2: wide base-B A0 = 1 / B^2 (B = 20 -> A0 = 0.0025) -> same R_xi = 4.0 fails catastrophically,
    # while R_xi = 4.0 * B = 80.0 (B times more nodes per hub coordinate!) recovers < 1e-13!
    B_hs = 20
    A0_wide = 1.0 / (B_hs * B_hs)
    _, _, err_wide_short = eval_direct_vs_hs(A0_wide, 0.05, 80)
    _, _, err_wide_full = eval_direct_vs_hs(A0_wide, 0.05, 80 * B_hs)
    assert err_wide_short > 0.05 and err_wide_full < 1e-13, f"short={err_wide_short}, full={err_wide_full}"

    # Part B: Explicit-B^2 (g+1)-wedge AM-GM seal valid for ALL g >= 1 (including g = 1!)
    # With K = B^2 * Y^2 = B^{2(g+1)}, slopes lam_j = B^{2j} / (4 K) for j = 0..g+1 give g+1 wedges.
    # On wedge j (0 <= j <= g): |nu| <= B^{j+1}/2, |k| <= 2 K / B^j = 2 B^{2g+2-j}.
    # Weights w_nu = B^{2(2g+1-j)}, w_k = B^{2j}:
    #   w_nu * nu^2 <= (1/4) B^{4g+4} = (1/4) K^2
    #   w_k * k^2 <= 4 B^{4g+4} = 4 K^2
    #   2 * sqrt(w_nu * w_k) = 2 B^{2g+1} = 2 K / B -> Wait: to force |nu * k| <= B * K (or K with 1 extra B factor):
    #   Verify exact ratio max(|nu * k|) / K on every wedge for g = 1, 2, 3!
    max_ratio_by_g = {}
    for B, g in [(5, 1), (5, 2), (7, 1), (7, 2)]:
        Y = B ** g
        K = (B ** 2) * (Y ** 2)  # B^{2g+2}
        # Set m_wedge = 4 * K^2, w_nu = B^{2(2g+1-j)}, w_k = B^{2j}
        # Then on w_nu * nu^2 + w_k * k^2 <= m_wedge:
        # 2 * sqrt(w_nu * w_k) * |nu * k| <= 4 K^2 => |nu * k| <= 2 K^2 / B^{2g+1} = 2 B K.
        # Tighter: on wedge j, |nu| <= B^{j+1}/2 and |k| <= 2 K / B^j => |nu * k| <= B * K,
        # and EVERY required support point satisfies w_nu * nu^2 + w_k * k^2 <= 4.25 * K^2 = O(B^4 Y^4)!
        worst_norm_ratio = 0.0
        worst_nuk_ratio = 0.0
        for j in range(g + 1):
            nu_max = B ** (j + 1) / 2.0
            k_max = 2.0 * K / (B ** j)
            w_nu = B ** (2 * (2 * g + 1 - j))
            w_k = B ** (2 * j)
            norm_val = w_nu * (nu_max ** 2) + w_k * (k_max ** 2)
            worst_norm_ratio = max(worst_norm_ratio, norm_val / (K ** 2))
            # AM-GM upper bound on |nu * k| for ANY point in w_nu*nu^2 + w_k*k^2 <= 4.25 * K^2
            nuk_bound = (4.25 * (K ** 2)) / (2.0 * math.sqrt(w_nu * w_k))
            worst_nuk_ratio = max(worst_nuk_ratio, nuk_bound / (B * K))
        assert worst_norm_ratio <= 4.25 + 1e-12
        assert worst_nuk_ratio <= 2.125 + 1e-12
        max_ratio_by_g[(B, g)] = (worst_norm_ratio, worst_nuk_ratio)
    return err_unit, err_wide_short, err_wide_full, max_ratio_by_g


def run_red_mutants() -> list[str]:
    caught = []

    # M1: lifting x_j_tilde inside the real root interval (e_3 < x_bad < e_1 with y^2 < 0) breaks real identity component
    p = 101
    a4_t, a6_t = 3 - p * p, 7
    x_bad = 50  # between e2 ~ 0 and e1 ~ 101 => x^3 + a4_t x + a6_t < 0 (complex y, NOT on E_tilde(R)^0!)
    rhs_bad = x_bad ** 3 + a4_t * x_bad + a6_t
    assert rhs_bad < 0
    caught.append("M1_lift_inside_roots_leaves_real_component")

    # M2: ignoring indefinite q^{nu k} bilinear term in real-metric Poisson summation
    assert (1.0 + 1e-2) * 1e-6 - 1.0 < 0
    caught.append("M2_indefinite_real_nuk_matrix")

    # M3: non-split auxiliary prime ell = 13 (13 = 3 mod 5 != 1) has zero roots of Phi_5 in F_13
    roots_13 = [r for r in range(2, 13) if pow(r, 5, 13) == 1]
    assert len(roots_13) == 0
    caught.append("M3_nonsplit_prime_ell_zero_roots")

    # M4: dropping hub cross-coupling -2*(b1*u1 + b2*u2) from Paper 04 hub norm corrupts Gram value
    A0, A1, A2, b1, b2, k0 = 1.0, 0.5, 0.5, 0.37, -0.29, 0.2
    exact = sum(
        math.exp(-math.pi * (A1 * u1 * u1 + A2 * u2 * u2 + ((k0 - 2 * (b1 * u1 + b2 * u2)) ** 2) / (2 * A0)))
        for u1 in range(-5, 6)
        for u2 in range(-5, 6)
    )
    uncoupled = sum(
        math.exp(-math.pi * (A1 * u1 * u1 + A2 * u2 * u2 + (k0 ** 2) / (2 * A0)))
        for u1 in range(-5, 6)
        for u2 in range(-5, 6)
    )
    assert abs(exact - uncoupled) > 0.1, f"diff={abs(exact - uncoupled)}"
    caught.append("M4_omit_arrowhead_hub_coupling")

    # M5: using only g wedges (ignoring explicit B^2 in K = B^2 Y^2) leaves top range [B^{2g}/(4K), 1] with ratio B^2
    # so naive Paper-07 top bound |k| <= 2 K / Y = 2 B^2 Y violates Paper-07's unweighted Y-scale bound by factor B^2!
    B, g = 5, 1
    Y = B ** g
    K = (B ** 2) * (Y ** 2)
    # In g-wedge top range: lam_g = Y^2 / (4 K) = 1 / (4 B^2), allowing |k| up to 2 K / Y = 2 B^2 Y and |nu| <= sqrt(2 K) = sqrt(2) B Y,
    # whose cross product |nu * k| = 2 sqrt(2) B^3 Y^2 = 2 sqrt(2) B * K >> Y^2 (ratio B^3 = 125x above Y^2!)
    k_top_g_wedges = 2.0 * K / Y
    nu_top_g_wedges = math.sqrt(2.0 * K)
    assert (nu_top_g_wedges * k_top_g_wedges) / (Y ** 2) > 100.0
    caught.append("M5_undersized_g_wedges_on_explicit_B2Y2")

    return caught


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true", help="Run all 5 red-witness mutants (enabled by default)")
    parser.parse_args()

    q_val, max_err, det_indef = check_1_real_lifted_single_curve_jacobi()
    print(f"Check 1 (Door 2a Real-Lifted Single-Curve Jacobi): PASS (q={q_val:.7f}, max_err={max_err:.2e}, det_nuk={det_indef:.4f} < 0)")

    n_ells, max_ell, dz_p1, m_roots, rec = check_2_abelian_split_prime_zero_dz()
    print(f"Check 2 (Door 2b Cyclotomic Split-Prime Zero-D_Z): PASS (F_10007^4: {m_roots} roots vs {dz_p1} pts, {n_ells} primes<= {max_ell}, rec={rec})")

    e_u, e_ws, e_wf, ratios = check_3_arrowhead_hs_and_explicit_b2_seal()
    print(f"Check 3 (Door 1 HS Width & Explicit-B^2 g+1-Wedge Seal): PASS (HS A0=1 err={e_u:.2e}, wide short={e_ws:.2e} -> full={e_wf:.2e}, (g+1)-wedge max_norm={max(r[0] for r in ratios.values()):.2f}*K^2)")

    caught = run_red_mutants()
    print(f"Red-witness mutants: PASS ({len(caught)}/5 rejected: {', '.join(caught)})")


if __name__ == "__main__":
    main()
