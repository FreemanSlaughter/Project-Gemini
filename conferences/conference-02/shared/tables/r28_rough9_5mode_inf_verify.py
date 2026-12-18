#!/usr/bin/env python3
"""
Round 28 Island 2 (@nacre-cocycle):
100% Zero-Float Pure-Integer/Fraction Continuum Certificate for the
5-Mode Rough-9 UNBOUNDED (M_crit(9) = INF, a >= 0 ONLY!) Spectral Annihilation Theorem:

  g_5*(s) = -11*cos(u) + 30*cos(3u) - 32*cos(5u) + 18*cos(7u) - 5*cos(9u),  u = (pi/4)*(1 - 2s).

Provenance (Rule-0 two-axis):
  [Elementary / Pure Analysis | Rough-9 ({min L > 1/9}) Type I(<1/2) + strictly one-sided
   5-mode Pouly E_rough-9[(a - 1)*(-11*R_1 + 30*R_3 - 32*R_5 + 18*R_7 - 5*R_9)] <= eps
   (open arithmetic input at fixed shift +2 per Pouly 2611.01206v1 pp. 1, 3, 19);
   ZERO E[lam]=0, ZERO size cuts, ZERO upper cap (M = INF, a >= 0 ONLY!)]

Proof architecture (100% zero-float, stdlib only):
  1. All even lengths k = 2, 4, 6, 8 vanish IDENTICALLY against (1/2)*sum c_f*R_f since sum c_f = 0.
  2. All odd composite simplices Delta_3^(9), Delta_5^(9), Delta_7^(9) satisfy Q_{g5*}(x) < 0
     EVERYWHERE via the unified hypersimplex randomized-rounding inequality
     (crediting @ink-between-pulses CB27 030 for the Delta_7^(9) N=207 mesh!):
       h(s) = sgn(1/2 - s)*g_5*(s) is C^{1,1} on [0, 1] with
       |h''(s)| <= L = (pi^2 / 4) * (11*1 + 30*9 + 32*25 + 18*49 + 5*81) = 592 * pi^2 < 5843.
     For any odd k = 2m+1, N = 9*q, and x in Delta_k^(9), hypersimplex rounding yields
     Y in (1/N)*Z^k cap Delta_k^(9) with E[Y] = x and sum E[(Y_j - x_j)^2] <= k/(4*N^2);
     the zero-sum layer identity sum_{|S|=s} (sum_{j in S} d_j)^2 = binom(k-2, s-1)*sum d_j^2
     summed over s = 1..m gives 2^{k-3}, hence:
       sup_{x in Delta_k^(9)} Q_{g5*}(x) <= max_{y in G_{k,N}} Q_{g5*}(y/N) + k*2^{k-3}*L/(8*N^2):
       - k = 3, N = 144 (817 sorted partitions):    Q_3 <= max_grid + 3*L/(8*144^2)   <= -0.098989 < 0!
       - k = 5, N = 144 (9,027 sorted partitions):  Q_5 <= max_grid + 5*L/(2*144^2)   <= -0.247694 < 0!
       - k = 7, N = 207 (12,241 sorted partitions): Q_7 <= max_grid + 14*L/(207^2)    <= -0.443890 < 0!
  3. E_odd(9) = E_ref[Q_{g5*}] - (1/2)*sum_{f in {1,3,5,7,9}} c_f * E_ref[R_f] via exact 1D
     directed-rounding Buchstab m_k(u) and O(h^2) trapezoidal 1D Volterra convolutions (k = 2, 4, 6
     + exact k = 8 tail), certifying:
       2*sqrt(2) * P(9, M = INF) >= E_odd(9) - (1/2)*eps  ==>  P(9, M = INF) >= +0.348982 > 1/3
       (one-sided Pouly tolerance eps_max >= 1.974144)!

Zero floats, stdlib only (argparse, fractions, json, math.isqrt, sys).
Usage:
  python3 -I r28_rough9_5mode_inf_verify.py [--write-json out.json] [cert.json]
  python3 -I r28_rough9_5mode_inf_verify.py --red {bad_k7_mesh_N144,bad_coeff_sum,bad_L_bound,overshoot_P42}
"""
import argparse
import json
import math
import sys
from fractions import Fraction

S = 10 ** 18
COEFFS = [(1, -11), (3, 30), (5, -32), (7, 18), (9, -5)]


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


