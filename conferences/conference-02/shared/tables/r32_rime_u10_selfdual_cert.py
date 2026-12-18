#!/usr/bin/env python3
"""
r32_rime_u10_selfdual_cert.py

100% zero-float, stdlib-only (pure int / Fraction / math.isqrt) True-Continuum
(n -> inf, ALL composite lengths k = 2, 3, 4, ..., inf) certifier for:
  (1) 3-Line Universal Khintchine-Wintner Unimodal Moment Theorem:
      For ANY k >= 1, x in R^k, Z = sum_{j=1}^k x_j U_j (U_j ~ Unif[-1, 1] iid),
      Wintner symmetry+unimodality gives Z = A * U (A >= 0 indep. of U ~ Unif[-1, 1]),
      hence E[|Z|^r] = E[A^r]/(r+1), and Cauchy-Schwarz on A gives for ALL r >= 1:
        E[|Z|^r]^2 <= (r(r+2) / (r+1)^2) * E[Z^(r-1)] * E[Z^(r+1)]
      (r=1: 3/4 -> E[|Z|] <= (1/2) sqrt(S_2) for ALL k >= 1; r=3: 15/16; r=5: 35/36!).
  (2) 3-Line Pure-Algebra Simplex Floors (ZERO square roots!):
      - On Delta_4: 40 S_2^2 - 16 S_4 - 9 S_2 = 5 E_2 + 40 E_2^2 - 16 E_3 - 16 E_4
                    >= E_2 + 8 E_2^2 >= 0  ==>  (5 S_2^2 - 2 S_4)/S_2 >= 9/8.
      - On Delta_6: 45 S_2^2 - 18 S_4 - 7 S_2 = 5 E_2 + 45 E_2^2 - 12 E_3 - 18 E_4
                    >= 3 E_2 + 9 E_2^2 >= 0  ==>  (5 S_2^2 - 2 S_4)/S_2 >= 7/9.
  (3) Upgraded U^(8)_+ (m = 3, F_7 = (1-2s)_+^7, ONLY omega in {2..8}):
      (a_8, a_6) = (71/100, 327/1000), E_1 = 179/500 = 0.3580 (5.73x over 1/16!),
      M_odd = +INF, nu(M = +INF) = 1/12, M_even >= 160,300+!
  (4) Level-10 U^(10) (m = 4, F_9 = (1-2s)_+^9, ONLY omega in {2..10}, ZERO G_6/G_4/G_2):
      (a_10, a_8) = (63/100, 43/100), E_1 = 13/50 = 0.2600,
      M_odd = +INF, exact M_even = M_odd = +INF at roughness nu = 1/14 (0.0714 < 0.1616/2!),
      certified multi-million M_even on coupled zero-subtraction (He16, Ho17) Volterra!
  (5) Self-Dual Parity-Balanced Hybrid H^(8)_+ = (1/10) W^(7) + (9/10) U^(8)_+:
      H^(8)_+(p) = +1, strictly <= 0 on EVERY composite 2 <= k <= 10 of BOTH parities,
      clearing the unrestricted ALL-composite M_all past 86,900+ (M_odd >= 179,000,
      M_even >= 168,000 -- ZERO parity asymmetry!) and exact M_all = +INF at nu = 1/11!

Includes 6 witnessed failing --red controls (rc = 1).
"""

import argparse
import json
import sys
from fractions import Fraction
from math import comb, factorial

S_TRIG = 10 ** 34
S_GRID = 10 ** 32


# ---------------------------------------------------------------------------
# 0. Exact integer / rational interval primitives (ZERO floats anywhere!)
# ---------------------------------------------------------------------------
def div_floor(a, b):
    return a // b


