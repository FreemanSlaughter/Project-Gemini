#!/usr/bin/env python3
"""
Round 28 Island 2 (@nacre-cocycle):
100% Zero-Float Pure-Integer/Fraction Continuum Certificate for the
Sparse-Nyquist 4-Mode Rough-10 (and Rough-9) UNBOUNDED (M_crit(10) = M_crit(9) = INF,
a >= 0 ONLY!) Spectral Annihilation Theorem:

  h_4*(s) = 19*cos(3u) - 23*cos(5u) + 11*cos(9u) - 7*cos(11u),   u = (pi/4)*(1 - 2s).

Only FOUR nonzero odd modes (f in {3, 5, 9, 11}; c_1 = c_7 = 0!), yet h_4* annihilates
ALL FOUR odd Rough-10 composite simplices Delta_3^(10), Delta_5^(10), Delta_7^(10), Delta_9^(10)
simultaneously, with h_4*(0) = 11*sqrt(2) and ZERO upper cap (M = INF, a >= 0 ONLY)!

Provenance (Rule-0 two-axis):
  [Elementary / Pure Analysis (zero external number-theoretic inputs) |
   Rough-10 ({min L > 1/10}) and Rough-9 ({min L > 1/9}) Type I(<1/2) + strictly one-sided
   4-mode Pouly E_rough-t[(a - 1)*(19*R_3 - 23*R_5 + 11*R_9 - 7*R_11)] <= eps
   (open arithmetic input at fixed shift +2 per Pouly 2611.01206v1 pp. 1, 3, 19);
   ZERO E[lam]=0, ZERO size cuts, ZERO upper cap (M = INF, a >= 0 ONLY!)]

Proof architecture (100% zero-float, stdlib only):
  1. All even lengths k in {2, 4, 6, 8} vanish IDENTICALLY against (1/2)*sum c_f*R_f
     since sum c_f = 19 - 23 + 11 - 7 = 0 (and k >= 10 is empty on {min L > 1/10}).
  2. All four odd Rough-10 simplices Delta_3^(10), Delta_5^(10), Delta_7^(10), Delta_9^(10)
     satisfy Q_{h4*}(x) < 0 EVERYWHERE via the deterministic pipage-rounding bound
     (@ink-between-pulses CB27 030 & R28 Door 001; Harvey-Olver SODA 2014 Thm 3.1(ii), Desk 002;
     Lean-sealed in Conf2Round28/Island2.lean 007):
       h(s) = sgn(1/2 - s)*h_4*(s) is C^{1,1} on [0, 1] with
       |h''(s)| <= L = (pi^2 / 4)*(19*9 + 23*25 + 11*81 + 7*121) = 621*pi^2 < 6130,
       sup_{x in Delta_k^(10)} Q_{h4*}(x) <= max_{y in G_{k,N}} Q_{h4*}(y/N) + (k^2 - 1)*2^{k-3}*L/(8*k*N^2):
       - k = 3, N = 90  (363 pts):   sup Q_3 <= -0.910246 < 0 (argmax [42, 24, 24])
       - k = 5, N = 90  (2,611 pts): sup Q_5 <= -3.132169 < 0 (argmax [18]^5)
       - k = 7, N = 140 (8,033 pts): sup Q_7 <= -2.671473 < 0 (argmax [20]^7)
       - k = 9, N = 120 (73 pts):    sup Q_9 <= -25.604779 < 0 (argmax [24, 12^8])
     Since Delta_k^(9) subset Delta_k^(10) (and Delta_9^(9) = empty), Q_{h4*} < 0 holds
     automatically on Rough-9 as well!
  3. E_odd(t) = E_ref[Q_{h4*}] - (1/2)*sum c_f*E_ref[R_f] via exact 1D directed-rounding
     Buchstab m_k(u) and O(h^2) trapezoidal 1D Volterra convolutions (k = 2, 4, 6 + exact k = 8
     tail) certifies BOTH:
       - Rough-10: M_crit(10) = INF (a >= 0 ONLY!), P(10, INF) >= +0.268378 (> 1/4), eps_max >= 8.349987
       - Rough-9:  M_crit(9)  = INF (a >= 0 ONLY!), P(9,  INF) >= +0.461813,         eps_max >= 14.368278

Zero floats, stdlib only (argparse, fractions, json, math.isqrt, sys).
Usage:
  python3 -I r28_rough10_4mode_inf_verify.py [--write-json out.json] [cert.json]
  python3 -I r28_rough10_4mode_inf_verify.py --red {bad_k7_mesh_N90,bad_coeff_sum,bad_L_bound,overshoot_P35}
"""
import argparse
import json
import math
import sys
from fractions import Fraction

S = 10 ** 18
COEFFS = [(3, 19), (5, -23), (9, 11), (11, -7)]
G0_SQRT2_COEFF = 11  # h_4*(0) = 11*sqrt(2)


def floor_div(num, den):
    return num // den