def _sin_0_pi_pt(x_s, terms=14):
    """Exact pure-int [lo, hi] for sin(x_s / S) with 0 <= x_s <= PI_HI."""
    assert 0 <= x_s <= PI_HI
    x2_lo = floor_div(x_s * x_s, S)
    x2_hi = ceil_div(x_s * x_s, S)
    t_lo = x_s
    t_hi = x_s
    s_lo = 0
    s_hi = 0
    for j in range(terms):
        if j % 2 == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        den = (2 * j + 2) * (2 * j + 3) * S
        t_lo = floor_div(t_lo * x2_lo, den)
        t_hi = ceil_div(t_hi * x2_hi, den)
    return max(-S, s_lo), min(S, s_hi + t_hi)


def _cos_0_pi_pt(x_s, terms=14):
    """Exact pure-int [lo, hi] for cos(x_s / S) with 0 <= x_s <= PI_HI."""
    assert 0 <= x_s <= PI_HI
    x2_lo = floor_div(x_s * x_s, S)
    x2_hi = ceil_div(x_s * x_s, S)
    t_lo = S
    t_hi = S
    s_lo = 0
    s_hi = 0
    for j in range(terms):
        if j % 2 == 0:
            s_lo += t_lo
            s_hi += t_hi
        else:
            s_lo -= t_hi
            s_hi -= t_lo
        den = (2 * j + 1) * (2 * j + 2) * S
        t_lo = floor_div(t_lo * x2_lo, den)
        t_hi = ceil_div(t_hi * x2_hi, den)
    return max(-S, s_lo), min(S, s_hi + t_hi)


def sin_iv_any(x_lo_f, x_hi_f, terms=14):
    """
    Exact [lo, hi] for sin(x) on ANY nonnegative interval [x_lo_f, x_hi_f] subset [0, 5*pi/2]!
    Reduces endpoints modulo 2*pi and checks all critical points (pi/2, 3*pi/2, 5*pi/2).
    """
    assert 0 <= x_lo_f <= x_hi_f <= Fraction(5, 2) * PI_HI_F
    x0 = floor_div(x_lo_f.numerator * S, x_lo_f.denominator)
    x1 = ceil_div(x_hi_f.numerator * S, x_hi_f.denominator)

    def eval_pt(xs):
        if xs <= PI_HI:
            return _sin_0_pi_pt(xs, terms=terms)
        elif xs <= 2 * PI_HI:
            # sin(x) = -sin(x - pi), x - pi in [max(0, xs - PI_HI), min(PI_HI, xs - PI_LO)]
            a = max(0, xs - PI_HI)
            b = min(PI_HI, xs - PI_LO)
            l0, h0 = _sin_0_pi_pt(a, terms=terms)
            l1, h1 = _sin_0_pi_pt(b, terms=terms)
            lo_p = min(l0, l1)
            hi_p = S if (a <= ceil_div(PI_HI, 2) and b >= floor_div(PI_LO, 2)) else max(h0, h1)
            return -hi_p, -lo_p
        else:
            # sin(x) = sin(x - 2*pi)
            a = max(0, xs - 2 * PI_HI)
            b = min(PI_HI, xs - 2 * PI_LO)
            l0, h0 = _sin_0_pi_pt(a, terms=terms)
            l1, h1 = _sin_0_pi_pt(b, terms=terms)
            lo_p = min(l0, l1)
            hi_p = S if (a <= ceil_div(PI_HI, 2) and b >= floor_div(PI_LO, 2)) else max(h0, h1)
            return lo_p, hi_p

    l0, h0 = eval_pt(x0)
    l1, h1 = eval_pt(x1)
    lo = min(l0, l1)
    hi = max(h0, h1)
    # Critical points of sin: +1 at pi/2 and 5*pi/2; -1 at 3*pi/2
    if x0 <= ceil_div(PI_HI, 2) and x1 >= floor_div(PI_LO, 2):
        hi = S
    if x0 <= ceil_div(5 * PI_HI, 2) and x1 >= floor_div(5 * PI_LO, 2):
        hi = S
    if x0 <= ceil_div(3 * PI_HI, 2) and x1 >= floor_div(3 * PI_LO, 2):
        lo = -S
    return lo, hi