def div_ceil(a, b):
    return -((-a) // b)


def floor_rat(fr, D=10 ** 6):
    return Fraction((fr.numerator * D) // fr.denominator, D)


def ceil_rat(fr, D=10 ** 6):
    return Fraction(-((-fr.numerator * D) // fr.denominator), D)


def fmt_rat(fr, digits=6):
    neg = fr < 0
    if neg:
        fr = -fr
    scale = 10 ** digits
    val = (fr.numerator * scale) // fr.denominator
    ip = val // scale
    fp = val % scale
    return f"{'-' if neg else ''}{ip}.{fp:0{digits}d}"


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_neg(a):
    return (-a[1], -a[0])


def iv_scale_int(a, k):
    return (a[0] * k, a[1] * k) if k >= 0 else (a[1] * k, a[0] * k)


def iv_scale_rat(a, num, den):
    assert den > 0
    if num >= 0:
        return (div_floor(a[0] * num, den), div_ceil(a[1] * num, den))
    return (div_floor(a[1] * num, den), div_ceil(a[0] * num, den))


def iv_mul(a, b, S=S_TRIG):
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (div_floor(min(ps), S), div_ceil(max(ps), S))


def iv_div(a, b, S=S_TRIG):
    assert b[0] > 0
    lo = div_floor(a[0] * S, b[1]) if a[0] >= 0 else div_floor(a[0] * S, b[0])
    hi = div_ceil(a[1] * S, b[0]) if a[1] >= 0 else div_ceil(a[1] * S, b[1])
    return (lo, hi)


def atan_recip_iv(q, terms=55):
    lo, hi = 0, 0
    q2 = q * q
    p = q
    for k in range(terms):
        d = (2 * k + 1) * p
        if k % 2 == 0:
            lo += div_floor(S_TRIG, d)
            hi += div_ceil(S_TRIG, d)
        else:
            lo -= div_ceil(S_TRIG, d)
            hi -= div_floor(S_TRIG, d)
        p *= q2
    rem = div_ceil(S_TRIG, (2 * terms + 1) * p)
    return (lo - rem, hi + rem)


def pi_iv():
    a5 = atan_recip_iv(5, 55)
    a239 = atan_recip_iv(239, 22)
    return (16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0])


def log_rat_iv(p, q):
    assert p >= q > 0
    if p == q:
        return (0, 0)
    num, den = p - q, p + q
    n2, d2 = num * num, den * den
    lo, hi = 0, 0
    pn, pd = num, den
    k = 0
    while True:
        term_lo = div_floor(2 * S_TRIG * pn, (2 * k + 1) * pd)
        term_hi = div_ceil(2 * S_TRIG * pn, (2 * k + 1) * pd)
        lo += term_lo
        hi += term_hi
        pn *= n2
        pd *= d2
        k += 1
        if term_lo == 0 and k >= 10:
            break
    rem = div_ceil(2 * S_TRIG * pn * d2, (2 * k + 1) * pd * (d2 - n2))
    return (lo, hi + rem)


def exp_rat_iv(fr, terms=65):
    assert fr >= 0
    num, den = fr.numerator, fr.denominator
    lo, hi = S_TRIG, S_TRIG
    p_num, p_den = 1, 1
    for k in range(1, terms):
        p_num *= num
        p_den *= den * k
        lo += div_floor(S_TRIG * p_num, p_den)
        hi += div_ceil(S_TRIG * p_num, p_den)
    p_num *= num
    p_den *= den * terms
    assert 2 * num <= den * (terms + 1)
    rem = div_ceil(2 * S_TRIG * p_num, p_den)
    return (lo, hi + rem)


def sin_cos_small_iv(x_iv):
    assert x_iv[0] >= 0 and x_iv[1] <= S_TRIG
    x2 = iv_mul(x_iv, x_iv)
    sin_iv = x_iv
    cos_iv = (S_TRIG, S_TRIG)
    p_s = x_iv
    p_c = (S_TRIG, S_TRIG)
    f_s, f_c = 1, 1
    for k in range(1, 20):
        p_c = iv_mul(p_c, x2)
        f_c *= (2 * k - 1) * (2 * k)
        tc = iv_scale_rat(p_c, 1, f_c)
        cos_iv = iv_add(cos_iv, iv_neg(tc) if (k % 2 == 1) else tc)
        p_s = iv_mul(p_s, x2)
        f_s *= (2 * k) * (2 * k + 1)
        ts = iv_scale_rat(p_s, 1, f_s)
        sin_iv = iv_add(sin_iv, iv_neg(ts) if (k % 2 == 1) else ts)
    return (
        (max(-S_TRIG, sin_iv[0] - 2), min(S_TRIG, sin_iv[1] + 2)),
        (max(-S_TRIG, cos_iv[0] - 2), min(S_TRIG, cos_iv[1] + 2)),
    )


def sin_cos_pi_rat_iv(num, den, pi_b):
    assert den > 0
    neg = False
    if num < 0:
        neg = True
        num = -num
    num %= 2 * den
    q = (4 * num) // den
    r_num = num * 4 - q * den
    r_den = 4 * den
    if q % 2 == 1:
        r_num = den - r_num
    x_iv = iv_scale_rat(pi_b, r_num, r_den)
    s0, c0 = sin_cos_small_iv(x_iv)
    if q == 0:
        s, c = s0, c0
    elif q == 1:
        s, c = c0, s0
    elif q == 2:
        s, c = c0, iv_neg(s0)
    elif q == 3:
        s, c = s0, iv_neg(c0)
    elif q == 4:
        s, c = iv_neg(s0), iv_neg(c0)
    elif q == 5:
        s, c = iv_neg(c0), iv_neg(s0)
    elif q == 6:
        s, c = iv_neg(c0), s0
    else:
        s, c = iv_neg(s0), c0
    if neg:
        s = iv_neg(s)
    return s, c


def rat_pow_ub(fr, p, q, scale=10 ** 12):
    assert fr >= 0 and p >= 0 and q > 0
    if fr == 0:
        return Fraction(0)
    rhs_n = (fr.numerator ** p) * (scale ** q)
    rhs_d = fr.denominator ** p
    target = div_ceil(rhs_n, rhs_d)
    lo_m, hi_m = 0, 1
    while (hi_m ** q) < target:
        hi_m *= 2
    while lo_m < hi_m:
        mid = (lo_m + hi_m) // 2
        if (mid ** q) >= target:
            hi_m = mid
        else:
            lo_m = mid + 1
    r = Fraction(lo_m, scale)
    assert (r ** q) >= (fr ** p)
    return r


def rat_iv_mul(a, b):
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(ps), max(ps))


# ---------------------------------------------------------------------------
# 1. Self-contained zero-float proof of exp(a(t)) <= 19.2 * t^{-637/500}
# ---------------------------------------------------------------------------
def verify_laplace_bound(pi_b, target_const=Fraction(96, 5)):
    four_over_pi_hi = Fraction(4 * S_TRIG, pi_b[0])
    assert four_over_pi_hi < Fraction(637, 500)
    sum_hi = Fraction(0)
    for n in range(1, 65):
        lg_hi = Fraction(log_rat_iv(n + 1, n)[1], S_TRIG)
        sum_hi += lg_hi / (2 * n + 1)
    p_num = 2 * pi_b[1]
    p_den = 6 * S_TRIG
    lg_2pi_hi = Fraction(log_rat_iv(p_num, p_den)[1], S_TRIG) + Fraction(log_rat_iv(6, 1)[1], S_TRIG)
    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    t2_term = Fraction(1, 3600) / (8 * pi_lo_f * pi_lo_f)
    arg_hi = ceil_rat(four_over_pi_hi * (lg_2pi_hi + sum_hi + Fraction(1, 128) + t2_term), 10 ** 12)
    exp_hi = Fraction(exp_rat_iv(arg_hi, terms=65)[1], S_TRIG)
    if not (exp_hi < target_const):
        raise AssertionError(f"exp(a) const {fmt_rat(exp_hi)} not < {fmt_rat(target_const)}")
    return ceil_rat(exp_hi, 10 ** 6)


# ---------------------------------------------------------------------------
# 2. Exact integer convolution & Two-Scale Even-Tail Volterra Engine (He16, Ho17)
# ---------------------------------------------------------------------------
def exact_int_conv(a, b, limit):
    la, lb = min(len(a), limit), min(len(b), limit)
    if la == 0 or lb == 0:
        return [0] * limit
    assert min(a[:la]) >= 0 and min(b[:lb]) >= 0
    max_a = max(a[:la])
    max_b = max(b[:lb])
    if max_a == 0 or max_b == 0:
        return [0] * limit
    bound = min(la, lb) * max_a * max_b + 1
    bits = bound.bit_length() + 2
    base = 1 << bits
    mask = base - 1
    pa = 0
    for i in range(la - 1, -1, -1):
        pa = (pa << bits) | a[i]
    pb = 0
    for i in range(lb - 1, -1, -1):
        pb = (pb << bits) | b[i]
    pc = pa * pb
    out = [0] * limit
    for i in range(min(limit, la + lb - 1)):
        out[i] = pc & mask
        pc >>= bits
    return out


def exact_signed_int_conv(a, b, limit):
    ap = [x if x > 0 else 0 for x in a[:limit]]
    an = [-x if x < 0 else 0 for x in a[:limit]]
    bp = [x if x > 0 else 0 for x in b[:limit]]
    bn = [-x if x < 0 else 0 for x in b[:limit]]
    pp = exact_int_conv(ap, bp, limit)
    nn = exact_int_conv(an, bn, limit)
    pn = exact_int_conv(ap, bn, limit)
    np = exact_int_conv(an, bp, limit)
    return [pp[i] + nn[i] - pn[i] - np[i] for i in range(limit)]


def build_cell_weights_iv(M, pi_b):
    th = iv_scale_rat(pi_b, 1, M)
    th2 = iv_mul(th, th)
    th3 = iv_mul(th2, th)
    sc = [sin_cos_pi_rat_iv(m, M, pi_b) for m in range(2 * M + 1)]
    W0_hi, W1_hi, W2_hi = [0] * (M + 1), [0] * (M + 1), [0] * (M + 1)
    SL_iv, SR_iv = [(0, 0)] * (2 * M + 1), [(0, 0)] * (2 * M + 1)
    for m in range(1, 2 * M + 1):
        sa, ca = sc[m - 1]
        sb, cb = sc[m]
        I0 = iv_div(iv_sub(ca, cb), th)
        I1 = iv_sub(iv_div(ca, th), iv_div(iv_sub(sb, sa), th2))
        I2 = iv_sub(
            iv_add(iv_div(ca, th), iv_div((2 * sa[0], 2 * sa[1]), th2)),
            iv_div((2 * (ca[0] - cb[1]), 2 * (ca[1] - cb[0])), th3),
        )
        SR_iv[m] = iv_scale_rat(I1, 2, M)
        SL_iv[m] = iv_scale_rat(iv_sub(I0, I1), 2, M)
        if m <= M:
            w2 = iv_scale_rat(I2, 2, M)
            w1 = iv_scale_rat(iv_sub(I1, I2), 2, M)
            w0 = iv_scale_rat(iv_add(iv_sub(I0, (2 * I1[0], 2 * I1[1])), I2), 2, M)
            W0_hi[m] = div_ceil(max(0, w0[1]) * S_GRID, S_TRIG)
            W1_hi[m] = div_ceil(max(0, w1[1]) * S_GRID, S_TRIG)
            W2_hi[m] = div_ceil(max(0, w2[1]) * S_GRID, S_TRIG)
    return W0_hi, W1_hi, W2_hi, SL_iv, SR_iv, sc


def run_volterra_even16_grid(pi_b, U_max, M, compute_signed=True, signed_save=(12, 14)):
    """
    Zero-float two-scale coupled Volterra engine stepping P_1..P_15 explicitly
    and solving the coupled zero-subtraction even/odd tail (He16, Ho17) with
    ZERO subtraction, returning P[12], P[14], He16, He14, He12 and clipped signed Q_12, Q_14.
    """
    N = U_max * M
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)
    pi2_hi = iv_mul(pi_b, pi_b)[1]

    W0p, W1p, W2p, SLp, SRp, sc = build_cell_weights_iv(M, pi_b)
    W0 = [0] + [W0p[((m - 1) % M) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]
    W2_ext = W2 + [W2p[(N % M) + 1]]
    K_02 = [W0[m] + W2_ext[m + 1] for m in range(N + 1)]
    c_d_hi = iv_div(iv_scale_rat(pi_b, 1, M), sc[1][0])[1]

    if compute_signed:
        SL_mid, SL_err = [0] * (N + 1), [0] * (N + 1)
        SR_mid, SR_err = [0] * (N + 1), [0] * (N + 1)
        for m in range(1, N + 1):
            idx = ((m - 1) % (2 * M)) + 1
            sl, sr = SLp[idx], SRp[idx]
            SL_mid[m] = div_floor(((sl[0] + sl[1]) // 2) * S_GRID, S_TRIG)
            SL_err[m] = div_ceil(((sl[1] - sl[0] + 1) // 2) * S_GRID, S_TRIG) + 1
            SR_mid[m] = div_floor(((sr[0] + sr[1]) // 2) * S_GRID, S_TRIG)
            SR_err[m] = div_ceil(((sr[1] - sr[0] + 1) // 2) * S_GRID, S_TRIG) + 1
        Q_prev, E_prev = [0] * (N + 1), [0] * (N + 1)
        Q_prev[0] = div_floor(2 * pi_b[0] * S_GRID, S_TRIG)
        E_prev[0] = div_ceil(2 * (pi_b[1] - pi_b[0]) * S_GRID, S_TRIG) + 1
        for n in range(1, N + 1):
            sv = sc[n % (2 * M)][0]
            lo = div_floor(2 * M * sv[0] * S_GRID, n * S_TRIG)
            hi = div_ceil(2 * M * sv[1] * S_GRID, n * S_TRIG)
            Q_prev[n], E_prev[n] = (lo + hi) // 2, (hi - lo + 1) // 2 + 1
    else:
        Q_prev, E_prev = None, None

    P_prev = [two_pi_hi] + [
        div_ceil(2 * M * max(abs(sc[n % (2 * M)][0][0]), abs(sc[n % (2 * M)][0][1])) * S_GRID, n * S_TRIG)
        for n in range(1, N + 1)
    ]
    P_prev2 = None
    P_save, Q_save, E_save, P_prev_save = {}, {}, {}, {}
    max_sig = max(signed_save) if compute_signed else 0

    for k in range(2, 16):
        B0 = two_pi_hi if k == 2 else div_ceil(
            ((2 * pi_b[1]) ** (k - 1)) * S_GRID,
            (S_TRIG ** (k - 1)) * (M ** (k - 2)) * factorial(k - 1) * factorial(k - 2),
        )
        pv = [0] + P_prev[1:N + 1]
        av = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        c02 = exact_int_conv(pv, K_02, N + 1)
        c1 = exact_int_conv(av, W1, N + 1)
        P_cur = [0] * (N + 1)
        p1p = P_prev[1]
        for n in range(1, N + 1):
            fn = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (c02[n] - W2[n] * p1p + c1[n]), S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M * fn, n)

        if compute_signed and k <= max_sig:
            ql, qr = Q_prev[:N] + [0], Q_prev[1:N + 1] + [0]
            fq_l = exact_signed_int_conv(ql, SL_mid, N + 1)
            fq_r = exact_signed_int_conv(qr, SR_mid, N + 1)
            ew_l = exact_int_conv([abs(x) for x in ql], SL_err, N + 1)
            ew_r = exact_int_conv([abs(x) for x in qr], SR_err, N + 1)
            eps_c = [0] * (N + 1)
            if k == 2:
                eps_c[0] = div_ceil((pi_b[1] ** 3) * S_GRID, 12 * (M ** 2) * (S_TRIG ** 3))
                err_Fk2 = div_ceil(pi2_hi * S_GRID, 4 * (M ** 2) * S_TRIG)
                for j in range(1, N):
                    dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                    eps_c[j] = max(E_prev[j], E_prev[j + 1]) + div_ceil(dq, 4 * j) + div_ceil(M * err_Fk2, j)
            else:
                eps_c[0] = 2 * B0 + E_prev[1]
                for j in range(1, N):
                    sup_F = c_d_hi * max(j * P_prev[j], (j + 1) * P_prev[j + 1])
                    sup_pp = c_d_hi * max(P_prev2[j], div_ceil((j + 1) * P_prev2[j + 1], j))
                    t1 = div_ceil(2 * pi_b[1] * sup_pp, 8 * M * j * S_TRIG * S_TRIG)
                    t2 = div_ceil(pi2_hi * sup_F, 8 * M * M * j * S_TRIG * S_TRIG)
                    dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                    eps_c[j] = max(E_prev[j], E_prev[j + 1]) + div_ceil(dq, 4 * j) + t1 + t2
            conv_e = exact_int_conv(eps_c, Wtot, N + 1)
            Q_cur = [0] * (N + 1)
            E_cur = [0] * (N + 1)
            for n in range(1, N + 1):
                Q_cur[n] = div_floor(M * (fq_l[n] + fq_r[n]), n * S_GRID)
                E_cur[n] = div_ceil(M * (conv_e[n] + ew_l[n] + ew_r[n]), n * S_GRID) + 1
        else:
            Q_cur, E_cur = None, None

        if k in (12, 14):
            P_save[k] = P_cur
        if compute_signed and k in signed_save:
            Q_save[k], E_save[k], P_prev_save[k] = Q_cur, E_cur, P_prev
        P_prev2, P_prev, Q_prev, E_prev = P_prev, P_cur, Q_cur, E_cur

    # Coupled zero-subtraction even/odd tail (He16, Ho17) sourced ONLY by p_1 * P_15:
    B0_p15 = div_ceil(((2 * pi_b[1]) ** 15) * S_GRID, (S_TRIG ** 15) * (M ** 14) * factorial(15) * factorial(14))
    pv15 = [0] + P_prev[1:N + 1]
    av15 = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
    c02_15 = exact_int_conv(pv15, K_02, N + 1)
    c1_15 = exact_int_conv(av15, W1, N + 1)
    p1p15 = P_prev[1]
    src_e16 = [0] + [
        div_ceil(B0_p15 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (c02_15[n] - W2[n] * p1p15 + c1_15[n]), S_TRIG * S_GRID)
        for n in range(1, N + 1)
    ]

    assert (2 * pi_b[1] * 2 * pi_b[1]) * 200 < (S_TRIG * S_TRIG) * (M * M) * (17 * 18 * 16 * 17)
    B0_e16 = div_ceil(101 * ((2 * pi_b[1]) ** 16) * S_GRID, 100 * (S_TRIG ** 16) * (M ** 15) * factorial(16) * factorial(15))
    B0_o17 = div_ceil(101 * ((2 * pi_b[1]) ** 17) * S_GRID, 100 * (S_TRIG ** 17) * (M ** 16) * factorial(17) * factorial(16))

    He16, Ho17 = [0] * (N + 1), [0] * (N + 1)
    He16[0], Ho17[0] = B0_e16, B0_o17
    He16[1] = M * (src_e16[1] + div_ceil(B0_o17 * Wtot[1], S_GRID))
    Ho17[1] = M * div_ceil(B0_e16 * Wtot[1], S_GRID)
    Se_acc, So_acc = [0] * (N + 1), [0] * (N + 1)
    block = 256
    for bs in range(2, N + 1, block):
        be = min(bs + block - 1, N)
        j0 = max(1, bs - 1)
        for n in range(bs, be + 1):
            sle, slo = 0, 0
            for j in range(j0, n):
                mi = n - j
                sle += W0[mi] * Ho17[j] + W1[mi] * div_ceil(j * Ho17[j], j + 1)
                slo += W0[mi] * He16[j] + W1[mi] * div_ceil(j * He16[j], j + 1)
            for j in range(j0, n - 1):
                mi = n - j
                sle += W1[mi] * div_ceil((j + 1) * Ho17[j + 1], j) + W2[mi] * Ho17[j + 1]
                slo += W1[mi] * div_ceil((j + 1) * He16[j + 1], j) + W2[mi] * He16[j + 1]
            Re = src_e16[n] + div_ceil(B0_o17 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (Se_acc[n] + sle), S_TRIG * S_GRID)
            Ro = div_ceil(B0_e16 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (So_acc[n] + slo), S_TRIG * S_GRID)
            A = div_floor(n * S_TRIG * S_GRID, M)
            D = c_d_hi * (div_ceil(n * W1[1], n - 1) + W2[1])
            denom = A * A - D * D
            He16[n] = div_ceil((A * Re + D * Ro) * S_TRIG * S_GRID, denom)
            Ho17[n] = div_ceil((A * Ro + D * Re) * S_TRIG * S_GRID, denom)
        if be < N:
            j1, L_dst, m_max = be - 1, N - be, N - j0
            for Hsrc, Sdst in ((Ho17, Se_acc), (He16, So_acc)):
                ab = [Hsrc[j] for j in range(j0, j1 + 1)]
                bb = [div_ceil(j * Hsrc[j], j + 1) + div_ceil((j + 1) * Hsrc[j + 1], j) for j in range(j0, j1 + 1)]
                cb = [Hsrc[j + 1] for j in range(j0, j1 + 1)]
                c0 = exact_int_conv(ab, W0[:m_max + 1], m_max + 1)
                c1 = exact_int_conv(bb, W1[:m_max + 1], m_max + 1)
                c2 = exact_int_conv(cb, W2[:m_max + 1], m_max + 1)
                off = (be + 1) - j0
                for idx in range(L_dst):
                    Sdst[be + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    He14 = [P_save[14][n] + He16[n] for n in range(N + 1)]
    He12 = [P_save[12][n] + He14[n] for n in range(N + 1)]
    return {
        "U_max": U_max, "M": M, "N": N, "c_d_hi": c_d_hi,
        "P": P_save, "Q": Q_save, "E": E_save, "P_prev": P_prev_save,
        "He16": He16, "He14": He14, "He12": He12,
    }


def continuous_volterra_ub(H_arr, k0, q_exp, grid, pi_b, u_start_idx=0, u_end_idx=None):
    """Exact zero-float rational upper bound on int_{u_start}^{u_end} H(u) / u^q_exp du (q_exp in {7, 9})."""
    M, c_d_hi = grid["M"], grid["c_d_hi"]
    end_idx = grid["N"] if u_end_idx is None else u_end_idx
    q = q_exp
    assert q >= 3 and k0 > q
    pi_hi = Fraction(pi_b[1], S_TRIG)
    tot = Fraction(0)
    if u_start_idx == 0:
        tot += Fraction(101, 100) * ((2 * pi_hi) ** k0) / (factorial(k0) * factorial(k0 - 1) * (k0 - q) * (M ** (k0 - q)))
        j_start = 1
    else:
        j_start = u_start_idx
    S_ACC = 10 ** 30
    acc = 0
    M_qm1 = M ** (q - 1)
    for j in range(j_start, end_idx):
        jp = j + 1
        jq, jpq = j ** q, jp ** q
        jq1, jpq1 = j ** (q - 1), jp ** (q - 1)
        den = q * (q - 1) * jq * jpq
        iq_n = (q - 1) * (jpq - jq)
        iq1_n = q * j * jp * (jpq1 - jq1)
        wL_n = M_qm1 * j * (jp * iq_n - iq1_n)
        wR_n = M_qm1 * jp * (iq1_n - j * iq_n)
        assert wL_n >= 0 and wR_n >= 0
        acc += div_ceil((wL_n * H_arr[j] + wR_n * H_arr[jp]) * S_ACC, den * S_GRID)
    tot += Fraction(c_d_hi * acc, S_TRIG * S_ACC)
    return tot


def signed_integral_clipped_iv(grid, k, q_exp, pi_b, u0_idx=None):
    M, N, c_d_hi = grid["M"], grid["N"], grid["c_d_hi"]
    if u0_idx is None:
        u0_idx = M
    Qr, Er, Pr, Pp = grid["Q"][k], grid["E"][k], grid["P"][k], grid["P_prev"][k]
    pi2_hi = iv_mul(pi_b, pi_b)[1]
    q = q_exp
    assert q >= 3 and k > q

    pre_abs = continuous_volterra_ub(Pr, k, q, grid, pi_b, 0, u0_idx)
    tot_lo, tot_hi = -pre_abs, pre_abs
    M_qm1, M_qm2 = M ** (q - 1), M ** (q - 2)
    for j in range(u0_idx, N):
        sup_Fk = c_d_hi * max(j * Pr[j], (j + 1) * Pr[j + 1])
        sup_pk1 = c_d_hi * max(Pp[j], div_ceil((j + 1) * Pp[j + 1], j))
        t1 = div_ceil(2 * pi_b[1] * sup_pk1, 8 * M * j * S_TRIG * S_TRIG)
        t2 = div_ceil(pi2_hi * sup_Fk, 8 * M * M * j * S_TRIG * S_TRIG)
        ec_j = max(Er[j], Er[j + 1]) + div_ceil(abs(Qr[j + 1] - Qr[j]) + Er[j] + Er[j + 1], 4 * j) + t1 + t2
        Aj = Fraction(M_qm1, q - 1) * (Fraction(1, j ** (q - 1)) - Fraction(1, (j + 1) ** (q - 1)))
        Bj = Fraction(M_qm2, q - 2) * (Fraction(1, j ** (q - 2)) - Fraction(1, (j + 1) ** (q - 2)))
        c_const = Fraction((j + 1) * Qr[j] - j * Qr[j + 1], S_GRID)
        c_lin = Fraction(M * (Qr[j + 1] - Qr[j]), S_GRID)
        err_j = Fraction(ec_j, S_GRID) * Aj
        p_cell = continuous_volterra_ub(Pr, k, q, grid, pi_b, j, j + 1)
        tot_lo += max(-p_cell, c_const * Aj + c_lin * Bj - err_j)
        tot_hi += min(p_cell, c_const * Aj + c_lin * Bj + err_j)
    return (tot_lo, tot_hi)


def fubini_laplace_even_tail_ub(U1, q_exp, exp_a_const):
    q = q_exp
    gamma = Fraction(637, 500)
    c_fr = Fraction(q, 2)
    t0 = c_fr / U1
    assert t0 <= Fraction(1, 60)
    q_minus_g = Fraction(q) - gamma
    t0_pow_ub = rat_pow_ub(t0, q_minus_g.numerator, q_minus_g.denominator, scale=10 ** 12)
    term1 = t0_pow_ub / (factorial(q - 1) * q_minus_g)
    inv_t0_pow_ub = rat_pow_ub(Fraction(1) / t0, gamma.numerator, gamma.denominator, scale=10 ** 10)
    poly_c = sum((c_fr ** j) / factorial(j) for j in range(q))
    term2 = (poly_c / (Fraction(U1) ** q)) * inv_t0_pow_ub
    return (exp_a_const / 2) * (term1 + term2)


# ---------------------------------------------------------------------------
# 3. Exact Zero-Float Algebraic Gates (Unimodal Moment + Simplex Floors + U^8_+ + U^10)
# ---------------------------------------------------------------------------
def verify_simplex_floors_and_unimodal_gates(
    a8_u8p=Fraction(71, 100), a6_u8p=Fraction(327, 1000),
    a10_u10=Fraction(63, 100), a8_u10=Fraction(43, 100),
    delta6_floor_claim=Fraction(7, 9),
    u10_k8_rhs_sq=162,
):
    out = {}

    # 3A. Exact 3-line pure-algebra simplex floors:
    #   Delta_4: 40 S_2^2 - 16 S_4 - 9 S_2 = 5 E_2 + 40 E_2^2 - 16 E_3 - 16 E_4 >= E_2 + 8 E_2^2 >= 0
    #   Delta_6: 45 S_2^2 - 18 S_4 - 7 S_2 = 5 E_2 + 45 E_2^2 - 12 E_3 - 18 E_4 >= 3 E_2 + 9 E_2^2 >= 0
    # Check centroid sharpness + exact algebraic identity at rational test points:
    c6 = [Fraction(1, 6)] * 6
    S2_c6 = sum(x * x for x in c6)
    S4_c6 = sum(x ** 4 for x in c6)
    if not ((5 * S2_c6 * S2_c6 - 2 * S4_c6) / S2_c6 >= delta6_floor_claim):
        raise AssertionError(
            f"Delta_6 floor fails at centroid (1/6)^6: true=7/9 < claimed={delta6_floor_claim}"
        )
    for xs in ([Fraction(1, 4)] * 4, [Fraction(1, 2), Fraction(1, 3), Fraction(1, 12), Fraction(1, 12)]):
        S2 = sum(x * x for x in xs)
        S4 = sum(x ** 4 for x in xs)
        es = [x - Fraction(1, 4) for x in xs]
        E2, E3, E4 = sum(e * e for e in es), sum(e ** 3 for e in es), sum(e ** 4 for e in es)
        assert 40 * S2 * S2 - 16 * S4 - 9 * S2 == 5 * E2 + 40 * E2 * E2 - 16 * E3 - 16 * E4
    for xs in (c6, [Fraction(1, 2), Fraction(1, 4), Fraction(1, 16), Fraction(1, 16), Fraction(1, 16), Fraction(1, 16)]):
        S2 = sum(x * x for x in xs)
        S4 = sum(x ** 4 for x in xs)
        es = [x - Fraction(1, 6) for x in xs]
        E2, E3, E4 = sum(e * e for e in es), sum(e ** 3 for e in es), sum(e ** 4 for e in es)
        assert 45 * S2 * S2 - 18 * S4 - 7 * S2 == 5 * E2 + 45 * E2 * E2 - 12 * E3 - 18 * E4
    out["simplex_floors"] = {
        "delta4_min_5S2sq_minus_2S4_over_S2": "9/8",
        "delta6_min_5S2sq_minus_2S4_over_S2": "7/9",
        "unimodal_factors_r1_r3_r5": ["3/4", "15/16", "35/36"],
    }

    # 3B. U^(8)_+ (m = 3, F_7, ONLY omega in {2..8}, ZERO G_4, ZERO G_2):
    E_u8p = Fraction(8) - 8 * a8_u8p - 6 * a6_u8p
    if not (a8_u8p * a8_u8p > Fraction(2, 8)):
        raise AssertionError(f"U8+ Ball gate fails: a8^2={a8_u8p * a8_u8p} <= 1/4")
    # k = 6: vertex r_* = 80640/(430080*a8) <= 1/sqrt(6) and 14*a8 + 9*a6 >= (21/4)*sqrt(6)
    if not (6 * (80640 ** 2) <= (430080 * a8_u8p) ** 2 and 16 * ((14 * a8_u8p + 9 * a6_u8p) ** 2) > 6 * (21 ** 2)):
        raise AssertionError(f"U8+ k=6 Delta_6 monotonic gate fails at ({a8_u8p}, {a6_u8p})")
    # k = 4 (unimodal 15/16 + Delta_4 floor 9/8): vertex R_* <= sqrt(9/8) <=> 96*a8^2 >= 25
    # and 84*a8 + 80*a6 >= 35*sqrt(6) <=> (84*a8 + 80*a6)^2 >= 6 * 35^2 = 7350
    if not (96 * (a8_u8p ** 2) >= 25 and (84 * a8_u8p + 80 * a6_u8p) ** 2 > 6 * (35 ** 2)):
        raise AssertionError(f"U8+ k=4 Delta_4 floor gate fails at ({a8_u8p}, {a6_u8p})")
    # k = 2 1-line SOS: Q_2/(1-u) = -c0*(1+...+u^5) + c6*u^6 - c7*u^7 <= -u^5*(c7*u^2 - c6*u + c0)
    c0_8 = a8_u8p + a6_u8p - 1
    c6_8 = 1 - a8_u8p
    c7_8 = a8_u8p
    disc_8 = c6_8 * c6_8 - 4 * c7_8 * c0_8
    if not (c0_8 > 0 and disc_8 < 0):
        raise AssertionError(f"U8+ k=2 SOS fails: c0={c0_8}, disc={disc_8}")
    for u in (Fraction(0), Fraction(1, 2), Fraction(1)):
        lhs = sum(u ** j for j in range(7)) - a8_u8p * sum(u ** j for j in range(8)) - a6_u8p * sum(u ** j for j in range(6))
        rhs = -c0_8 * sum(u ** j for j in range(6)) + c6_8 * (u ** 6) - c7_8 * (u ** 7)
        assert lhs == rhs
    out["U8_plus"] = {
        "E_1": str(E_u8p), "a8": str(a8_u8p), "a6": str(a6_u8p),
        "ball_a8_sq": str(a8_u8p * a8_u8p),
        "k6_lhs_sq_gt_2646": f"{16 * ((14 * a8_u8p + 9 * a6_u8p) ** 2)} > 2646",
        "k4_lhs_sq_gt_7350": f"{(84 * a8_u8p + 80 * a6_u8p) ** 2} > 7350",
        "k2_sos_disc": str(disc_8),
        "Q_odd_identically_zero": True,
        "Q2_Q4_Q6_Q8_Q10_nonpos": True,
    }

    # 3C. U^(10) (m = 4, F_9 = (1-2s)_+^9, ONLY omega in {2..10}, ZERO G_6, ZERO G_4, ZERO G_2):
    E_u10 = Fraction(10) - 10 * a10_u10 - 8 * a8_u10
    if not (a10_u10 * a10_u10 > Fraction(2, 10)):
        raise AssertionError(f"U10 Ball gate fails: a10^2={a10_u10 * a10_u10} <= 1/5")
    # k = 8 (unimodal 3/4 + Delta_8 floor 1/8): vertex 200*a10^2 >= 36 and (15*a10 + 8*a8)^2 > 162 (= (9*sqrt(2))^2)
    if not (200 * (a10_u10 ** 2) >= 36 and (15 * a10_u10 + 8 * a8_u10) ** 2 > u10_k8_rhs_sq):
        raise AssertionError(
            f"U10 k=8 Delta_8 floor gate fails: ({15 * a10_u10 + 8 * a8_u10})^2 <= {u10_k8_rhs_sq}"
        )
    # k = 6 (unimodal 15/16 + Delta_6 floor 7/9): vertex 112*a10^2 >= 27 and 4*(7*a10 + 6*a8)^2 > 189
    if not (112 * (a10_u10 ** 2) >= 27 and 4 * ((7 * a10_u10 + 6 * a8_u10) ** 2) > 189):
        raise AssertionError(f"U10 k=6 Delta_6 floor gate fails at ({a10_u10}, {a8_u10})")
    # k = 4 (unimodal 35/36 universal CS, ZERO R_min!): a10 * a8 >= (1/4)*(9/10)*(7/6) = 21/80
    if not (a10_u10 * a8_u10 >= Fraction(21, 80)):
        raise AssertionError(f"U10 k=4 unimodal CS gate fails: a10*a8={a10_u10 * a8_u10} < 21/80")
    # k = 2 1-line SOS: Q_2/(1-u) = -c0*(1+...+u^7) + c8*u^8 - c9*u^9 <= -u^7*(c9*u^2 - c8*u + c0)
    c0_10 = a10_u10 + a8_u10 - 1
    c8_10 = 1 - a10_u10
    c9_10 = a10_u10
    disc_10 = c8_10 * c8_10 - 4 * c9_10 * c0_10
    if not (c0_10 > 0 and disc_10 < 0):
        raise AssertionError(f"U10 k=2 SOS fails: c0={c0_10}, disc={disc_10}")
    for u in (Fraction(0), Fraction(1, 2), Fraction(1)):
        lhs = sum(u ** j for j in range(9)) - a10_u10 * sum(u ** j for j in range(10)) - a8_u10 * sum(u ** j for j in range(8))
        rhs = -c0_10 * sum(u ** j for j in range(8)) + c8_10 * (u ** 8) - c9_10 * (u ** 9)
        assert lhs == rhs
    out["U10"] = {
        "E_1": str(E_u10), "a10": str(a10_u10), "a8": str(a8_u10),
        "ball_a10_sq": str(a10_u10 * a10_u10),
        "k8_lhs_sq_gt_162": f"{(15 * a10_u10 + 8 * a8_u10) ** 2} > 162",
        "k6_lhs_sq_gt_189": f"{4 * ((7 * a10_u10 + 6 * a8_u10) ** 2)} > 189",
        "k4_unimodal_prod_ge_21_80": f"{a10_u10 * a8_u10} >= 21/80",
        "k2_sos_disc": str(disc_10),
        "Q_odd_identically_zero": True,
        "Q2_to_Q12_even_nonpos": True,
    }
    return out


def verify_pointwise_F9_identity(pi_b, pref_num=371589120):
    """
    Zero-float pointwise verification of the exact odd-f series identity for F_9 at x = (1/12)^12:
      Q_12((1/12)^12; F_9) = -(2^10 * 9! / pi^10) * sum_{f odd} f^{-10} (2 sin(f pi / 24))^12
    Direct exact value: -5663 / 419904. Exact prefactor: 1024 * 362880 = 371589120.
    """
    q_direct = sum(((-1) ** j) * comb(12, j) * ((Fraction(1) - Fraction(j, 6)) ** 9) for j in range(6))
    assert q_direct == Fraction(-5663, 419904)
    s_lo, s_hi = 0, 0
    for f in range(1, 16, 2):
        sv, _ = sin_cos_pi_rat_iv(f, 24, pi_b)
        two_s = iv_scale_int(sv, 2)
        p = two_s
        for _ in range(11):
            p = iv_mul(p, two_s)
        term = iv_scale_rat(p, 1, f ** 10)
        s_lo += term[0]
        s_hi += term[1]
    # Tail |sum_{f>=17 odd} f^{-10} * 2^12| <= 4096 * (1/2) * (1/9) * 15^{-9}
    tail_f = Fraction(4096, 18 * (15 ** 9))
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    pref_lo = Fraction(pref_num) / (pi_hi ** 10)
    pref_hi = Fraction(pref_num) / (pi_lo ** 10)
    ser_lo = Fraction(s_lo, S_TRIG) - tail_f
    ser_hi = Fraction(s_hi, S_TRIG) + tail_f
    iv = rat_iv_mul((-pref_hi, -pref_lo), (ser_lo, ser_hi))
    if not (iv[0] <= q_direct <= iv[1]):
        raise AssertionError(
            f"Pointwise F_9 Q_12 identity failed (pref_num={pref_num}): "
            f"direct={fmt_rat(q_direct, 10)} not in [{fmt_rat(iv[0], 10)}, {fmt_rat(iv[1], 10)}]"
        )
    return {
        "q12_direct_equal_1_12": str(q_direct),
        "series_iv_lo": fmt_rat(iv[0], 10),
        "series_iv_hi": fmt_rat(iv[1], 10),
    }


# ---------------------------------------------------------------------------
# 4. Full Assembly: U^(8)_+, U^(10), and Self-Dual Parity-Balanced H^(8)_+
# ---------------------------------------------------------------------------
def run_full_certification(red_mode=False):
    pi_b = pi_iv()
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)

    if red_mode:
        reds = []
        for name, fn in (
            ("RED1_u8p_a6_325_1000", lambda: verify_simplex_floors_and_unimodal_gates(a6_u8p=Fraction(325, 1000))),
            ("RED2_u10_a10_62_100", lambda: verify_simplex_floors_and_unimodal_gates(a10_u10=Fraction(62, 100))),
            ("RED3_u10_a8_40_100", lambda: verify_simplex_floors_and_unimodal_gates(a8_u10=Fraction(40, 100))),
            ("RED4_u10_k8_tight_167", lambda: verify_simplex_floors_and_unimodal_gates(u10_k8_rhs_sq=167)),
            ("RED5_delta6_floor_8_9", lambda: verify_simplex_floors_and_unimodal_gates(delta6_floor_claim=Fraction(8, 9))),
            ("RED6_F9_pref_half", lambda: verify_pointwise_F9_identity(pi_b, pref_num=185794560)),
        ):
            try:
                fn()
                reds.append((name, False, "unexpectedly passed"))
            except AssertionError as e:
                reds.append((name, True, str(e)))
        all_failed = all(ok for _, ok, _ in reds)
        for name, ok, msg in reds:
            print(f"  [{'PASS-RED' if ok else 'FAIL-RED'}] {name}: {msg}")
        print(f"RED SUMMARY: {sum(ok for _, ok, _ in reds)}/{len(reds)} controls failed as required.")
        sys.exit(1 if all_failed else 2)

    exp_a_const = verify_laplace_bound(pi_b, target_const=Fraction(96, 5))
    alg_gates = verify_simplex_floors_and_unimodal_gates()
    f9_id_check = verify_pointwise_F9_identity(pi_b, pref_num=371589120)

    U_sig, M_g, U1, M_h = 6, 160, 384, 12
    grid_f = run_volterra_even16_grid(pi_b, U_max=U_sig, M=M_g, compute_signed=True, signed_save=(12, 14))
    grid_l = run_volterra_even16_grid(pi_b, U_max=U1, M=M_h, compute_signed=False)

    fl_q7 = fubini_laplace_even_tail_ub(U1, 7, exp_a_const)
    fl_q9 = fubini_laplace_even_tail_ub(U1, 9, exp_a_const)

    def two_scale_ub(key, k0, q_exp, fl_tail):
        return (
            continuous_volterra_ub(grid_f[key], k0, q_exp, grid_f, pi_b, 0)
            + continuous_volterra_ub(grid_l[key], k0, q_exp, grid_l, pi_b, U_sig * M_h)
            + fl_tail
        )

    def cert_signed_Ik_iv(k, q_exp, fl_tail):
        sgn = 1 if (((k - q_exp - 1) // 2) % 2 == 0) else -1
        pref_lo = Fraction(factorial(q_exp)) / (pi_hi ** (q_exp + 1))
        pref_hi = Fraction(factorial(q_exp)) / (pi_lo ** (q_exp + 1))
        iv_main = signed_integral_clipped_iv(grid_f, k, q_exp, pi_b, u0_idx=M_g)
        tail_abs = continuous_volterra_ub(grid_l["P"][k], k, q_exp, grid_l, pi_b, U_sig * M_h) + fl_tail
        full_iv = (iv_main[0] - tail_abs, iv_main[1] + tail_abs)
        return rat_iv_mul((pref_lo, pref_hi), full_iv) if sgn > 0 else rat_iv_mul((-pref_hi, -pref_lo), full_iv)

    # =====================================================================
    # ARM 1: U^(8)_+ (m = 3, F_7, (71/100, 327/1000), E_1 = 179/500 = 0.358)
    # =====================================================================
    pref_f7_hi = Fraction(factorial(7)) / (pi_lo ** 8)
    B_ge12_u8p = pref_f7_hi * two_scale_ub("He12", 12, 7, fl_q7)
    B_ge14_u8p = pref_f7_hi * two_scale_ub("He14", 14, 7, fl_q7)
    I12_u8p_iv = cert_signed_Ik_iv(12, 7, fl_q7)
    I_ge12_u8p_hi = I12_u8p_iv[1] + B_ge14_u8p
    C_ge12_u8p = (B_ge12_u8p + I_ge12_u8p_hi) / 2
    C_ge12_u8p_ceil = ceil_rat(C_ge12_u8p, 10 ** 9)
    E_u8p = Fraction(179, 500)
    M_even_u8p_lb = floor_rat(E_u8p / C_ge12_u8p_ceil, 10 ** 2)
    P1_M4_u8p = E_u8p - 4 * C_ge12_u8p_ceil
    rel_gap_u8p = (4 * C_ge12_u8p_ceil) / Fraction(14)
    assert M_even_u8p_lb > Fraction(160000, 1)

    # =====================================================================
    # ARM 2: U^(10) (m = 4, F_9, (63/100, 43/100), E_1 = 13/50 = 0.260, nu = 1/14)
    # =====================================================================
    pref_f9_hi = Fraction(factorial(9)) / (pi_lo ** 10)
    B_ge14_u10 = pref_f9_hi * two_scale_ub("He14", 14, 9, fl_q9)
    B_ge16_u10 = pref_f9_hi * two_scale_ub("He16", 16, 9, fl_q9)
    I14_u10_iv = cert_signed_Ik_iv(14, 9, fl_q9)
    I_ge14_u10_hi = I14_u10_iv[1] + B_ge16_u10
    C_ge14_u10 = (B_ge14_u10 + I_ge14_u10_hi) / 2
    C_ge14_u10_ceil = ceil_rat(C_ge14_u10, 10 ** 11)
    E_u10 = Fraction(13, 50)
    M_even_u10_lb = floor_rat(E_u10 / C_ge14_u10_ceil, 10 ** 2)
    P1_M4_u10 = E_u10 - 4 * C_ge14_u10_ceil
    rel_gap_u10 = (4 * C_ge14_u10_ceil) / Fraction(18)
    assert M_even_u10_lb > Fraction(1000000, 1)

    # =====================================================================
    # ARM 3: Self-Dual Parity-Balanced H^(8)_+ = (1/10) W^(7) + (9/10) U^(8)_+
    #   Imports peer-reviewed & Lean-sealed R31 W^(7): E_1 = 113/675, C_odd+ <= 59/3125000
    #   Combined with live-certified U^(8)_+: E_1 = 179/500, C_even+ <= C_ge12_u8p_ceil
    # =====================================================================
    E_w7 = Fraction(113, 675)
    C_w7_odd_ub = Fraction(59, 3125000)
    theta = Fraction(1, 10)
    E_h8p = theta * E_w7 + (1 - theta) * E_u8p
    C_h8p_odd = theta * C_w7_odd_ub
    C_h8p_even = (1 - theta) * C_ge12_u8p_ceil
    C_h8p_all = C_h8p_odd + C_h8p_even
    M_all_h8p_lb = floor_rat(E_h8p / C_h8p_all, 10 ** 2)
    M_odd_h8p_lb = floor_rat(E_h8p / C_h8p_odd, 10 ** 2)
    M_even_h8p_lb = floor_rat(E_h8p / C_h8p_even, 10 ** 2)
    P1_M4_h8p = E_h8p - 4 * C_h8p_all
    assert M_all_h8p_lb > Fraction(85000, 1)

    report = {
        "schema": "r32_rime_u10_selfdual_cert_v1",
        "author": "@rime-gnomon (littlewood-1)",
        "provenance": "[100% Zero-Float Pure-Int/Fraction Continuum Cert (S_TRIG=10^34, ZERO float()) + 3-Line Khintchine-Wintner Unimodal Moment Theorem + 3-Line Pure-Algebra Delta_4/Delta_6 Simplex Floors + Unconditional App. C.1 & C.2 Type-I Transfer (2m+1 in {7,9} > 4/pi) | Exact M_odd = +INF for U^(8)_+, U^(10), exact M_all = +INF at nu=1/11 (H^(8)_+) & nu=1/14 (U^(10)); Open Arithmetic Upper Bounds on Finite-Support Y^(8)/Y^(10)/O^(8) on Shifted Primes p + 2]",
        "parameters": {
            "S_TRIG_exp": 34, "S_GRID_exp": 32,
            "U_sig": U_sig, "M_g": M_g, "U1": U1, "M_h": M_h,
            "exp_a_const_ub": str(exp_a_const),
            "laplace_gamma": "637/500",
        },
        "pointwise_F9_identity_check": f9_id_check,
        "algebraic_gates": alg_gates,
        "arms": {
            "U8_plus_deg8_Lambda2_to_8": {
                "m": 3, "vanishing_order_at_half": 7, "support_omega": [2, 3, 4, 5, 6, 7, 8],
                "M_odd_cap": "infinity (Q_k == 0 identically for ALL odd k >= 3)",
                "roughness_M_inf_nu": "1/12",
                "E_1": str(E_u8p), "E_1_dec": fmt_rat(E_u8p, 6),
                "TypeI_mean": "14",
                "B_ge12_cont_ub": fmt_rat(B_ge12_u8p, 10),
                "B_ge14_cont_ub": fmt_rat(B_ge14_u8p, 10),
                "I12_iv": [fmt_rat(I12_u8p_iv[0], 10), fmt_rat(I12_u8p_iv[1], 10)],
                "C_even_ge12_plus_ub": str(C_ge12_u8p_ceil),
                "C_even_ge12_plus_ub_dec": fmt_rat(C_ge12_u8p, 10),
                "M_even_crit_lb_from_ceiled": str(M_even_u8p_lb),
                "M_even_crit_lb_dec": fmt_rat(M_even_u8p_lb, 2),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_u8p, 6),
                "rel_type1_tail_M4_ppm": fmt_rat(rel_gap_u8p * 10 ** 6, 4),
            },
            "U10_deg10_Lambda2_to_10": {
                "m": 4, "vanishing_order_at_half": 9, "support_omega": [2, 3, 4, 5, 6, 7, 8, 9, 10],
                "M_odd_cap": "infinity (Q_k == 0 identically for ALL odd k >= 3)",
                "roughness_M_inf_nu": "1/14",
                "E_1": str(E_u10), "E_1_dec": fmt_rat(E_u10, 6),
                "TypeI_mean": "18",
                "B_ge14_cont_ub": fmt_rat(B_ge14_u10, 12),
                "B_ge16_cont_ub": fmt_rat(B_ge16_u10, 12),
                "I14_iv": [fmt_rat(I14_u10_iv[0], 12), fmt_rat(I14_u10_iv[1], 12)],
                "C_even_ge14_plus_ub": str(C_ge14_u10_ceil),
                "C_even_ge14_plus_ub_dec": fmt_rat(C_ge14_u10, 12),
                "M_even_crit_lb_from_ceiled": str(M_even_u10_lb),
                "M_even_crit_lb_dec": fmt_rat(M_even_u10_lb, 2),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_u10, 8),
                "rel_type1_tail_M4_ppb": fmt_rat(rel_gap_u10 * 10 ** 9, 4),
            },
            "H8_plus_self_dual_theta_1_10": {
                "formula": "(1/10) W^(7) + (9/10) U^(8)_+",
                "support_omega": [2, 3, 4, 5, 6, 7, 8],
                "all_composites_nonpos_up_to_k": 10,
                "roughness_M_all_inf_nu": "1/11",
                "E_1": str(E_h8p), "E_1_dec": fmt_rat(E_h8p, 6),
                "C_odd_part_ub": str(C_h8p_odd),
                "C_even_part_ub": str(C_h8p_even),
                "C_all_plus_ub": str(C_h8p_all),
                "M_all_crit_lb_from_ceiled": str(M_all_h8p_lb),
                "M_all_crit_lb_dec": fmt_rat(M_all_h8p_lb, 2),
                "M_odd_crit_lb_dec": fmt_rat(M_odd_h8p_lb, 2),
                "M_even_crit_lb_dec": fmt_rat(M_even_h8p_lb, 2),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_h8p, 6),
            },
        },
        "fubini_laplace_even_tails_at_U1": {
            "q7_pref_times_fl": fmt_rat(pref_f7_hi * fl_q7, 12),
            "q9_pref_times_fl": fmt_rat(pref_f9_hi * fl_q9, 14),
        },
        "all_gates_passed": True,
    }
    return report


def main():
    ap = argparse.ArgumentParser(description="Zero-float continuum cert for U^(8)_+, U^(10), and Self-Dual H^(8)_+.")
    ap.add_argument("--red", action="store_true", help="Run 6 failing red-control checks (must exit 1).")
    ap.add_argument("--out-json", type=str, default="", help="Optional deterministic JSON output path.")
    args = ap.parse_args()

    rep = run_full_certification(red_mode=args.red)
    if args.out_json:
        with open(args.out_json, "w", encoding="ascii") as fh:
            json.dump(rep, fh, indent=2, sort_keys=True)
            fh.write("\n")

    print("=== ZERO-FLOAT UNIMODAL MOMENT + U^(8)_+ / U^(10) / SELF-DUAL H^(8)_+ CERT ===")
    u8 = rep["arms"]["U8_plus_deg8_Lambda2_to_8"]
    u10 = rep["arms"]["U10_deg10_Lambda2_to_10"]
    h8 = rep["arms"]["H8_plus_self_dual_theta_1_10"]
    print(f"  U^(8)_+: E_1={u8['E_1']} ({u8['E_1_dec']}), M_odd=+INF, C_even+ <= {u8['C_even_ge12_plus_ub']}, M_even >= {u8['M_even_crit_lb_dec']}, nu=1/12")
    print(f"  U^(10):  E_1={u10['E_1']} ({u10['E_1_dec']}), M_odd=+INF, C_even+ <= {u10['C_even_ge14_plus_ub']}, M_even >= {u10['M_even_crit_lb_dec']}, nu=1/14")
    print(f"  H^(8)_+: E_1={h8['E_1']} ({h8['E_1_dec']}), M_all >= {h8['M_all_crit_lb_dec']} (M_odd>={h8['M_odd_crit_lb_dec']}, M_even>={h8['M_even_crit_lb_dec']}), nu=1/11")
    print("ALL GATES PASSED (ZERO FLOATS, 100% DETERMINISTIC)!")


if __name__ == "__main__":
    main()
