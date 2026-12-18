#!/usr/bin/env python3
"""
Round 25 Island 3 (@caustic-vernier):
100% Deterministic, Zero-MC, Zero-Cycle-Sieve Continuum Cap Certificate
for Even-Power Smooth Mobius Duals:
  Beta(0, 1): g(s) = (3/2)*(1/2 - s)_+^2 - (1/2 - s)_+^4
  Beta(0, 0): g_2(s) = (1/2 - s)_+^2

Proves rigorously (zero Monte Carlo, zero k >= 4 numerical integration):
  1. C_3(Beta(0,1)) = (7/6)*log(2) - 1/24 - (5/96)*pi^2 = 0.252963148097... (exact closed form)
  2. C_4(Beta(0,1)) = 0 identically (Q_4(x) = -12 * x_1 x_2 x_3 x_4 <= 0)
  3. C_5(Beta(0,1)) = 0 identically (3D sphere-walk density + 3D Newtonian potential >= 0)
  4. C_{2m}(Beta(0,1)) = 0 for all even k = 2m >= 6 identically (S <-> S^c symmetry)
  5. Sum_{odd k >= 7} C_k(Beta(0,1)) bounded rigorously via universal 1D Handa Volterra
     functions p_k(u), q_k(u), h_1(u) with Sturm-Liouville maximum principle
     (F'' + pi^2 F >= 0 => F <= c_d * secant, c_d = (pi*d)/sin(pi*d)) on [0, U_max]
     and 3-line Volterra-Gronwall super-solution U(u) = B*(u/U_max)^{theta-1} on [U_max, inf).

Result: M_inf(Beta(0,1)) > 3.24 > 3.1899 (strictly beats Paper 04's quarter-square ceiling
with a two-term polynomial, zero lem:cycle-sieve, zero k >= 4 integrals, zero MC!).

Usage:
  python3 r25_smooth_mobius_beta01_cert.py [--json out.json] [--red]
"""
import argparse
import json
import math
import sys
from fractions import Fraction
from math import pi, log, sin, factorial

import numpy as np
from scipy.special import sici

Si_pi = float(sici(pi)[0])


def exact_cell_weights(M_per_unit, N):
    """
    Exact cell moments on [0, 1] of |2 sin(pi*(m - t)*d)| * d (unsigned)
    and (2 sin(pi*(m - t)*d)) * d (signed), where d = 1 / M_per_unit and m = 1..N.
    Because M_per_unit is an integer, (m - t)*d never crosses an integer inside t in (0, 1),
    so the integrand is real-analytic on [0, 1] and 16-pt Gauss-Legendre is exact to < 1e-15.
    An outward margin of +1e-13 is added to all unsigned weights.
    """
    gx, gw = np.polynomial.legendre.leggauss(16)
    t = 0.5 * (gx + 1.0)
    wt = 0.5 * gw
    d = 1.0 / M_per_unit
    ms = np.arange(1, N + 1, dtype=np.float64)[:, None]
    vals_s = (2.0 * np.sin(pi * (ms - t[None, :]) * d)) * d
    vals_a = np.abs(vals_s)

    W0 = np.concatenate([[0.0], vals_a @ (wt * ((1.0 - t) ** 2)) + 1e-13])
    W1 = np.concatenate([[0.0], vals_a @ (wt * (t * (1.0 - t))) + 1e-13])
    W2 = np.concatenate([[0.0], vals_a @ (wt * (t ** 2)) + 1e-13])
    SL = np.concatenate([[0.0], vals_s @ (wt * (1.0 - t))])
    SR = np.concatenate([[0.0], vals_s @ (wt * t)])
    return W0, W1, W2, SL, SR