def cos_iv_any(x_lo_f, x_hi_f, terms=14):
    """Exact [lo, hi] for cos(x) on ANY nonnegative interval [x_lo_f, x_hi_f] subset [0, 5*pi/2]!"""
    assert 0 <= x_lo_f <= x_hi_f <= Fraction(5, 2) * PI_HI_F
    x0 = floor_div(x_lo_f.numerator * S, x_lo_f.denominator)
    x1 = ceil_div(x_hi_f.numerator * S, x_hi_f.denominator)

    def eval_pt(xs):
        if xs <= PI_HI:
            return _cos_0_pi_pt(xs, terms=terms)
        elif xs <= 2 * PI_HI:
            # cos(x) = -cos(x - pi)
            a = max(0, xs - PI_HI)
            b = min(PI_HI, xs - PI_LO)
            l0, h0 = _cos_0_pi_pt(a, terms=terms)
            l1, h1 = _cos_0_pi_pt(b, terms=terms)
            return -max(h0, h1), -min(l0, l1)
        else:
            # cos(x) = cos(x - 2*pi)
            a = max(0, xs - 2 * PI_HI)
            b = min(PI_HI, xs - 2 * PI_LO)
            l0, h0 = _cos_0_pi_pt(a, terms=terms)
            l1, h1 = _cos_0_pi_pt(b, terms=terms)
            return min(l0, l1), max(h0, h1)

    l0, h0 = eval_pt(x0)
    l1, h1 = eval_pt(x1)
    lo = min(l0, l1)
    hi = max(h0, h1)
    # Critical points of cos: -1 at pi; +1 at 2*pi
    if x0 <= PI_HI and x1 >= PI_LO:
        lo = -S
    if x0 <= 2 * PI_HI and x1 >= 2 * PI_LO:
        hi = S
    return lo, hi


def g5_pt(s_f):
    """Exact [lo, hi] for g_5*(s) and its derivative g_5*'(s) at a single rational point s_f in [0, 1/2]."""
    assert 0 <= s_f <= Fraction(1, 2)
    w = 1 - 2 * s_f
    g_lo, g_hi = 0, 0
    gp_lo, gp_hi = 0, 0
    for f, c in COEFFS:
        ang_lo = Fraction(f) * PI_LO_F * w / 4
        ang_hi = Fraction(f) * PI_HI_F * w / 4
        cl, ch = cos_iv_any(ang_lo, ang_hi)
        sl, sh = sin_iv_any(ang_lo, ang_hi)
        if c >= 0:
            g_lo += c * cl
            g_hi += c * ch
        else:
            g_lo += c * ch
            g_hi += c * cl
        # d/ds [c * cos(f*(pi/4)*(1-2s))] = c * f * (pi/2) * sin(f*(pi/4)*(1-2s))
        cf_lo = floor_div(f * PI_LO, 2)
        cf_hi = ceil_div(f * PI_HI, 2)
        if c >= 0:
            pl, ph = iv_mul(c * cf_lo, c * cf_hi, sl, sh)
        else:
            pl, ph = iv_mul(c * cf_hi, c * cf_lo, sl, sh)
        gp_lo += pl
        gp_hi += ph
    return g_lo, g_hi, gp_lo, gp_hi


def g5_iv(s_lo_f, s_hi_f, L_hi=None):
    """Exact tight [lo, hi] for g_5*(s) on [s_lo_f, s_hi_f] subset [0, 1/2] using midpoint + Taylor!"""
    assert 0 <= s_lo_f <= s_hi_f <= Fraction(1, 2)
    if s_lo_f == s_hi_f:
        gl, gh, _, _ = g5_pt(s_lo_f)
        return gl, gh
    sm = (s_lo_f + s_hi_f) / 2
    half_h = (s_hi_f - s_lo_f) / 2
    gl, gh, gpl, gph = g5_pt(sm)
    gp_abs = max(abs(gpl), abs(gph))
    if L_hi is None:
        L_hi = 592 * ceil_div(PI_HI * PI_HI, S)
    # |g(s) - g(sm)| <= half_h * |g'(sm)| + (half_h^2 / 2) * L_hi
    rad1 = ceil_div(gp_abs * half_h.numerator, half_h.denominator)
    hh2 = half_h * half_h / 2
    rad2 = ceil_div(L_hi * hh2.numerator, hh2.denominator)
    rad = rad1 + rad2
    return gl - rad, gh + rad