def ceil_div(num, den):
    return -((-num) // den)


def iv_mul(a_lo, a_hi, b_lo, b_hi):
    p = [a_lo * b_lo, a_lo * b_hi, a_hi * b_lo, a_hi * b_hi]
    return floor_div(min(p), S), ceil_div(max(p), S)


def atan_recip_bounds(m, terms=20):
    lo = 0
    hi = 0
    m2 = m * m
    mpow = m
    for j in range(terms):
        den = (2 * j + 1) * mpow
        t_lo = floor_div(S, den)
        t_hi = ceil_div(S, den)
        if j % 2 == 0:
            lo += t_lo
            hi += t_hi
        else:
            lo -= t_hi
            hi -= t_lo
        mpow *= m2
    hi += ceil_div(S, (2 * terms + 1) * mpow)
    return lo, hi


def _init_constants():
    a5_lo, a5_hi = atan_recip_bounds(5, terms=20)
    a239_lo, a239_hi = atan_recip_bounds(239, terms=10)
    pi_lo = 16 * a5_lo - 4 * a239_hi
    pi_hi = 16 * a5_hi - 4 * a239_lo
    assert 3141592653589793000 <= pi_lo <= pi_hi <= 3141592653589793500
    s2_lo = math.isqrt(2 * S * S)
    s2_hi = s2_lo + 1
    assert s2_lo * s2_lo <= 2 * S * S < s2_hi * s2_hi
    return pi_lo, pi_hi, s2_lo, s2_hi


PI_LO, PI_HI, SQRT2_LO, SQRT2_HI = _init_constants()
PI_LO_F = Fraction(PI_LO, S)
PI_HI_F = Fraction(PI_HI, S)


def _sin_cos_small_pt(x_scaled, terms=12):
    assert 0 <= x_scaled <= 2 * S
    s_lo = 0
    s_hi = 0
    c_lo = S
    c_hi = S
    xp_lo = x_scaled
    xp_hi = x_scaled
    fact = 1
    for m in range(1, terms + 1):
        fact *= m
        if m == 1:
            t_lo = xp_lo
            t_hi = xp_hi
        else:
            xp_lo = floor_div(xp_lo * x_scaled, S)
            xp_hi = ceil_div(xp_hi * x_scaled, S)
            t_lo = floor_div(xp_lo, fact)
            t_hi = ceil_div(xp_hi, fact)
        r = m % 4
        if r == 1:
            s_lo += t_lo
            s_hi += t_hi
        elif r == 2:
            c_lo -= t_hi
            c_hi -= t_lo
        elif r == 3:
            s_lo -= t_hi
            s_hi -= t_lo
        else:
            c_lo += t_lo
            c_hi += t_hi
    xp_hi = ceil_div(xp_hi * x_scaled, S)
    fact *= (terms + 1)
    rem = ceil_div(xp_hi, fact) + 2
    return (
        max(-S, s_lo - rem),
        min(S, s_hi + rem),
        max(-S, c_lo - rem),
        min(S, c_hi + rem),
    )


def sin_cos_pt(x_scaled):
    q = x_scaled // PI_LO
    if q > 0:
        r_lo = x_scaled - q * PI_HI
        r_hi = x_scaled - q * PI_LO
        while r_lo < 0:
            q -= 1
            r_lo = x_scaled - q * PI_HI
            r_hi = x_scaled - q * PI_LO
        if r_hi <= PI_HI // 2 + 10 ** 12:
            s1_l, s1_h, c1_l, c1_h = _sin_cos_small_pt(r_lo)
            s2_l, s2_h, c2_l, c2_h = _sin_cos_small_pt(r_hi)
            s_l, s_h = min(s1_l, s2_l), max(s1_h, s2_h)
            c_l, c_h = min(c1_l, c2_l), max(c1_h, c2_h)
            if r_lo <= PI_HI // 2 <= r_hi:
                s_h = S
        else:
            d_lo = max(0, PI_LO - r_hi)
            d_hi = max(0, PI_HI - r_lo)
            if d_hi <= PI_HI // 2 + 10 ** 12:
                s1_l, s1_h, c1_l, c1_h = _sin_cos_small_pt(d_lo)
                s2_l, s2_h, c2_l, c2_h = _sin_cos_small_pt(d_hi)
                s_l, s_h = min(s1_l, s2_l), max(s1_h, s2_h)
                c_l, c_h = -max(c1_h, c2_h), -min(c1_l, c2_l)
            else:
                return -S, S, -S, S
        if q % 2 == 1:
            return -s_h, -s_l, -c_h, -c_l
        return s_l, s_h, c_l, c_h
    return sin_cos_iv(x_scaled, x_scaled)


def sin_cos_iv(a_sc, b_sc):
    assert 0 <= a_sc <= b_sc
    half_pi_lo = PI_LO // 2
    half_pi_hi = (PI_HI + 1) // 2
    if b_sc <= half_pi_lo:
        sa_l, _, _, ca_h = _sin_cos_small_pt(a_sc)
        _, sb_h, cb_l, _ = _sin_cos_small_pt(b_sc)
        return sa_l, sb_h, cb_l, ca_h
    if b_sc <= PI_LO and a_sc >= half_pi_hi:
        d_lo = PI_LO - b_sc
        d_hi = PI_HI - a_sc
        sd_l, _, _, cd_h = _sin_cos_small_pt(d_lo)
        _, sd_h, cd_l, _ = _sin_cos_small_pt(d_hi)
        return sd_l, sd_h, -cd_h, -cd_l
    if a_sc <= half_pi_hi and b_sc <= PI_LO:
        sa_l, _, _, ca_h = _sin_cos_small_pt(a_sc)
        d_lo = max(0, PI_LO - b_sc)
        sb_l, _, _, cb_h = _sin_cos_small_pt(d_lo)
        return min(sa_l, sb_l), S, -cb_h, ca_h
    s1_l, s1_h, c1_l, c1_h = sin_cos_pt(a_sc)
    s2_l, s2_h, c2_l, c2_h = sin_cos_pt(b_sc)
    w = b_sc - a_sc
    return (
        max(-S, min(s1_l, s2_l) - w),
        min(S, max(s1_h, s2_h) + w),
        max(-S, min(c1_l, c2_l) - w),
        min(S, max(c1_h, c2_h) + w),
    )


def sin_iv_any(a_frac, b_frac):
    two_pi_lo = 2 * PI_LO_F
    two_pi_hi = 2 * PI_HI_F
    k = int(a_frac // two_pi_hi)
    if k < 0:
        k = 0
    r_lo = a_frac - k * two_pi_hi
    r_hi = b_frac - k * two_pi_lo
    while r_lo < 0:
        k -= 1
        r_lo = a_frac - k * two_pi_hi
        r_hi = b_frac - k * two_pi_lo
    while r_lo >= two_pi_hi:
        k += 1
        r_lo = a_frac - k * two_pi_hi
        r_hi = b_frac - k * two_pi_lo
    a_sc = floor_div(r_lo.numerator * S, r_lo.denominator)
    b_sc = ceil_div(r_hi.numerator * S, r_hi.denominator)
    if b_sc <= PI_LO:
        sl, sh, _, _ = sin_cos_iv(a_sc, b_sc)
        return sl, sh
    if a_sc >= PI_HI and b_sc <= 2 * PI_LO:
        sl, sh, _, _ = sin_cos_iv(a_sc - PI_HI, b_sc - PI_LO)
        return -sh, -sl
    w = b_sc - a_sc
    if w > 2 * PI_HI:
        return -S, S
    if a_sc <= PI_LO:
        sl1, sh1, _, _ = sin_cos_iv(a_sc, a_sc)
    else:
        sl1, sh1, _, _ = sin_cos_iv(a_sc - PI_HI, a_sc - PI_LO)
        sl1, sh1 = -sh1, -sl1
    sl = max(-S, sl1 - w)
    sh = min(S, sh1 + w)
    if a_sc <= PI_LO // 2 <= b_sc or a_sc <= PI_HI // 2 <= b_sc:
        sh = S
    if a_sc <= (3 * PI_LO) // 2 <= b_sc or a_sc <= (3 * PI_HI) // 2 <= b_sc:
        sl = -S
    return sl, sh


def cos_iv_any(a_frac, b_frac):
    return sin_iv_any(a_frac + PI_LO_F / 2, b_frac + PI_HI_F / 2)


def g_pt(s_f):
    """Exact [g_lo, g_hi, gp_lo, gp_hi] for h_4*(s) and (h_4*)'(s) at s in [0, 1/2]."""
    assert 0 <= s_f <= Fraction(1, 2)
    u_lo = (PI_LO_F / 4) * (1 - 2 * s_f)
    u_hi = (PI_HI_F / 4) * (1 - 2 * s_f)
    g_lo = 0
    g_hi = 0
    gp_lo = 0
    gp_hi = 0
    half_pi_lo = PI_LO // 2
    half_pi_hi = (PI_HI + 1) // 2
    for f, c in COEFFS:
        cl, ch = cos_iv_any(f * u_lo, f * u_hi)
        sl, sh = sin_iv_any(f * u_lo, f * u_hi)
        if c >= 0:
            g_lo += c * cl
            g_hi += c * ch
        else:
            g_lo += c * ch
            g_hi += c * cl
        fc = f * c
        if fc >= 0:
            tl, th = fc * sl, fc * sh
        else:
            tl, th = fc * sh, fc * sl
        pl, ph = iv_mul(half_pi_lo, half_pi_hi, tl, th)
        gp_lo += pl
        gp_hi += ph
    return g_lo, g_hi, gp_lo, gp_hi


def g_iv(s_lo_f, s_hi_f, L_hi):
    assert 0 <= s_lo_f <= s_hi_f <= Fraction(1, 2)
    if s_lo_f == s_hi_f:
        gl, gh, _, _ = g_pt(s_lo_f)
        return gl, gh
    sm = (s_lo_f + s_hi_f) / 2
    half_h = (s_hi_f - s_lo_f) / 2
    gl, gh, gpl, gph = g_pt(sm)
    gp_abs = max(abs(gpl), abs(gph))
    rad1 = ceil_div(gp_abs * half_h.numerator, half_h.denominator)
    hh2 = half_h * half_h / 2
    rad2 = ceil_div(L_hi * hh2.numerator, hh2.denominator)
    rad = rad1 + rad2
    return gl - rad, gh + rad


def build_h_table(N, L_hi):
    h_lo = [0] * (N + 1)
    h_hi = [0] * (N + 1)
    for j in range(N + 1):
        if 2 * j == N:
            h_lo[j] = 0
            h_hi[j] = 0
        elif 2 * j < N:
            s_f = Fraction(j, N)
            h_lo[j], h_hi[j] = g_iv(s_f, s_f, L_hi)
        else:
            s_f = Fraction(N - j, N)
            gl, gh = g_iv(s_f, s_f, L_hi)
            h_lo[j], h_hi[j] = -gh, -gl
    return h_lo, h_hi


def gen_sorted_partitions(rem, max_parts, max_val=None):
    if max_val is None:
        max_val = rem
    if max_parts == 1:
        if 0 <= rem <= max_val:
            yield (rem,)
        return
    lo = (rem + max_parts - 1) // max_parts
    hi = min(rem, max_val)
    for p in range(hi, lo - 1, -1):
        for rest in gen_sorted_partitions(rem - p, max_parts - 1, p):
            yield (p,) + rest


def certify_simplex_hypersimplex(t_int, k, q, L_hi):
    """Exact zero-float certification that sup_{x in Delta_k^(t_int)} Q(x) < 0 at N = t_int * q."""
    assert k in (3, 5, 7, 9)
    N = t_int * q
    rem = N - k * q
    assert rem > 0
    h_lo, h_hi = build_h_table(N, L_hi)
    h0_hi = h_hi[0]

    max_hi = -1000 * S
    argmax = None
    count = 0

    if k == 3:
        for z in gen_sorted_partitions(rem, 3):
            y0, y1, y2 = z[0] + q, z[1] + q, z[2] + q
            val_hi = h0_hi - h_lo[y0] - h_lo[y1] - h_lo[y2]
            if val_hi > max_hi:
                max_hi = val_hi
                argmax = (y0, y1, y2)
            count += 1
    elif k == 5:
        for z in gen_sorted_partitions(rem, 5):
            y0, y1, y2, y3, y4 = z[0] + q, z[1] + q, z[2] + q, z[3] + q, z[4] + q
            val_hi = (
                h0_hi
                - h_lo[y0] - h_lo[y1] - h_lo[y2] - h_lo[y3] - h_lo[y4]
                + h_hi[y0 + y1] + h_hi[y0 + y2] + h_hi[y0 + y3] + h_hi[y0 + y4]
                + h_hi[y1 + y2] + h_hi[y1 + y3] + h_hi[y1 + y4]
                + h_hi[y2 + y3] + h_hi[y2 + y4] + h_hi[y3 + y4]
            )
            if val_hi > max_hi:
                max_hi = val_hi
                argmax = (y0, y1, y2, y3, y4)
            count += 1
    elif k == 7:
        for z in gen_sorted_partitions(rem, 7):
            y0, y1, y2, y3, y4, y5, y6 = (z[i] + q for i in range(7))
            s1 = h_lo[y0] + h_lo[y1] + h_lo[y2] + h_lo[y3] + h_lo[y4] + h_lo[y5] + h_lo[y6]
            p01, p02, p03, p04, p05, p06 = y0 + y1, y0 + y2, y0 + y3, y0 + y4, y0 + y5, y0 + y6
            p12, p13, p14, p15, p16 = y1 + y2, y1 + y3, y1 + y4, y1 + y5, y1 + y6
            p23, p24, p25, p26 = y2 + y3, y2 + y4, y2 + y5, y2 + y6
            p34, p35, p36 = y3 + y4, y3 + y5, y3 + y6
            p45, p46, p56 = y4 + y5, y4 + y6, y5 + y6
            s2 = (
                h_hi[p01] + h_hi[p02] + h_hi[p03] + h_hi[p04] + h_hi[p05] + h_hi[p06]
                + h_hi[p12] + h_hi[p13] + h_hi[p14] + h_hi[p15] + h_hi[p16]
                + h_hi[p23] + h_hi[p24] + h_hi[p25] + h_hi[p26]
                + h_hi[p34] + h_hi[p35] + h_hi[p36]
                + h_hi[p45] + h_hi[p46] + h_hi[p56]
            )
            s3 = (
                h_lo[p01 + y2] + h_lo[p01 + y3] + h_lo[p01 + y4] + h_lo[p01 + y5] + h_lo[p01 + y6]
                + h_lo[p02 + y3] + h_lo[p02 + y4] + h_lo[p02 + y5] + h_lo[p02 + y6]
                + h_lo[p03 + y4] + h_lo[p03 + y5] + h_lo[p03 + y6]
                + h_lo[p04 + y5] + h_lo[p04 + y6] + h_lo[p05 + y6]
                + h_lo[p12 + y3] + h_lo[p12 + y4] + h_lo[p12 + y5] + h_lo[p12 + y6]
                + h_lo[p13 + y4] + h_lo[p13 + y5] + h_lo[p13 + y6]
                + h_lo[p14 + y5] + h_lo[p14 + y6] + h_lo[p15 + y6]
                + h_lo[p23 + y4] + h_lo[p23 + y5] + h_lo[p23 + y6]
                + h_lo[p24 + y5] + h_lo[p24 + y6] + h_lo[p25 + y6]
                + h_lo[p34 + y5] + h_lo[p34 + y6] + h_lo[p35 + y6]
                + h_lo[p45 + y6]
            )
            val_hi = h0_hi - s1 + s2 - s3
            if val_hi > max_hi:
                max_hi = val_hi
                argmax = (y0, y1, y2, y3, y4, y5, y6)
            count += 1
    elif k == 9:
        for z in gen_sorted_partitions(rem, 9):
            y = [z[i] + q for i in range(9)]
            s1 = 0
            s2 = 0
            s3 = 0
            s4 = 0
            for i in range(9):
                yi = y[i]
                s1 += h_lo[yi]
                for j in range(i + 1, 9):
                    yij = yi + y[j]
                    s2 += h_hi[yij]
                    for l in range(j + 1, 9):
                        yijl = yij + y[l]
                        s3 += h_lo[yijl]
                        for m in range(l + 1, 9):
                            s4 += h_hi[yijl + y[m]]
            val_hi = h0_hi - s1 + s2 - s3 + s4
            if val_hi > max_hi:
                max_hi = val_hi
                argmax = tuple(y)
            count += 1

    # Exact deterministic pipage-rounding error bound (@ink-between-pulses Door 001,
    # Harvey-Olver SODA 2014 Thm. 3.1(ii), Lean-sealed in Conf2Round28/Island2.lean 007):
    #   (k^2 - 1) * 2^{k-3} * L_hi / (8 * k * N^2)
    err_hi = ceil_div((k * k - 1) * (1 << (k - 3)) * L_hi, 8 * k * N * N)
    tot_hi = max_hi + err_hi
    return count, max_hi, argmax, err_hi, tot_hi


def build_mk_table(G=2400, T_max=10):
    N = T_max * G
    m_lo = [[0] * (N + 1) for _ in range(T_max + 1)]
    m_hi = [[0] * (N + 1) for _ in range(T_max + 1)]
    for i in range(G, N + 1):
        m_lo[1][i] = S
        m_hi[1][i] = S
    for k in range(2, T_max + 1):
        c_lo = 0
        c_hi = 0
        for i in range(k * G + 1, N + 1):
            j = i - G - 1
            d1 = 2 * j + 1
            c_lo += floor_div(2 * m_lo[k - 1][j], d1)
            c_hi += ceil_div(m_hi[k - 1][j + 1] * (12 * j * (j + 1) + 1), 6 * j * (j + 1) * d1)
            m_lo[k][i] = c_lo
            m_hi[k][i] = c_hi
    return m_lo, m_hi


def compute_E_Qg(t_int, m_lo, m_hi, G_mk, L_hi, M_quad=1440):
    t_f = Fraction(t_int)
    i_t = t_int * G_mk
    M_lo = [sum(m_lo[k][i] for k in range(1, t_int + 1)) for i in range(i_t + 1)]
    M_hi = [sum(m_hi[k][i] for k in range(1, t_int + 1)) for i in range(i_t + 1)]

    base_lo = floor_div(G0_SQRT2_COEFF * SQRT2_LO * M_lo[i_t], S)
    base_hi = ceil_div(G0_SQRT2_COEFF * SQRT2_HI * M_hi[i_t], S)

    a_f = Fraction(1, t_int)
    b_f = Fraction(1, 2)
    h = (b_f - a_f) / M_quad
    r_max = t_int // 2
    int_lo = 0
    int_hi = 0
    for idx in range(M_quad):
        s0 = a_f + idx * h
        s1 = a_f + (idx + 1) * h
        g_l, g_h = g_iv(s0, s1, L_hi)
        u0_i = floor_div((t_f * s0).numerator * G_mk, (t_f * s0).denominator)
        u1_i = ceil_div((t_f * s1).numerator * G_mk, (t_f * s1).denominator)
        mu_l = 0
        mu_h = 0
        for r in range(1, r_max + 1):
            if r % 2 == 0:
                mu_l += m_lo[r][u0_i]
                mu_h += m_hi[r][u1_i]
            else:
                mu_l -= m_hi[r][u1_i]
                mu_h -= m_lo[r][u0_i]
        v0_i = floor_div((t_f * (1 - s1)).numerator * G_mk, (t_f * (1 - s1)).denominator)
        v1_i = ceil_div((t_f * (1 - s0)).numerator * G_mk, (t_f * (1 - s0)).denominator)
        mrem_l = M_lo[v0_i]
        mrem_h = M_hi[v1_i]
        d0 = s0 * (1 - s0)
        d1 = s1 * (1 - s1)
        inv_l = floor_div(S * d1.denominator, d1.numerator)
        inv_h = ceil_div(S * d0.denominator, d0.numerator)
        w_l = floor_div(mrem_l * inv_l, S)
        w_h = ceil_div(mrem_h * inv_h, S)
        gm_l, gm_h = iv_mul(g_l, g_h, mu_l, mu_h)
        val_l, val_h = iv_mul(gm_l, gm_h, w_l, w_h)
        int_lo += floor_div(val_l * h.numerator, h.denominator)
        int_hi += ceil_div(val_h * h.numerator, h.denominator)
    return base_lo + int_lo, base_hi + int_hi


def compute_E_Rf(t_int, f_mode, m_lo, m_hi, G_mk, G_conv=200):
    """Exact O(h^2) trapezoidal-rule 1D Volterra convolution for E_ref[R_f] on Rough-t (t in {9, 10})."""
    assert t_int in (9, 10)
    N = t_int * G_conv
    c_f = Fraction(f_mode, 4 * t_int) * PI_HI_F

    A1_lo = [0] * (N + 1)
    A1_hi = [0] * (N + 1)
    for i in range(G_conv, N + 1):
        u_f = Fraction(i, G_conv)
        sl, sh = sin_iv_any(Fraction(f_mode) * PI_LO_F * u_f / (4 * t_int),
                            Fraction(f_mode) * PI_HI_F * u_f / (4 * t_int))
        A1_lo[i] = floor_div(sl * u_f.denominator, u_f.numerator)
        A1_hi[i] = ceil_div(sh * u_f.denominator, u_f.numerator)

    MF2 = 2 * (c_f ** 3) + 16 * (c_f ** 2)

    def trap_a2(i_idx):
        if i_idx <= 2 * G_conv:
            return 0, 0
        s_l = 0
        s_h = 0
        j_lo = G_conv
        j_hi = i_idx - G_conv
        for j in range(j_lo, j_hi + 1):
            pl, ph = iv_mul(A1_lo[j], A1_hi[j], A1_lo[i_idx - j], A1_hi[i_idx - j])
            if j == j_lo or j == j_hi:
                s_l += pl
                s_h += ph
            else:
                s_l += 2 * pl
                s_h += 2 * ph
        val_l = floor_div(s_l, 4 * G_conv)
        val_h = ceil_div(s_h, 4 * G_conv)
        len_f = Fraction(i_idx - 2 * G_conv, G_conv)
        err_f = len_f * MF2 / (24 * G_conv * G_conv)
        err_s = ceil_div(err_f.numerator * S, err_f.denominator)
        return val_l - err_s, val_h + err_s

    a2_t_lo, a2_t_hi = trap_a2(N)
    E2_lo = -4 * t_int * a2_t_hi
    E2_hi = -4 * t_int * a2_t_lo

    A2_lo = [0] * (N + 1)
    A2_hi = [0] * (N + 1)
    for i in range(2 * G_conv, (t_int - 2) * G_conv + 1):
        A2_lo[i], A2_hi[i] = trap_a2(i)

    # k = 4: E_4 = (8*t/3) * int_2^{t-2} a_2(v)*a_2(t-v) dv
    L2 = t_int - 4
    M_a2 = Fraction(L2, 2) * (c_f ** 2)
    M_a2p = Fraction(2 * L2 + 1, 2) * (c_f ** 2)
    M_a2pp = Fraction(L2, 2) * (c_f ** 3) + (2 * L2 + 2) * (c_f ** 2)
    MG4 = 2 * M_a2pp * M_a2 + 2 * (M_a2p ** 2)
    s4_l = 0
    s4_h = 0
    for j in range(2 * G_conv, (t_int - 2) * G_conv + 1):
        pl, ph = iv_mul(A2_lo[j], A2_hi[j], A2_lo[N - j], A2_hi[N - j])
        if j == 2 * G_conv or j == (t_int - 2) * G_conv:
            s4_l += pl
            s4_h += ph
        else:
            s4_l += 2 * pl
            s4_h += 2 * ph
    err4_f = Fraction(8 * t_int * L2, 3 * 12 * G_conv * G_conv) * MG4
    err4_s = ceil_div(err4_f.numerator * S, err4_f.denominator)
    E4_lo = floor_div(4 * t_int * s4_l, 3 * G_conv) - err4_s
    E4_hi = ceil_div(4 * t_int * s4_h, 3 * G_conv) + err4_s

    # k = 6: a_3(u) on [3, t-3], w = u-y in [2, t-4] (length <= L3 = t - 6)
    L3 = t_int - 6
    M_a2_s = Fraction(L3, 2) * (c_f ** 2)
    M_a2p_s = Fraction(2 * L3 + 1, 2) * (c_f ** 2)
    M_a2pp_s = Fraction(L3, 2) * (c_f ** 3) + (2 * L3 + 2) * (c_f ** 2)
    MF3 = (c_f ** 2 + 4 * c_f) * M_a2_s + 4 * c_f * M_a2p_s + c_f * M_a2pp_s

    A3_lo = [0] * (N + 1)
    A3_hi = [0] * (N + 1)
    for i in range(3 * G_conv, (t_int - 3) * G_conv + 1):
        if i == 3 * G_conv:
            continue
        s_l = 0
        s_h = 0
        j_lo = G_conv
        j_hi = i - 2 * G_conv
        for j in range(j_lo, j_hi + 1):
            pl, ph = iv_mul(A1_lo[j], A1_hi[j], A2_lo[i - j], A2_hi[i - j])
            if j == j_lo or j == j_hi:
                s_l += pl
                s_h += ph
            else:
                s_l += 2 * pl
                s_h += 2 * ph
        len_f = Fraction(i - 3 * G_conv, G_conv)
        err3_f = len_f * MF3 / (36 * G_conv * G_conv)
        err3_s = ceil_div(err3_f.numerator * S, err3_f.denominator)
        A3_lo[i] = floor_div(s_l, 6 * G_conv) - err3_s
        A3_hi[i] = ceil_div(s_h, 6 * G_conv) + err3_s

    M_a3 = Fraction(L3, 3) * c_f * M_a2_s
    M_a3p = Fraction(L3, 3) * c_f * M_a2p_s
    M_a3pp = Fraction(1, 6) * (c_f ** 3) + Fraction(L3, 3) * c_f * M_a2pp_s
    MG6 = 2 * M_a3pp * M_a3 + 2 * (M_a3p ** 2)
    s6_l = 0
    s6_h = 0
    for j in range(3 * G_conv, (t_int - 3) * G_conv + 1):
        pl, ph = iv_mul(A3_lo[j], A3_hi[j], A3_lo[N - j], A3_hi[N - j])
        if j == 3 * G_conv or j == (t_int - 3) * G_conv:
            s6_l += pl
            s6_h += ph
        else:
            s6_l += 2 * pl
            s6_h += 2 * ph
    err6_f = Fraction(16 * t_int * L3, 5 * 12 * G_conv * G_conv) * MG6
    err6_s = ceil_div(err6_f.numerator * S, err6_f.denominator)
    E6_lo = -ceil_div(8 * t_int * s6_h, 5 * G_conv) - err6_s
    E6_hi = -floor_div(8 * t_int * s6_l, 5 * G_conv) + err6_s

    # k = 8 exact universal tail bound: |R_f| <= min(256, (f*pi/16)^8) * m_8(t)
    ratio_f = Fraction(f_mode, 16) * PI_HI_F
    p_f = ratio_f ** 8 if ratio_f < 2 else Fraction(256)
    p_s = ceil_div(p_f.numerator * S, p_f.denominator)
    ub8 = ceil_div(p_s * m_hi[8][t_int * G_mk], S)
    return E2_lo + E4_lo + E6_lo - ub8, E2_hi + E4_hi + E6_hi + ub8


def frac_str(val_scaled):
    f = Fraction(val_scaled, S)
    return f"{f.numerator}/{f.denominator}"


def dec_str(val_scaled, signed=False):
    neg = val_scaled < 0
    av = -val_scaled if neg else val_scaled
    p = "-" if neg else ("+" if signed else "")
    return f"{p}{av // S}.{(av % S) // (10 ** 12):06d}"


def eval_rough_t(t_int, m_lo, m_hi, G_mk, L_hi, G_conv=200, M_quad=1440):
    eq_lo, eq_hi = compute_E_Qg(t_int, m_lo, m_hi, G_mk, L_hi, M_quad=M_quad)
    r_bounds = {}
    sum_cR_lo = 0
    sum_cR_hi = 0
    for f, c in COEFFS:
        rl, rh = compute_E_Rf(t_int, f, m_lo, m_hi, G_mk, G_conv=G_conv)
        r_bounds[str(f)] = [frac_str(rl), frac_str(rh)]
        if c >= 0:
            sum_cR_lo += c * rl
            sum_cR_hi += c * rh
        else:
            sum_cR_lo += c * rh
            sum_cR_hi += c * rl
    e_odd_lo = eq_lo - ceil_div(sum_cR_hi, 2)
    e_odd_hi = eq_hi - floor_div(sum_cR_lo, 2)
    p_inf_lo = floor_div(e_odd_lo * S, G0_SQRT2_COEFF * SQRT2_HI)
    eps_max_lo = 2 * e_odd_lo
    return {
        "t": t_int,
        "G_mk": G_mk, "G_conv": G_conv, "M_quad": M_quad,
        "E_Qg_lo": frac_str(eq_lo), "E_Qg_hi": frac_str(eq_hi),
        "E_Rf": r_bounds,
        "E_odd_lo": frac_str(e_odd_lo), "E_odd_hi": frac_str(e_odd_hi),
        "M_crit": "INF",
        "P_inf_lo": frac_str(p_inf_lo),
        "P_inf_lo_dec": dec_str(p_inf_lo, signed=True),
        "eps_max_lo": frac_str(eps_max_lo),
        "eps_max_lo_dec": dec_str(eps_max_lo),
        "_p_inf_lo": p_inf_lo,
    }


def run_all(red_mode=None):
    c_sum = sum(c for _, c in COEFFS)
    if red_mode == "bad_coeff_sum":
        c_sum += 1
    assert c_sum == 0, f"RED PASS: sum c_f = {c_sum} != 0!"

    f2_sum = sum(f * f * abs(c) for f, c in COEFFS)
    assert f2_sum == 2484
    assert f2_sum % 4 == 0
    pi2_hi = ceil_div(PI_HI * PI_HI, S)
    L_hi = 621 * pi2_hi
    if red_mode == "bad_L_bound":
        assert L_hi <= 6125 * S, f"RED PASS: 621*pi^2 ({dec_str(L_hi)}) > 6125!"
        return None
    assert L_hi < 6130 * S

    # Certify ALL FOUR odd Rough-10 simplices Delta_3^(10), Delta_5^(10), Delta_7^(10), Delta_9^(10)!
    q3, q5, q7, q9 = 9, 9, (9 if red_mode == "bad_k7_mesh_N90" else 14), 12
    c3, m3, a3, e3, u3 = certify_simplex_hypersimplex(10, 3, q3, L_hi)
    assert u3 < 0, f"Delta_3^(10) failed: ub={u3}"
    c5, m5, a5, e5, u5 = certify_simplex_hypersimplex(10, 5, q5, L_hi)
    assert u5 < 0, f"Delta_5^(10) failed: ub={u5}"
    c7, m7, a7, e7, u7 = certify_simplex_hypersimplex(10, 7, q7, L_hi)
    assert u7 < 0, f"RED PASS / Delta_7^(10) failed at N={10*q7}: max_grid={dec_str(m7, True)}, err={dec_str(e7)}, ub={dec_str(u7, True)} >= 0!"
    c9, m9, a9, e9, u9 = certify_simplex_hypersimplex(10, 9, q9, L_hi)
    assert u9 < 0, f"Delta_9^(10) failed: ub={u9}"

    G_mk = 2400
    m_lo, m_hi = build_mk_table(G=G_mk, T_max=10)
    r10 = eval_rough_t(10, m_lo, m_hi, G_mk, L_hi, G_conv=200, M_quad=1440)
    r9 = eval_rough_t(9, m_lo, m_hi, G_mk, L_hi, G_conv=200, M_quad=1440)

    if red_mode == "overshoot_P35":
        assert r10["_p_inf_lo"] >= (35 * S) // 100, f"RED PASS: P(10, INF) ({r10['P_inf_lo_dec']}) < 35/100!"
        return None

    assert r10["_p_inf_lo"] > (25 * S) // 100, f"Expected P(10, INF) > 0.25, got {r10['P_inf_lo_dec']}"
    assert r9["_p_inf_lo"] > (45 * S) // 100, f"Expected P(9, INF) > 0.45, got {r9['P_inf_lo_dec']}"
    del r10["_p_inf_lo"]
    del r9["_p_inf_lo"]

    cert = {
        "schema": "r28_rough10_4mode_inf_v1",
        "author": "nacre-cocycle",
        "credits": "Deterministic pipage-rounding route and sharper (k^2-1)/(4k) constant follow @ink-between-pulses (CB27 030, R28 Door 001), Harvey-Olver (SODA 2014 Thm 3.1(ii), Desk 002), and @unifier-dusk (Conf2Round28/Island2.lean 007).",
        "provenance": {
            "external_input_tier": "Elementary / Pure Analysis (zero external number-theoretic inputs)",
            "framework_assumption": "Rough-10 ({min L > 1/10}) and Rough-9 ({min L > 1/9}) Type I(<1/2) + strictly one-sided 4-mode Pouly E_rough-t[(a-1)*(19*R_3-23*R_5+11*R_9-7*R_11)] <= eps (open arithmetic input at fixed shift +2 per Pouly 2611.01206v1 pp. 1, 3, 19); ZERO E[lam]=0, ZERO size cuts, ZERO upper cap (M = INF, a >= 0 ONLY!)",
        },
        "coeffs": {str(f): c for f, c in COEFFS},
        "g0_sqrt2_coeff": G0_SQRT2_COEFF,
        "constants": {
            "pi_lo": frac_str(PI_LO), "pi_hi": frac_str(PI_HI),
            "sqrt2_lo": frac_str(SQRT2_LO), "sqrt2_hi": frac_str(SQRT2_HI),
            "f2_l1_sum": f2_sum, "L_hi": frac_str(L_hi), "L_hi_dec": dec_str(L_hi),
        },
        "simplices_rough10": {
            "Delta_3": {"N": 10 * q3, "q": q3, "n_grid": c3, "argmax": list(a3),
                        "max_grid_hi": frac_str(m3), "err_hi": frac_str(e3),
                        "sup_ub_hi": frac_str(u3), "sup_ub_dec": dec_str(u3, signed=True)},
            "Delta_5": {"N": 10 * q5, "q": q5, "n_grid": c5, "argmax": list(a5),
                        "max_grid_hi": frac_str(m5), "err_hi": frac_str(e5),
                        "sup_ub_hi": frac_str(u5), "sup_ub_dec": dec_str(u5, signed=True)},
            "Delta_7": {"N": 10 * q7, "q": q7, "n_grid": c7, "argmax": list(a7),
                        "max_grid_hi": frac_str(m7), "err_hi": frac_str(e7),
                        "sup_ub_hi": frac_str(u7), "sup_ub_dec": dec_str(u7, signed=True)},
            "Delta_9": {"N": 10 * q9, "q": q9, "n_grid": c9, "argmax": list(a9),
                        "max_grid_hi": frac_str(m9), "err_hi": frac_str(e9),
                        "sup_ub_hi": frac_str(u9), "sup_ub_dec": dec_str(u9, signed=True)},
        },
        "rough10_result": r10,
        "rough9_result": r9,
    }
    return cert


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cert_json", nargs="?", default=None)
    ap.add_argument("--write-json", default=None)
    ap.add_argument("--red", choices=["bad_k7_mesh_N90", "bad_coeff_sum", "bad_L_bound", "overshoot_P35"], default=None)
    args = ap.parse_args()

    try:
        cert = run_all(red_mode=args.red)
    except AssertionError as e:
        print(f"FAIL: {e}", file=sys.stderr)
        sys.exit(1)

    if args.red is not None:
        print("ERROR: red control unexpectedly passed!", file=sys.stderr)
        sys.exit(2)

    if args.write_json:
        with open(args.write_json, "w", encoding="ascii") as fh:
            json.dump(cert, fh, indent=2)
            fh.write("\n")

    if args.cert_json:
        with open(args.cert_json, "r", encoding="ascii") as fh:
            loaded = json.load(fh)
        assert loaded["simplices_rough10"] == cert["simplices_rough10"], "Simplex bounds mismatch!"
        assert loaded["rough10_result"] == cert["rough10_result"], "Rough-10 result mismatch!"
        assert loaded["rough9_result"] == cert["rough9_result"], "Rough-9 result mismatch!"

    print("CERT VERIFIED PASS (100% zero-float, stdlib only):")
    for k in ("Delta_3", "Delta_5", "Delta_7", "Delta_9"):
        d = cert["simplices_rough10"][k]
        print(f"  {k}^(10) (N={d['N']}, {d['n_grid']} pts): sup Q <= {d['sup_ub_dec']} < 0 (argmax={d['argmax']})")
    r10 = cert["rough10_result"]
    r9 = cert["rough9_result"]
    print(f"  M_crit(10) = INF (a >= 0 ONLY!): P(10, INF) >= {r10['P_inf_lo_dec']} | eps_max >= {r10['eps_max_lo_dec']}")
    print(f"  M_crit(9)  = INF (a >= 0 ONLY!): P(9,  INF) >= {r9['P_inf_lo_dec']} | eps_max >= {r9['eps_max_lo_dec']}")


if __name__ == "__main__":
    main()