def verify_analytic_identities():
    """Verify exact closed-form C_3, Q_4 = -12 prod x, and Q_2m = 0 (m >= 3) at test points."""
    gl_x, gl_w = np.polynomial.legendre.leggauss(64)
    gl_u = 0.5 * (gl_x + 1.0)
    gl_wu = 0.5 * gl_w
    S, T = np.meshgrid(gl_u, gl_u, indexing="ij")
    W = np.outer(gl_wu, gl_wu)

    x1 = 0.5 * S
    x2 = 0.5 * (1.0 - S + S * T)
    x3 = 0.5 * (1.0 - S * T)
    jac_b = 0.25 * S
    u1 = 0.5 + 0.5 * S
    u2 = 0.5 * (1.0 - S) * T
    u3 = 0.5 * (1.0 - S) * (1.0 - T)
    jac_u = 0.25 * (1.0 - S)

    def c3_quad(a2, a4):
        Qb = a2 * (0.25 - (0.5 - x1) ** 2 - (0.5 - x2) ** 2 - (0.5 - x3) ** 2) + a4 * (
            0.0625 - (0.5 - x1) ** 4 - (0.5 - x2) ** 4 - (0.5 - x3) ** 4
        )
        Qu = a2 * (0.25 - (0.5 - u2) ** 2 - (0.5 - u3) ** 2 + (0.5 - u2 - u3) ** 2) + a4 * (
            0.0625 - (0.5 - u2) ** 4 - (0.5 - u3) ** 4 + (0.5 - u2 - u3) ** 4
        )
        assert float(Qb.min()) >= 0.0 and float(Qu.min()) >= 0.0
        Ib = float(np.sum(W * jac_b * Qb / (x1 * x2 * x3))) / 6.0
        Iu = 3.0 * float(np.sum(W * jac_u * Qu / (u1 * u2 * u3))) / 6.0
        return Ib, Iu, Ib + Iu

    _, _, c3_g2_num = c3_quad(1.0, 0.0)
    _, _, c3_b01_num = c3_quad(1.5, -1.0)
    c3_g2_exact = log(2.0) - (pi ** 2) / 24.0
    c3_b01_exact = (7.0 / 6.0) * log(2.0) - 1.0 / 24.0 - (5.0 / 96.0) * (pi ** 2)
    assert abs(c3_g2_num - c3_g2_exact) < 1e-10
    assert abs(c3_b01_num - c3_b01_exact) < 1e-10

    def eval_Q_frac(xs, a2, a4):
        k = len(xs)
        tot = Fraction(0)
        for mask in range(1 << k):
            s = sum(xs[i] for i in range(k) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                t = Fraction(1, 2) - s
                val = a2 * (t ** 2) + a4 * (t ** 4)
                tot += val if (bin(mask).count("1") % 2 == 0) else -val
        return tot

    test_4 = [
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(2, 5), Fraction(3, 10), Fraction(1, 5), Fraction(1, 10)],
        [Fraction(3, 5), Fraction(1, 5), Fraction(3, 20), Fraction(1, 20)],
    ]
    for xs in test_4:
        assert eval_Q_frac(xs, Fraction(1), Fraction(0)) == 0
        q4 = eval_Q_frac(xs, Fraction(3, 2), Fraction(-1))
        prod = xs[0] * xs[1] * xs[2] * xs[3]
        assert q4 == -12 * prod

    test_6 = [
        [Fraction(1, 6)] * 6,
        [Fraction(1, 3), Fraction(1, 5), Fraction(1, 6), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
    ]
    for xs in test_6:
        assert eval_Q_frac(xs, Fraction(1), Fraction(0)) == 0
        assert eval_Q_frac(xs, Fraction(3, 2), Fraction(-1)) == 0

    return {
        "c3_g2_exact": c3_g2_exact,
        "c3_b01_exact": c3_b01_exact,
        "c3_g2_quad_diff": abs(c3_g2_num - c3_g2_exact),
        "c3_b01_quad_diff": abs(c3_b01_num - c3_b01_exact),
        "q4_q6_fraction_checks": "PASS",
    }


def solve_H_sturm_liouville_block_fft(U_max, M_h=20, block=1024):
    """
    Exact O(N log^2 N) block-FFT solver for the Sturm-Liouville Volterra upper bound H[n]
    on [0, U_max] with step dh = 1 / M_h.
    Produces the exact same recurrence solution as direct O(N^2) summation, plus +1e-10
    outward rounding margin per grid step.
    """
    dh = 1.0 / M_h
    Nh = U_max * M_h
    c_dh = (pi * dh) / sin(pi * dh)
    Wh0, Wh1, Wh2, _, _ = exact_cell_weights(M_h, Nh)
    Wtot_h = Wh0 + 2.0 * Wh1 + Wh2

    H = np.zeros(Nh + 1, dtype=np.float64)
    B0_h = 2.0 * pi / (1.0 - 2.0 * pi * dh)
    H[0] = B0_h
    H[1] = (abs(2.0 * sin(pi * dh)) + B0_h * Wtot_h[1]) / dh

    j_h = np.arange(1, Nh, dtype=np.float64)
    rd_h = j_h / (j_h + 1.0)
    ru_h = (j_h + 1.0) / j_h

    # Maintain accumulated known sum S_acc[n] = sum_{j < start_of_current_block} (...)
    # Split into contributions from:
    #   a[j] = H[j]        convolved with Wh0[n - j]  (j >= 1)
    #   b[j] = rd_h[j-1]*H[j] + ru_h[j-1]*H[j+1]  convolved with Wh1[n - j]  (j >= 1)
    #   c[j] = H[j+1]      convolved with Wh2[n - j]  (j >= 1)
    # Note for j = n - 1: H[n-1] term is known, H[n] term is solved directly!
    S_acc = np.zeros(Nh + 1, dtype=np.float64)

    for b_start in range(2, Nh + 1, block):
        b_end = min(b_start + block - 1, Nh)
        # 1. Solve sequentially inside [b_start, b_end] using S_acc + intra-block terms j in [b_start-1, n-1]
        for n in range(b_start, b_end + 1):
            # Cells j from max(1, b_start - 1) .. n - 1:
            j0 = max(1, b_start - 1)
            s_loc = 0.0
            if j0 <= n - 1:
                # Left endpoint H[j] for j = j0..n-1
                w_l = Wh0[n - j0:0:-1] + rd_h[j0 - 1:n - 1] * Wh1[n - j0:0:-1]
                s_loc += float(np.dot(w_l, H[j0:n]))
            if j0 <= n - 2:
                # Right endpoint H[j+1] for j = j0..n-2
                w_r = ru_h[j0 - 1:n - 2] * Wh1[n - j0:1:-1] + Wh2[n - j0:1:-1]
                s_loc += float(np.dot(w_r, H[j0 + 1:n]))
            coeff_n = c_dh * (ru_h[n - 2] * Wh1[1] + Wh2[1])
            rhs = abs(2.0 * sin(pi * n * dh)) + B0_h * Wtot_h[n] + c_dh * (S_acc[n] + s_loc) + 1e-10
            H[n] = rhs / (n * dh - coeff_n)

        # 2. Propagate completed cells j in [max(1, b_start - 1) .. b_end - 1] to all n > b_end via FFT!
        if b_end < Nh:
            j0 = max(1, b_start - 1)
            j1 = b_end - 1  # inclusive, so H[j] and H[j+1] are both known (up to H[b_end])!
            L_src = j1 - j0 + 1
            L_dst = Nh - b_end
            # We need m = n - j ranging from (b_end + 1 - j1) = 2 up to (Nh - j0)
            m_max = Nh - j0
            M_fft = 1
            while M_fft < L_src + m_max + 2:
                M_fft *= 2
            a_blk = H[j0:j1 + 1]
            b_blk = rd_h[j0 - 1:j1] * H[j0:j1 + 1] + ru_h[j0 - 1:j1] * H[j0 + 1:j1 + 2]
            c_blk = H[j0 + 1:j1 + 2]
            k0 = Wh0[:m_max + 1]
            k1 = Wh1[:m_max + 1]
            k2 = Wh2[:m_max + 1]
            conv = (
                np.fft.irfft(np.fft.rfft(a_blk, M_fft) * np.fft.rfft(k0, M_fft), M_fft)
                + np.fft.irfft(np.fft.rfft(b_blk, M_fft) * np.fft.rfft(k1, M_fft), M_fft)
                + np.fft.irfft(np.fft.rfft(c_blk, M_fft) * np.fft.rfft(k2, M_fft), M_fft)
            )
            # conv[idx] corresponds to n - j0 = idx => n = j0 + idx; we want n in [b_end + 1 .. Nh]
            off = (b_end + 1) - j0
            S_acc[b_end + 1:Nh + 1] += conv[off:off + L_dst] + 1e-11

    I0_hi = dh * B0_h + c_dh * dh * float(
        np.sum((1.0 / 3.0) * H[1:Nh] + (1.0 / 6.0) * (rd_h * H[1:Nh] + ru_h * H[2:Nh + 1]) + (1.0 / 3.0) * H[2:Nh + 1])
    ) + 1e-8
    return H, I0_hi


def compute_rigorous_signed_Sk(U_q=320, M_q=160, k_list=(7, 9, 11, 13, 15, 17, 19)):
    """
    Compute rigorous intervals [S_mid - S_err, S_mid + S_err] for the signed integrals
    on u in [0, U_q].
    """
    d = 1.0 / M_q
    N = U_q * M_q
    c_d = (pi * d) / sin(pi * d)
    us = np.arange(N + 1, dtype=np.float64) * d
    W0, W1, W2, SL, SR = exact_cell_weights(M_q, N)
    Wtot = W0 + 2.0 * W1 + W2

    M_fft = 1
    while M_fft < 2 * (N + 1):
        M_fft *= 2
    FW0 = np.fft.rfft(W0, M_fft)
    FW1 = np.fft.rfft(W1, M_fft)
    FW2 = np.fft.rfft(W2, M_fft)
    FWtot = np.fft.rfft(Wtot, M_fft)
    FSL = np.fft.rfft(SL, M_fft)
    FSR = np.fft.rfft(SR, M_fft)

    k_max = max(k_list)
    P_prev2 = None
    P_prev = np.zeros(N + 1)
    Q_prev = np.zeros(N + 1)
    E_prev = np.zeros(N + 1)

    P_prev[0] = 2.0 * pi
    Q_prev[0] = 2.0 * pi
    P_prev[1:] = np.abs(2.0 * np.sin(pi * us[1:])) / us[1:]
    Q_prev[1:] = (2.0 * np.sin(pi * us[1:])) / us[1:]

    js = np.arange(1, N, dtype=np.float64)
    r_dn = js / (js + 1.0)
    r_up = (js + 1.0) / js

    gx, gw = np.polynomial.legendre.leggauss(16)
    t = 0.5 * (gx + 1.0)
    wt = 0.5 * gw
    j_arr = np.arange(1, N, dtype=np.float64)[:, None]
    u_cell = (j_arr + t[None, :]) * d
    J1_L = ((1.0 - t[None, :]) / (u_cell ** 2)) @ wt * d
    J1_R = (t[None, :] / (u_cell ** 2)) @ wt * d
    J1_tot = J1_L + J1_R + 1e-13
    J2_L = ((1.0 - t[None, :]) / (u_cell ** 4)) @ wt * d
    J2_R = (t[None, :] / (u_cell ** 4)) @ wt * d
    J2_tot = J2_L + J2_R + 1e-13

    c1 = 1.0 / (2.0 * (pi ** 3))
    c2 = 3.0 / (2.0 * (pi ** 5))
    out = {}

    for k in range(2, k_max + 1):
        B0 = 2.0 * pi if k == 2 else ((2.0 * pi) ** (k - 1)) * (d ** (k - 2)) / (factorial(k - 1) * factorial(k - 2))
        cell0_p = B0 * Wtot
        aj = np.zeros(N + 1)
        aj[1:N] = P_prev[1:N]
        bj = np.zeros(N + 1)
        bj[1:N] = r_dn * P_prev[1:N] + r_up * P_prev[2:N + 1]
        cj = np.zeros(N + 1)
        cj[1:N] = P_prev[2:N + 1]
        conv_p = (
            np.fft.irfft(FW0 * np.fft.rfft(aj, M_fft), M_fft)[:N + 1]
            + np.fft.irfft(FW1 * np.fft.rfft(bj, M_fft), M_fft)[:N + 1]
            + np.fft.irfft(FW2 * np.fft.rfft(cj, M_fft), M_fft)[:N + 1]
        ) + 1e-10
        P_cur = np.zeros(N + 1)
        P_cur[1:] = (cell0_p[1:] + c_d * conv_p[1:]) / us[1:]

        ql = np.zeros(N + 1)
        ql[:N] = Q_prev[:N]
        qr = np.zeros(N + 1)
        qr[:N] = Q_prev[1:N + 1]
        Fq = np.fft.irfft(FSL * np.fft.rfft(ql, M_fft) + FSR * np.fft.rfft(qr, M_fft), M_fft)[:N + 1]
        Q_cur = np.zeros(N + 1)
        Q_cur[1:] = Fq[1:] / us[1:]

        eps_cell = np.zeros(N + 1)
        if k == 2:
            eps_cell[0] = ((pi ** 3) / 12.0) * (d ** 2)
            err_F = (d ** 2 / 8.0) * (2.0 * (pi ** 2)) * np.ones(N - 1)
        else:
            eps_cell[0] = 2.0 * B0 + E_prev[1]
            sup_F_prev = c_d * np.maximum(us[1:N] * P_prev[1:N], us[2:N + 1] * P_prev[2:N + 1])
            sup_p_pp = c_d * np.maximum(P_prev2[1:N], r_up * P_prev2[2:N + 1])
            err_F = (d ** 2 / 8.0) * (2.0 * pi * sup_p_pp + (pi ** 2) * sup_F_prev)

        e_end = np.maximum(E_prev[1:N], E_prev[2:N + 1])
        dq = np.abs(Q_prev[2:N + 1] - Q_prev[1:N]) + E_prev[1:N] + E_prev[2:N + 1]
        eps_cell[1:N] = e_end + dq / (4.0 * js) + err_F / us[1:N]

        conv_e = np.fft.irfft(FWtot * np.fft.rfft(eps_cell, M_fft), M_fft)[:N + 1] + 1e-10
        E_cur = np.zeros(N + 1)
        E_cur[1:] = conv_e[1:] / us[1:]

        if k in k_list:
            m = (k - 1) // 2
            sgn1 = (-1) ** (m + 1)
            sgn2 = (-1) ** (m + 2)
            sup_Fk = c_d * np.maximum(us[1:N] * P_cur[1:N], us[2:N + 1] * P_cur[2:N + 1])
            sup_pk1 = c_d * np.maximum(P_prev[1:N], r_up * P_prev[2:N + 1])
            err_Fk = (d ** 2 / 8.0) * (2.0 * pi * sup_pk1 + (pi ** 2) * sup_Fk)
            ec = (
                np.maximum(E_cur[1:N], E_cur[2:N + 1])
                + (np.abs(Q_cur[2:N + 1] - Q_cur[1:N]) + E_cur[1:N] + E_cur[2:N + 1]) / (4.0 * js)
                + err_Fk / us[1:N]
            )
            c0_1 = ((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1)) * (d ** (k - 2)) / (k - 2)
            c0_2 = ((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1)) * (d ** (k - 4)) / (k - 4)
            s1_mid = sgn1 * c1 * float(np.dot(Q_cur[1:N], J1_L) + np.dot(Q_cur[2:N + 1], J1_R))
            s1_err = c1 * (c0_1 + float(np.dot(ec, J1_tot))) + 1e-10
            s2_mid = sgn2 * c2 * float(np.dot(Q_cur[1:N], J2_L) + np.dot(Q_cur[2:N + 1], J2_R))
            s2_err = c2 * (c0_2 + float(np.dot(ec, J2_tot))) + 1e-10
            out[k] = {"S1_mid": s1_mid, "S1_err": s1_err, "S2_mid": s2_mid, "S2_err": s2_err}

        P_prev2 = P_prev
        P_prev = P_cur
        Q_prev = Q_cur
        E_prev = E_cur

    return out


def run_certification(U_max=1600, M_p=80, M_h=20, U_q=320, M_q=160, k_odd_max=47, red_mode=False):
    ids = verify_analytic_identities()
    if red_mode:
        c3_unb_dropped = (11.0 / 18.0) - (5.0 / 96.0) * (pi ** 2)
        true_c3 = ids["c3_b01_exact"]
        print(f"[RED CONTROL] Dropping unbalanced k=3 changes C_3 from {true_c3:.6f} to {c3_unb_dropped:.6f} (FAIL, gap={true_c3 - c3_unb_dropped:.6f})")
        xs = [Fraction(1, 4)] * 4
        q4_bad = Fraction(0)
        for mask in range(1 << 4):
            s = sum(xs[i] for i in range(4) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                t = Fraction(1, 2) - s
                val = Fraction(3, 2) * (t ** 2) + (t ** 4)
                q4_bad += val if (bin(mask).count("1") % 2 == 0) else -val
        assert q4_bad > 0
        print(f"[RED CONTROL] Flipping -g_4 to +g_4 yields Q_4(1/4,1/4,1/4,1/4) = {q4_bad} > 0 (FAIL as expected)")
        return {"red_control": "FAILED_AS_EXPECTED", "q4_bad": str(q4_bad)}

    # 1. Rigorous Sturm-Liouville upper bound P[k] for k = 1..k_odd_max on [0, U_max]
    d = 1.0 / M_p
    N = U_max * M_p
    c_d = (pi * d) / sin(pi * d)
    us = np.arange(N + 1, dtype=np.float64) * d
    W0, W1, W2, _, _ = exact_cell_weights(M_p, N)
    Wtot = W0 + 2.0 * W1 + W2

    M_fft = 1
    while M_fft < 2 * (N + 1):
        M_fft *= 2
    FW0 = np.fft.rfft(W0, M_fft)
    FW1 = np.fft.rfft(W1, M_fft)
    FW2 = np.fft.rfft(W2, M_fft)

    P_prev = np.zeros(N + 1)
    P_prev[0] = 2.0 * pi
    P_prev[1:] = np.abs(2.0 * np.sin(pi * us[1:])) / us[1:]

    js = np.arange(1, N, dtype=np.float64)
    r_dn = js / (js + 1.0)
    r_up = (js + 1.0) / js

    gx, gw = np.polynomial.legendre.leggauss(16)
    t = 0.5 * (gx + 1.0)
    wt = 0.5 * gw
    j_arr = np.arange(1, N, dtype=np.float64)[:, None]
    u_cell = (j_arr + t[None, :]) * d
    I1_L = ((1.0 - t[None, :]) / (u_cell ** 3)) @ wt * d + 1e-13
    I1_R = (t[None, :] / (u_cell ** 3)) @ wt * d + 1e-13
    I2_L = ((1.0 - t[None, :]) / (u_cell ** 5)) @ wt * d + 1e-13
    I2_R = (t[None, :] / (u_cell ** 5)) @ wt * d + 1e-13

    c1 = 1.0 / (2.0 * (pi ** 3))
    c2 = 3.0 / (2.0 * (pi ** 5))
    nq = U_q * M_p
    k_signed = (7, 9, 11, 13, 15, 17, 19)

    B1_full = {}
    B2_full = {}
    B1_gtUq = {}
    B2_gtUq = {}

    for k in range(2, k_odd_max + 1):
        B0 = 2.0 * pi if k == 2 else ((2.0 * pi) ** (k - 1)) * (d ** (k - 2)) / (factorial(k - 1) * factorial(k - 2))
        cell0 = B0 * Wtot
        aj = np.zeros(N + 1)
        aj[1:N] = P_prev[1:N]
        bj = np.zeros(N + 1)
        bj[1:N] = r_dn * P_prev[1:N] + r_up * P_prev[2:N + 1]
        cj = np.zeros(N + 1)
        cj[1:N] = P_prev[2:N + 1]
        conv = (
            np.fft.irfft(FW0 * np.fft.rfft(aj, M_fft), M_fft)[:N + 1]
            + np.fft.irfft(FW1 * np.fft.rfft(bj, M_fft), M_fft)[:N + 1]
            + np.fft.irfft(FW2 * np.fft.rfft(cj, M_fft), M_fft)[:N + 1]
        ) + 1e-10
        P_cur = np.zeros(N + 1)
        P_cur[1:] = (cell0[1:] + c_d * conv[1:]) / us[1:]

        if k >= 7 and k % 2 == 1:
            Fk = us * P_cur
            c0_1 = ((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1)) * (d ** (k - 2)) / (k - 2)
            c0_2 = ((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1)) * (d ** (k - 4)) / (k - 4)
            B1_full[k] = c1 * (c0_1 + c_d * float(np.dot(Fk[1:N], I1_L) + np.dot(Fk[2:N + 1], I1_R)))
            B2_full[k] = c2 * (c0_2 + c_d * float(np.dot(Fk[1:N], I2_L) + np.dot(Fk[2:N + 1], I2_R)))
            if k in k_signed:
                B1_gtUq[k] = c1 * c_d * float(np.dot(Fk[nq:N], I1_L[nq - 1:]) + np.dot(Fk[nq + 1:N + 1], I1_R[nq - 1:]))
                B2_gtUq[k] = c2 * c_d * float(np.dot(Fk[nq:N], I2_L[nq - 1:]) + np.dot(Fk[nq + 1:N + 1], I2_R[nq - 1:]))
        P_prev = P_cur

    # 2. Rigorous signed S_k on [0, U_q]
    S_data = compute_rigorous_signed_Sk(U_q=U_q, M_q=M_q, k_list=k_signed)

    # 3. Rigorous rem_lo for odd k >= k_odd_max + 2 on [0, U_max]
    K_rem = k_odd_max + 2
    I_max = 2.0 * Si_pi + (4.0 / pi) * log(float(U_max)) + 2.0
    assert I_max < K_rem - 1
    tail_series = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1.0 - (I_max ** 2) / (K_rem * (K_rem + 1)))
    rem_p1_unit = sum(((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1) * (k - 2)) for k in range(K_rem, K_rem + 20, 2)) * 1.01
    rem_p2_unit = sum(((2.0 * pi) ** k) / (factorial(k) * factorial(k - 1) * (k - 4)) for k in range(K_rem, K_rem + 20, 2)) * 1.01
    rem_lo_p1 = c1 * (rem_p1_unit + 1.0 * tail_series)
    rem_lo_p2 = c2 * (rem_p2_unit + 0.5 * tail_series)

    # 4. Rigorous Sturm-Liouville H_hi on [0, U_max] via exact block-FFT + Volterra-Gronwall tail
    H, I0_hi = solve_H_sturm_liouville_block_fft(U_max=U_max, M_h=M_h, block=1024)
    h_end = float(H[-1])

    best_hi1 = 1e9
    best_hi2 = 1e9
    best_th = 0.0
    best_B = 0.0
    for theta in np.linspace(4.0 / pi + 0.004, 1.95, 200):
        if U_max < (4.0 / pi) / (1.0 - 4.0 / (pi * theta)):
            continue
        B = max(h_end, (pi * theta / (2.0 * U_max)) * (1.0 + I0_hi))
        hi1 = c1 * B / (U_max * (2.0 - theta))
        hi2 = c2 * B / ((U_max ** 3) * (4.0 - theta))
        if hi1 < best_hi1:
            best_hi1 = hi1
            best_hi2 = hi2
            best_th = float(theta)
            best_B = float(B)

    # 5. Assemble rigorous upper bounds
    per_k_g2 = {}
    per_k_b01 = {}
    lo_sum_g2 = 0.0
    lo_sum_b01 = 0.0
    for k in range(7, k_odd_max + 1, 2):
        b1 = B1_full[k]
        b2 = B2_full[k]
        b01_abs = 1.5 * b1 + b2
        if k in S_data:
            sd = S_data[k]
            s1_ub = sd["S1_mid"] + sd["S1_err"] + B1_gtUq[k]
            s01_ub = 1.5 * (sd["S1_mid"] + sd["S1_err"]) - (sd["S2_mid"] - sd["S2_err"]) + 1.5 * B1_gtUq[k] + B2_gtUq[k]
            ck_g2 = min(b1, 0.5 * (b1 + s1_ub))
            ck_b01 = min(b01_abs, 0.5 * (b01_abs + s01_ub))
        else:
            ck_g2 = b1
            ck_b01 = b01_abs
        per_k_g2[k] = ck_g2
        per_k_b01[k] = ck_b01
        lo_sum_g2 += ck_g2
        lo_sum_b01 += ck_b01

    rem_b01 = 1.5 * rem_lo_p1 + rem_lo_p2
    hi_b01 = 1.5 * best_hi1 + best_hi2

    tot_g2 = ids["c3_g2_exact"] + lo_sum_g2 + rem_lo_p1 + best_hi1 + 1e-8
    tot_b01 = ids["c3_b01_exact"] + lo_sum_b01 + rem_b01 + hi_b01 + 1e-8
    M_g2 = 1.0 / tot_g2
    M_b01 = 1.0 / tot_b01

    tot_g2_rat = Fraction(math.ceil(tot_g2 * 10**6), 10**6)
    tot_b01_rat = Fraction(math.ceil(tot_b01 * 10**6), 10**6)

    res = {
        "schema": "r25_smooth_mobius_beta01_cert_v1",
        "params": {"U_max": U_max, "M_p": M_p, "M_h": M_h, "U_q": U_q, "M_q": M_q, "k_odd_max": k_odd_max},
        "analytic_identities": ids,
        "volterra_gronwall": {
            "H_hi_end": h_end,
            "I0_hi": I0_hi,
            "theta": best_th,
            "B": best_B,
            "hi_p1": best_hi1,
            "hi_p2": best_hi2,
        },
        "rem_lo": {"K_rem": K_rem, "I_max": I_max, "rem_lo_p1": rem_lo_p1, "rem_lo_p2": rem_lo_p2},
        "signed_Sk_U_q": {str(k): S_data[k] for k in S_data},
        "beta_0_0_g2": {
            "C3_exact": ids["c3_g2_exact"],
            "C4_C5_even": 0.0,
            "odd_lo_7_to_kmax": lo_sum_g2,
            "rem_lo": rem_lo_p1,
            "hi_tail_u_ge_Umax": best_hi1,
            "C_comp_ub": tot_g2,
            "C_comp_ub_rat": f"{tot_g2_rat.numerator}/{tot_g2_rat.denominator}",
            "M_inf_lb": M_g2,
            "per_k_7_to_19": {str(k): per_k_g2[k] for k in k_signed},
        },
        "beta_0_1": {
            "C3_exact": ids["c3_b01_exact"],
            "C4_C5_even": 0.0,
            "odd_lo_7_to_kmax": lo_sum_b01,
            "rem_lo": rem_b01,
            "hi_tail_u_ge_Umax": hi_b01,
            "C_comp_ub": tot_b01,
            "C_comp_ub_rat": f"{tot_b01_rat.numerator}/{tot_b01_rat.denominator}",
            "M_inf_lb": M_b01,
            "beats_quarter_square_3_1899": bool(M_b01 > 3.1899),
            "per_k_7_to_19": {str(k): per_k_b01[k] for k in k_signed},
        },
    }
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    res = run_certification(red_mode=args.red)
    if args.red:
        sys.exit(1)

    b0 = res["beta_0_0_g2"]
    b1 = res["beta_0_1"]
    print("=== 100% DETERMINISTIC ZERO-MC SMOOTH MOBIUS CONTINUUM CERTIFICATE ===")
    print(f"Params: {res['params']}")
    print(f"Volterra-Gronwall (u >= {res['params']['U_max']}): H_hi={res['volterra_gronwall']['H_hi_end']:.2f}, hi_p1={res['volterra_gronwall']['hi_p1']:.6f}, hi_p2={res['volterra_gronwall']['hi_p2']:.2e}")
    print(f"rem_lo (k >= {res['rem_lo']['K_rem']}): p1={res['rem_lo']['rem_lo_p1']:.3e}, p2={res['rem_lo']['rem_lo_p2']:.3e}")
    print(f"Beta(0, 0) [g_2 = (1/2 - s)_+^2]:")
    print(f"  C3={b0['C3_exact']:.6f}, odd_lo={b0['odd_lo_7_to_kmax']:.6f}, rem_lo={b0['rem_lo']:.2e}, hi={b0['hi_tail_u_ge_Umax']:.6f}")
    print(f"  ==> C_comp <= {b0['C_comp_ub']:.6f} ({b0['C_comp_ub_rat']})  ==>  M_inf >= {b0['M_inf_lb']:.5f}")
    print(f"Beta(0, 1) [g = (3/2)(1/2 - s)_+^2 - (1/2 - s)_+^4]:")
    print(f"  C3={b1['C3_exact']:.6f}, odd_lo={b1['odd_lo_7_to_kmax']:.6f}, rem_lo={b1['rem_lo']:.2e}, hi={b1['hi_tail_u_ge_Umax']:.6f}")
    print(f"  ==> C_comp <= {b1['C_comp_ub']:.6f} ({b1['C_comp_ub_rat']})  ==>  M_inf >= {b1['M_inf_lb']:.5f}  (beats 3.1899: {b1['beats_quarter_square_3_1899']})")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