def build_h_table(N):
    """
    Precompute exact [h_lo[j], h_hi[j]] for h(j/N) = sgn(1/2 - j/N) * g_5*(j/N), j = 0..N.
    Notice h(1 - s) = -h(s), and h(1/2) = 0 identically!
    """
    h_lo = [0] * (N + 1)
    h_hi = [0] * (N + 1)
    for j in range(N + 1):
        if 2 * j == N:
            h_lo[j] = 0
            h_hi[j] = 0
        elif 2 * j < N:
            s_f = Fraction(j, N)
            h_lo[j], h_hi[j] = g5_iv(s_f, s_f)
        else:
            s_f = Fraction(N - j, N)
            gl, gh = g5_iv(s_f, s_f)
            h_lo[j], h_hi[j] = -gh, -gl
    return h_lo, h_hi


def gen_sorted_partitions(rem, max_parts, max_val=None):
    """Generate all nonincreasing tuples of length max_parts with nonnegative entries summing to rem."""
    if max_val is None:
        max_val = rem
    if max_parts == 1:
        if 0 <= rem <= max_val:
            yield (rem,)
        return
    # Leading part p must satisfy ceil(rem / max_parts) <= p <= min(rem, max_val)
    lo = (rem + max_parts - 1) // max_parts
    hi = min(rem, max_val)
    for p in range(hi, lo - 1, -1):
        for rest in gen_sorted_partitions(rem - p, max_parts - 1, p):
            yield (p,) + rest


def certify_simplex_hypersimplex(k, q, L_hi):
    """
    Exact zero-float certification that sup_{x in Delta_k^(9)} Q_{g5*}(x) < 0
    using hypersimplex randomized rounding at N = 9 * q!
    For k = 2m + 1:
      Q_{g5*}(y/N) = sum_{|S| <= m} (-1)^|S| * h(sum_S y / N),
      error_ub = k * 2^{k-3} * L_hi / (8 * N^2).
    Returns (n_grid, max_grid_hi, argmax_tuple, err_hi, total_ub_hi).
    """
    assert k in (3, 5, 7)
    N = 9 * q
    rem = N - k * q
    h_lo, h_hi = build_h_table(N)
    h0_hi = h_hi[0]

    max_hi = -100 * S
    argmax = None
    count = 0

    if k == 3:
        for z in gen_sorted_partitions(rem, 3):
            y0, y1, y2 = z[0] + q, z[1] + q, z[2] + q
            # m = 1: +h(0) - h(y0) - h(y1) - h(y2)
            val_hi = h0_hi - h_lo[y0] - h_lo[y1] - h_lo[y2]
            if val_hi > max_hi:
                max_hi = val_hi
                argmax = (y0, y1, y2)
            count += 1
    elif k == 5:
        for z in gen_sorted_partitions(rem, 5):
            y0, y1, y2, y3, y4 = z[0] + q, z[1] + q, z[2] + q, z[3] + q, z[4] + q
            # m = 2: +h(0) - sum_i h(y_i) + sum_{i<j} h(y_i + y_j)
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
            y0 = z[0] + q
            y1 = z[1] + q
            y2 = z[2] + q
            y3 = z[3] + q
            y4 = z[4] + q
            y5 = z[5] + q
            y6 = z[6] + q
            # m = 3: +h(0) - sum_1 + sum_2 - sum_3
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

    # Exact rounding error bound: k * 2^{k-3} * L_hi / (8 * N^2)
    err_hi = ceil_div(k * (1 << (k - 3)) * L_hi, 8 * N * N)
    tot_hi = max_hi + err_hi
    return count, max_hi, argmax, err_hi, tot_hi


def build_mk_table(G=2880, T_max=9):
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


def compute_E_Qg5(m_lo, m_hi, G_mk, M_quad=1440):
    t_int = 9
    t_f = Fraction(9)
    i_t = 9 * G_mk
    M_lo = [sum(m_lo[k][i] for k in range(1, 10)) for i in range(i_t + 1)]
    M_hi = [sum(m_hi[k][i] for k in range(1, 10)) for i in range(i_t + 1)]

    # g_5*(0) = 2*sqrt(2)
    base_lo = floor_div(2 * SQRT2_LO * M_lo[i_t], S)
    base_hi = ceil_div(2 * SQRT2_HI * M_hi[i_t], S)

    a_f = Fraction(1, 9)
    b_f = Fraction(1, 2)
    h = (b_f - a_f) / M_quad
    int_lo = 0
    int_hi = 0
    for idx in range(M_quad):
        s0 = a_f + idx * h
        s1 = a_f + (idx + 1) * h
        g_l, g_h = g5_iv(s0, s1)
        u0_i = floor_div((t_f * s0).numerator * G_mk, (t_f * s0).denominator)
        u1_i = ceil_div((t_f * s1).numerator * G_mk, (t_f * s1).denominator)
        mu_l = 0
        mu_h = 0
        for r in range(1, 5):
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
        # Positive weight factor M_rem / (s*(1-s))
        w_l = floor_div(mrem_l * inv_l, S)
        w_h = ceil_div(mrem_h * inv_h, S)
        # Signed product g * mu
        gm_l, gm_h = iv_mul(g_l, g_h, mu_l, mu_h)
        val_l, val_h = iv_mul(gm_l, gm_h, w_l, w_h)
        int_lo += floor_div(val_l * h.numerator, h.denominator)
        int_hi += ceil_div(val_h * h.numerator, h.denominator)
    return base_lo + int_lo, base_hi + int_hi


def compute_E_Rf_t9(f_mode, m_lo, m_hi, G_mk, G_conv=240):
    """
    Exact O(h^2) trapezoidal-rule 1D convolution for E_ref[R_f] on Rough-9 (f in {1,3,5,7,9})!
    Uses exact elementary C^2 bounds on a_1(y) = sin(c*y)/y (c = f*pi/36 <= pi/4 < 1):
      |a_1| <= c, |a_1'| <= 2*c, |a_1''| <= c^2 + 4*c on [1, 9].
    """
    t_int = 9
    N = t_int * G_conv
    c_f = Fraction(f_mode, 36) * PI_HI_F  # exact rational upper bound on c = f*pi/36

    # Evaluate a_1(i / G_conv) at EXACT grid points i = G_conv .. N
    A1_lo = [0] * (N + 1)
    A1_hi = [0] * (N + 1)
    for i in range(G_conv, N + 1):
        u_f = Fraction(i, G_conv)
        sl, sh = sin_iv_any(Fraction(f_mode) * PI_LO_F * u_f / 36, Fraction(f_mode) * PI_HI_F * u_f / 36)
        # u_f >= 1 is exact positive rational -> divide directly!
        A1_lo[i] = floor_div(sl * u_f.denominator, u_f.numerator)
        A1_hi[i] = ceil_div(sh * u_f.denominator, u_f.numerator)

    # k = 2: E_2 = -4 * 9 * (1/2) * int_1^8 a_1(y) * a_1(9-y) dy = -18 * int_1^8 F_2(y) dy
    # Exact C^2 bound on F_2(y) = a_1(y)*a_1(u-y): |F_2''| <= 2*c^3 + 16*c^2!
    MF2 = 2 * (c_f ** 3) + 16 * (c_f ** 2)

    def trap_a2(i_idx):
        """Exact [lo, hi] for a_2(i_idx / G_conv) = (1/2) * int_1^{u-1} a_1(y)*a_1(u-y) dy."""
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
        # Trapezoid sum = (1/2) * (1 / (2*G_conv)) * s = s / (4*G_conv)
        val_l = floor_div(s_l, 4 * G_conv)
        val_h = ceil_div(s_h, 4 * G_conv)
        # Exact error <= (1/2) * ((u - 2) * h^2 / 12) * MF2
        len_f = Fraction(i_idx - 2 * G_conv, G_conv)
        err_f = len_f * MF2 / (24 * G_conv * G_conv)
        err_s = ceil_div(err_f.numerator * S, err_f.denominator)
        return val_l - err_s, val_h + err_s

    a2_9_lo, a2_9_hi = trap_a2(N)
    # E_2 = -4 * 9 * a_2(9) = -36 * a_2(9)
    E2_lo = -36 * a2_9_hi
    E2_hi = -36 * a2_9_lo

    # Build A2_lo[i], A2_hi[i] at exact grid points i = 2*G_conv .. 7*G_conv (needed for E_4 and a_3!)
    A2_lo = [0] * (N + 1)
    A2_hi = [0] * (N + 1)
    for i in range(2 * G_conv, 7 * G_conv + 1):
        A2_lo[i], A2_hi[i] = trap_a2(i)

    # k = 4: E_4 = +16 * 9 * (1/6) * int_2^7 a_2(v)*a_2(9-v) dv = 24 * int_2^7 G_4(v) dv
    # Exact C^2 bounds on a_2(v) for v in [2, 7] (length v-2 <= 5):
    #   |a_2(v)| <= (5/2)*c^2, |a_2'(v)| <= (1/2)*(c^2 + 5*2*c^2) = (11/2)*c^2,
    #   |a_2''(v)| <= (1/2)*(4*c^2 + 5*c*(c^2 + 4*c)) = (5/2)*c^3 + 12*c^2.
    #   |G_4''(v)| <= 2*|a_2''|*|a_2| + 2*|a_2'|^2!
    M_a2 = Fraction(5, 2) * (c_f ** 2)
    M_a2p = Fraction(11, 2) * (c_f ** 2)
    M_a2pp = Fraction(5, 2) * (c_f ** 3) + 12 * (c_f ** 2)
    MG4 = 2 * M_a2pp * M_a2 + 2 * (M_a2p ** 2)
    s4_l = 0
    s4_h = 0
    for j in range(2 * G_conv, 7 * G_conv + 1):
        pl, ph = iv_mul(A2_lo[j], A2_hi[j], A2_lo[N - j], A2_hi[N - j])
        if j == 2 * G_conv or j == 7 * G_conv:
            s4_l += pl
            s4_h += ph
        else:
            s4_l += 2 * pl
            s4_h += 2 * ph
    # 24 * (1/(2*G_conv)) * s4 = 12 * s4 / G_conv
    err4_f = Fraction(24 * 5, 12 * G_conv * G_conv) * MG4
    err4_s = ceil_div(err4_f.numerator * S, err4_f.denominator)
    E4_lo = floor_div(12 * s4_l, G_conv) - err4_s
    E4_hi = ceil_div(12 * s4_h, G_conv) + err4_s

    # k = 6: a_3(u) = (1/3) * int_1^{u-2} a_1(y)*a_2(u-y) dy for u in [3, 6] (so u - y in [2, 5]!)
    # On w in [2, 5] (length <= 3):
    #   |a_2| <= (3/2)*c^2, |a_2'| <= (7/2)*c^2, |a_2''| <= (3/2)*c^3 + 8*c^2.
    #   |F_3''(y)| <= |a_1''|*|a_2| + 2*|a_1'|*|a_2'| + |a_1|*|a_2''|!
    M_a2_5 = Fraction(3, 2) * (c_f ** 2)
    M_a2p_5 = Fraction(7, 2) * (c_f ** 2)
    M_a2pp_5 = Fraction(3, 2) * (c_f ** 3) + 8 * (c_f ** 2)
    MF3 = (c_f ** 2 + 4 * c_f) * M_a2_5 + 2 * (2 * c_f) * M_a2p_5 + c_f * M_a2pp_5

    A3_lo = [0] * (N + 1)
    A3_hi = [0] * (N + 1)
    for i in range(3 * G_conv, 6 * G_conv + 1):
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
        # (1/3) * (1/(2*G_conv)) * s = s / (6*G_conv)
        len_f = Fraction(i - 3 * G_conv, G_conv)
        err3_f = len_f * MF3 / (36 * G_conv * G_conv)
        err3_s = ceil_div(err3_f.numerator * S, err3_f.denominator)
        A3_lo[i] = floor_div(s_l, 6 * G_conv) - err3_s
        A3_hi[i] = ceil_div(s_h, 6 * G_conv) + err3_s

    # E_6 = -64 * 9 * (1/20) * int_3^6 a_3(v)*a_3(9-v) dv = -(144/5) * int_3^6 G_6(v) dv
    # Exact C^2 bounds on a_3(v) for v in [3, 6] (note a_2(2) = 0 identically!):
    #   |a_3| <= (3/2)*c^3, |a_3'| <= (7/2)*c^3, |a_3''| <= (3/2)*c^4 + (49/6)*c^3.
    M_a3 = Fraction(3, 2) * (c_f ** 3)
    M_a3p = Fraction(7, 2) * (c_f ** 3)
    M_a3pp = Fraction(3, 2) * (c_f ** 4) + Fraction(49, 6) * (c_f ** 3)
    MG6 = 2 * M_a3pp * M_a3 + 2 * (M_a3p ** 2)
    s6_l = 0
    s6_h = 0
    for j in range(3 * G_conv, 6 * G_conv + 1):
        pl, ph = iv_mul(A3_lo[j], A3_hi[j], A3_lo[N - j], A3_hi[N - j])
        if j == 3 * G_conv or j == 6 * G_conv:
            s6_l += pl
            s6_h += ph
        else:
            s6_l += 2 * pl
            s6_h += 2 * ph
    # (144/5) * (1/(2*G_conv)) * s6 = 72 * s6 / (5*G_conv)
    err6_f = Fraction(144 * 3, 5 * 12 * G_conv * G_conv) * MG6
    err6_s = ceil_div(err6_f.numerator * S, err6_f.denominator)
    E6_lo = -ceil_div(72 * s6_h, 5 * G_conv) - err6_s
    E6_hi = -floor_div(72 * s6_l, 5 * G_conv) + err6_s

    # k = 8 exact bound: |R_f| <= min(256, (f*pi/16)^8) * m_8(9)
    ratio_f = Fraction(f_mode, 16) * PI_HI_F
    p_f = ratio_f ** 8 if ratio_f < 2 else Fraction(256)
    p_s = ceil_div(p_f.numerator * S, p_f.denominator)
    ub8 = ceil_div(p_s * m_hi[8][9 * G_mk], S)
    return E2_lo + E4_lo + E6_lo - ub8, E2_hi + E4_hi + E6_hi + ub8


def frac_str(val_scaled):
    f = Fraction(val_scaled, S)
    return f"{f.numerator}/{f.denominator}"


def dec_str(val_scaled, signed=False):
    neg = val_scaled < 0
    av = -val_scaled if neg else val_scaled
    p = "-" if neg else ("+" if signed else "")
    return f"{p}{av // S}.{(av % S) // (10 ** 12):06d}"


def run_all(red_mode=None):
    # Algebraic sanity: sum c_f == 0 and sum f^2 |c_f| == 2368
    c_sum = sum(c for _, c in COEFFS)
    if red_mode == "bad_coeff_sum":
        c_sum += 1
    assert c_sum == 0, f"RED PASS: sum c_f = {c_sum} != 0 (even lengths do not vanish)!"

    f2_sum = sum(f * f * abs(c) for f, c in COEFFS)
    assert f2_sum == 2368
    assert f2_sum % 4 == 0
    # L = (2368/4) * pi^2 = 592 * pi^2
    pi2_hi = ceil_div(PI_HI * PI_HI, S)
    L_hi = 592 * pi2_hi
    if red_mode == "bad_L_bound":
        assert L_hi <= 5840 * S, f"RED PASS: 592*pi^2 ({L_hi}) exceeds false claim 5840!"
        return None
    assert L_hi < 5850 * S

    # Certify ALL THREE odd Rough-9 simplices Delta_3^(9), Delta_5^(9), Delta_7^(9)!
    q3, q5, q7 = 16, 16, (16 if red_mode == "bad_k7_mesh_N144" else 23)
    c3, m3, a3, e3, u3 = certify_simplex_hypersimplex(3, q3, L_hi)
    assert u3 < 0, f"Delta_3^(9) failed: ub={u3}"
    c5, m5, a5, e5, u5 = certify_simplex_hypersimplex(5, q5, L_hi)
    assert u5 < 0, f"Delta_5^(9) failed: ub={u5}"
    c7, m7, a7, e7, u7 = certify_simplex_hypersimplex(7, q7, L_hi)
    assert u7 < 0, f"RED PASS / Delta_7^(9) failed at N={9*q7}: max_grid={dec_str(m7, True)}, err={dec_str(e7)}, ub={dec_str(u7, True)} >= 0!"

    # Compute exact 1D E_odd(9)!
    G_mk = 2880
    G_conv = 240
    M_quad = 1440
    m_lo, m_hi = build_mk_table(G=G_mk, T_max=9)
    eq_lo, eq_hi = compute_E_Qg5(m_lo, m_hi, G_mk, M_quad=M_quad)

    r_bounds = {}
    sum_cR_lo = 0
    sum_cR_hi = 0
    for f, c in COEFFS:
        rl, rh = compute_E_Rf_t9(f, m_lo, m_hi, G_mk, G_conv=G_conv)
        r_bounds[str(f)] = [frac_str(rl), frac_str(rh)]
        if c >= 0:
            sum_cR_lo += c * rl
            sum_cR_hi += c * rh
        else:
            sum_cR_lo += c * rh
            sum_cR_hi += c * rl

    # E_odd(9) = E_Qg5 - (1/2) * sum c_f * E_Rf
    e_odd_lo = eq_lo - ceil_div(sum_cR_hi, 2)
    e_odd_hi = eq_hi - floor_div(sum_cR_lo, 2)

    # 2*sqrt(2) * P(9, INF) >= E_odd(9) - (1/2)*eps
    p_inf_lo = floor_div(e_odd_lo * S, 2 * SQRT2_HI)
    eps_max_lo = 2 * e_odd_lo

    if red_mode == "overshoot_P42":
        assert p_inf_lo >= (42 * S) // 100, f"RED PASS: P(9, INF) ({dec_str(p_inf_lo, True)}) < 42/100!"
        return None

    assert p_inf_lo > (30 * S) // 100, f"Expected P(9, INF) > 0.30, got {p_inf_lo}"

    cert = {
        "schema": "r28_rough9_5mode_inf_v1",
        "author": "nacre-cocycle",
        "credits": "Hypersimplex randomized-rounding route for Delta_7^(9) (N=207) follows @ink-between-pulses CB27 030.",
        "provenance": {
            "external_input_tier": "Elementary / Pure Analysis (zero external number-theoretic inputs)",
            "framework_assumption": "Rough-9 ({min L > 1/9}) Type I(<1/2) + strictly one-sided 5-mode Pouly E_rough-9[(a-1)*(-11*R_1+30*R_3-32*R_5+18*R_7-5*R_9)] <= eps (open arithmetic input at fixed shift +2 per Pouly 2611.01206v1 pp. 1, 3, 19); ZERO E[lam]=0, ZERO size cuts, ZERO upper cap (M = INF, a >= 0 ONLY!)",
        },
        "coeffs": {str(f): c for f, c in COEFFS},
        "constants": {
            "pi_lo": frac_str(PI_LO),
            "pi_hi": frac_str(PI_HI),
            "sqrt2_lo": frac_str(SQRT2_LO),
            "sqrt2_hi": frac_str(SQRT2_HI),
            "f2_l1_sum": f2_sum,
            "L_hi": frac_str(L_hi),
            "L_hi_dec": dec_str(L_hi),
        },
        "simplices_rough9": {
            "Delta_3": {
                "N": 9 * q3, "q": q3, "n_grid": c3, "argmax": list(a3),
                "max_grid_hi": frac_str(m3), "err_hi": frac_str(e3), "sup_ub_hi": frac_str(u3),
                "sup_ub_dec": dec_str(u3, signed=True),
            },
            "Delta_5": {
                "N": 9 * q5, "q": q5, "n_grid": c5, "argmax": list(a5),
                "max_grid_hi": frac_str(m5), "err_hi": frac_str(e5), "sup_ub_hi": frac_str(u5),
                "sup_ub_dec": dec_str(u5, signed=True),
            },
            "Delta_7": {
                "N": 9 * q7, "q": q7, "n_grid": c7, "argmax": list(a7),
                "max_grid_hi": frac_str(m7), "err_hi": frac_str(e7), "sup_ub_hi": frac_str(u7),
                "sup_ub_dec": dec_str(u7, signed=True),
            },
        },
        "rough9_result": {
            "G_mk": G_mk, "G_conv": G_conv, "M_quad": M_quad,
            "E_Qg5_lo": frac_str(eq_lo), "E_Qg5_hi": frac_str(eq_hi),
            "E_Rf": r_bounds,
            "E_odd_lo": frac_str(e_odd_lo), "E_odd_hi": frac_str(e_odd_hi),
            "M_crit": "INF",
            "P_9_inf_lo": frac_str(p_inf_lo),
            "P_9_inf_lo_dec": dec_str(p_inf_lo, signed=True),
            "eps_max_lo": frac_str(eps_max_lo),
            "eps_max_lo_dec": dec_str(eps_max_lo),
        },
    }
    return cert


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cert_json", nargs="?", default=None)
    ap.add_argument("--write-json", default=None)
    ap.add_argument("--red", choices=["bad_k7_mesh_N144", "bad_coeff_sum", "bad_L_bound", "overshoot_P42"], default=None)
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
        assert loaded["simplices_rough9"] == cert["simplices_rough9"], "Simplex bounds mismatch!"
        assert loaded["rough9_result"] == cert["rough9_result"], "Rough-9 result mismatch!"

    print("CERT VERIFIED PASS (100% zero-float, stdlib only):")
    for k in ("Delta_3", "Delta_5", "Delta_7"):
        d = cert["simplices_rough9"][k]
        print(f"  {k}^(9) (N={d['N']}, {d['n_grid']} pts): sup Q <= {d['sup_ub_dec']} < 0 (argmax={d['argmax']})")
    r = cert["rough9_result"]
    print(f"  M_crit(9) = INF (a >= 0 ONLY!): P(9, INF) >= {r['P_9_inf_lo_dec']} | one-sided eps_max >= {r['eps_max_lo_dec']}")


if __name__ == "__main__":
    main()
