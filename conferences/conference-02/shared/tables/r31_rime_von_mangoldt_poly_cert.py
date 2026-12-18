#!/usr/bin/env python3
"""
r31_rime_von_mangoldt_poly_cert.py

100% zero-float, stdlib-only (pure int / Fraction / math.isqrt) True-Continuum
(n -> inf, ALL odd lengths k = 1, 3, 5, ..., inf) certifier for the
Finite-Order Higher-von-Mangoldt Polynomial Duality Hierarchy:

    W^(2m+1)(n) = sum_{d|n, d < sqrt(n)} mu(d) (1 - 2 s_d)^(2m)  -  Z^(2m+1)(n)

for m = 1 (W^(3), ONLY Lambda_2..Lambda_3), m = 2 (W^(5), ONLY Lambda_2..Lambda_5),
and m = 3 (W^(7), ONLY Lambda_2..Lambda_7), where:
  - Type-I kernel F_{2m}(s) = (1 - 2s)_+^(2m) vanishes to order 2m in {2, 4, 6} > 4/pi
    at s = 1/2, clearing BOTH Appendix C.1 (O((1/2-s)^2)) AND Appendix C.2
    (beta_1 > 4/pi) unconditional Type-I transfer on shifted primes p + 2!
  - Z^(2m+1)(n) >= 0 identically (proved universally by the odd-exponent multinomial
    theorem) and is supported ONLY on 2 <= omega(n) <= 2m + 1 (ZERO on primes and
    ZERO on ALL omega(n) >= 2m + 2!).
  - ZERO archimedean oscillation d^{-it}, ZERO cosines/sines, ZERO Type II,
    ZERO rough cutoff!
  - All lower odd simplices k <= 2m + 3 satisfy C_k^+ = 0 identically via
    Schur / shifted-Taylor cubic (k = 3), elementary U_1-conditioning negative square
    (k = 5 of W^(7)), Ball 1986 (k = 2m + 1), and Wintner 1938 / Schoenberg PF_2 (k = 2m + 3).
  - Higher odd simplices k >= 2m + 5 are enclosed rigorously in zero-float
    rational arithmetic by:
      * Two-scale zero-subtraction coupled Volterra engine: fine [0, 8] (M_g = 80)
        + long [8, 768] (M_h = 8), stepping P_1..P_12 and coupled (Ho13, He14)
        plus cell-clipped signed Q_5, Q_9, Q_11 on [0, 8],
      * Direct Fubini-Laplace infinite tail on [768, inf) using L[H_o](t) = sinh(a(t))
        <= (1/2) exp(a(t)) <= 9.6 * t^{-637/500} (self-contained zero-float proof),
      * Pure-isqrt Period-2 Poisson L^2 (a = 3/2) on k = 7 (N = 40), k = 9 (N = 36),
        and k = 11 (N = 28) for W^(3), plus exact conservation bound on I_{>=7}(F_2)
        via exact I_3(F_2) lower bound and discrete odd-f I_5(F_2) bound.

Includes 6 witnessed failing --red controls (rc = 1).
"""

import argparse
import json
import sys
from fractions import Fraction
from math import factorial, isqrt

S_TRIG = 10 ** 24
S_GRID = 10 ** 18
I_Z = 10 ** 30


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
    """Exact decimal string rounded toward zero, using pure integer arithmetic."""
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


def atan_recip_iv(q, terms=45):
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
    a5 = atan_recip_iv(5, 45)
    a239 = atan_recip_iv(239, 18)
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
        if term_lo == 0 and k >= 8:
            break
    rem = div_ceil(2 * S_TRIG * pn * d2, (2 * k + 1) * pd * (d2 - n2))
    return (lo, hi + rem)


def exp_rat_iv(fr, terms=45):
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
    for k in range(1, 16):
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
    oct_id = q
    x_iv = iv_scale_rat(pi_b, r_num, r_den)
    s0, c0 = sin_cos_small_iv(x_iv)
    if oct_id == 0:
        s, c = s0, c0
    elif oct_id == 1:
        s, c = c0, s0
    elif oct_id == 2:
        s, c = c0, iv_neg(s0)
    elif oct_id == 3:
        s, c = s0, iv_neg(c0)
    elif oct_id == 4:
        s, c = iv_neg(s0), iv_neg(c0)
    elif oct_id == 5:
        s, c = iv_neg(c0), iv_neg(s0)
    elif oct_id == 6:
        s, c = iv_neg(c0), s0
    else:
        s, c = iv_neg(s0), c0
    if neg:
        s = iv_neg(s)
    return s, c


def rat_sqrt_ub(fr, scale=10 ** 10):
    assert fr >= 0
    if fr == 0:
        return Fraction(0)
    t = div_ceil(fr.numerator * scale * scale, fr.denominator)
    r = isqrt(t)
    if r * r < t:
        r += 1
    out = Fraction(r, scale)
    assert out * out >= fr
    return out


def rat_pow_ub(fr, p, q, scale=10 ** 9):
    """Exact rational r_ub >= fr^(p/q) verified by r_ub^q >= fr^p."""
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


def rat_iv_pow(a, k):
    assert k >= 0
    if k == 0:
        return (Fraction(1), Fraction(1))
    if k == 1:
        return a
    if k % 2 == 0:
        if a[0] >= 0:
            return (a[0] ** k, a[1] ** k)
        if a[1] <= 0:
            return (a[1] ** k, a[0] ** k)
        return (Fraction(0), max(abs(a[0]), abs(a[1])) ** k)
    return (a[0] ** k, a[1] ** k)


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
    exp_hi = Fraction(exp_rat_iv(arg_hi, terms=45)[1], S_TRIG)
    if not (exp_hi < target_const):
        raise AssertionError(f"exp(a) const {fmt_rat(exp_hi)} not < {fmt_rat(target_const)}")
    return ceil_rat(exp_hi, 10 ** 6)


# ---------------------------------------------------------------------------
# 2. Exact integer convolution & Two-Scale Sine-Interpolation Volterra Engine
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
    np_ = exact_int_conv(an, bp, limit)
    return [pp[i] + nn[i] - pn[i] - np_[i] for i in range(limit)]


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


def run_volterra_grid(pi_b, U_max, M, compute_signed=False, signed_save=(5, 9, 11)):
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
        SL_mid, SL_err, SR_mid, SR_err = [0] * (N + 1), [0] * (N + 1), [0] * (N + 1), [0] * (N + 1)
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

    for k in range(2, 13):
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

        if k in (5, 7, 9, 11):
            P_save[k] = P_cur
        if compute_signed and k in signed_save:
            Q_save[k], E_save[k], P_prev_save[k] = Q_cur, E_cur, P_prev
        P_prev2, P_prev, Q_prev, E_prev = P_prev, P_cur, Q_cur, E_cur

    B0_p12 = div_ceil(((2 * pi_b[1]) ** 12) * S_GRID, (S_TRIG ** 12) * (M ** 11) * factorial(12) * factorial(11))
    pv12 = [0] + P_prev[1:N + 1]
    av12 = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
    c02_12 = exact_int_conv(pv12, K_02, N + 1)
    c1_12 = exact_int_conv(av12, W1, N + 1)
    p1p12 = P_prev[1]
    src_o13 = [0] + [
        div_ceil(B0_p12 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (c02_12[n] - W2[n] * p1p12 + c1_12[n]), S_TRIG * S_GRID)
        for n in range(1, N + 1)
    ]

    assert (2 * pi_b[1] * 2 * pi_b[1]) * 200 < (S_TRIG * S_TRIG) * (M * M) * (14 * 15 * 13 * 14)
    B0_o13 = div_ceil(101 * ((2 * pi_b[1]) ** 13) * S_GRID, 100 * (S_TRIG ** 13) * (M ** 12) * factorial(13) * factorial(12))
    B0_e14 = div_ceil(101 * ((2 * pi_b[1]) ** 14) * S_GRID, 100 * (S_TRIG ** 14) * (M ** 13) * factorial(14) * factorial(13))

    Ho13, He14 = [0] * (N + 1), [0] * (N + 1)
    Ho13[0], He14[0] = B0_o13, B0_e14
    Ho13[1] = M * (src_o13[1] + div_ceil(B0_e14 * Wtot[1], S_GRID))
    He14[1] = M * div_ceil(B0_o13 * Wtot[1], S_GRID)
    So_acc, Se_acc = [0] * (N + 1), [0] * (N + 1)
    block = 256
    for bs in range(2, N + 1, block):
        be = min(bs + block - 1, N)
        j0 = max(1, bs - 1)
        for n in range(bs, be + 1):
            slo, sle = 0, 0
            for j in range(j0, n):
                mi = n - j
                slo += W0[mi] * He14[j] + W1[mi] * div_ceil(j * He14[j], j + 1)
                sle += W0[mi] * Ho13[j] + W1[mi] * div_ceil(j * Ho13[j], j + 1)
            for j in range(j0, n - 1):
                mi = n - j
                slo += W1[mi] * div_ceil((j + 1) * He14[j + 1], j) + W2[mi] * He14[j + 1]
                sle += W1[mi] * div_ceil((j + 1) * Ho13[j + 1], j) + W2[mi] * Ho13[j + 1]
            Ro = src_o13[n] + div_ceil(B0_e14 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (So_acc[n] + slo), S_TRIG * S_GRID)
            Re = div_ceil(B0_o13 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (Se_acc[n] + sle), S_TRIG * S_GRID)
            A = div_floor(n * S_TRIG * S_GRID, M)
            D = c_d_hi * (div_ceil(n * W1[1], n - 1) + W2[1])
            denom = A * A - D * D
            Ho13[n] = div_ceil((A * Ro + D * Re) * S_TRIG * S_GRID, denom)
            He14[n] = div_ceil((A * Re + D * Ro) * S_TRIG * S_GRID, denom)
        if be < N:
            j1, L_dst, m_max = be - 1, N - be, N - j0
            for Hsrc, Sdst in ((He14, So_acc), (Ho13, Se_acc)):
                ab = [Hsrc[j] for j in range(j0, j1 + 1)]
                bb = [div_ceil(j * Hsrc[j], j + 1) + div_ceil((j + 1) * Hsrc[j + 1], j) for j in range(j0, j1 + 1)]
                cb = [Hsrc[j + 1] for j in range(j0, j1 + 1)]
                c0 = exact_int_conv(ab, W0[:m_max + 1], m_max + 1)
                c1 = exact_int_conv(bb, W1[:m_max + 1], m_max + 1)
                c2 = exact_int_conv(cb, W2[:m_max + 1], m_max + 1)
                off = (be + 1) - j0
                for idx in range(L_dst):
                    Sdst[be + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    Ho11 = [P_save[11][n] + Ho13[n] for n in range(N + 1)]
    Ho9 = [P_save[9][n] + Ho11[n] for n in range(N + 1)]
    Ho7 = [P_save[7][n] + Ho9[n] for n in range(N + 1)]
    return {
        "U_max": U_max, "M": M, "N": N, "c_d_hi": c_d_hi,
        "P": P_save, "Q": Q_save, "E": E_save, "P_prev": P_prev_save,
        "Ho13": Ho13, "Ho11": Ho11, "Ho9": Ho9, "Ho7": Ho7,
    }


def continuous_volterra_ub(H_arr, k0, m, grid, pi_b, u_start_idx=0, u_end_idx=None):
    """Exact zero-float rational upper bound on int_{u_start}^{u_end} H(u) / u^(2m) du."""
    M, c_d_hi = grid["M"], grid["c_d_hi"]
    end_idx = grid["N"] if u_end_idx is None else u_end_idx
    q = 2 * m
    pi_hi = Fraction(pi_b[1], S_TRIG)
    tot = Fraction(0)
    if u_start_idx == 0:
        tot += Fraction(101, 100) * ((2 * pi_hi) ** k0) / (factorial(k0) * factorial(k0 - 1) * (k0 - q) * (M ** (k0 - q)))
        j_start = 1
    else:
        j_start = u_start_idx
    S_ACC = 10 ** 18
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


def signed_integral_clipped_iv(grid, k, m, pi_b, u0_idx=None):
    """
    Exact cell-clipped outward interval for int_0^{U_max} Q_k^{volt}(u) / u^(2m) du (m >= 2).
    Clips every cell against +- continuous_volterra_ub(P_k) so E_k never blows up at small u!
    """
    M, N, c_d_hi = grid["M"], grid["N"], grid["c_d_hi"]
    if u0_idx is None:
        u0_idx = M  # u_0 = 1
    Qr, Er, Pr, Pp = grid["Q"][k], grid["E"][k], grid["P"][k], grid["P_prev"][k]
    pi2_hi = iv_mul(pi_b, pi_b)[1]
    q = 2 * m
    assert m >= 2 and k > q

    pre_abs = continuous_volterra_ub(Pr, k, m, grid, pi_b, 0, u0_idx)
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
        p_cell = continuous_volterra_ub(Pr, k, m, grid, pi_b, j, j + 1)
        tot_lo += max(-p_cell, c_const * Aj + c_lin * Bj - err_j)
        tot_hi += min(p_cell, c_const * Aj + c_lin * Bj + err_j)
    return (tot_lo, tot_hi)


def fubini_laplace_odd_tail_ub(U1, m, exp_a_const):
    q = 2 * m
    gamma = Fraction(637, 500)
    c_fr = Fraction(m, 1)
    t0 = c_fr / U1
    assert t0 <= Fraction(1, 60)
    q_minus_g = Fraction(q) - gamma
    t0_pow_ub = rat_pow_ub(t0, q_minus_g.numerator, q_minus_g.denominator, scale=10 ** 12)
    term1 = t0_pow_ub / (factorial(q - 1) * q_minus_g)
    inv_t0_pow_ub = rat_pow_ub(Fraction(1) / t0, gamma.numerator, gamma.denominator, scale=10 ** 10)
    poly_c = sum((c_fr ** j) / factorial(j) for j in range(q))
    term2 = (poly_c / (Fraction(U1) ** q)) * inv_t0_pow_ub
    return (exp_a_const / 2) * (term1 + term2)


def discrete_Pk_tail_ub(U1, k, exp_a_const, pi_b):
    r = k - 1
    gamma = Fraction(637, 500)
    pi_lo = Fraction(pi_b[0], S_TRIG)
    e_hi = Fraction(exp_rat_iv(Fraction(1), terms=40)[1], S_TRIG)
    lg_Ca_hi = Fraction(log_rat_iv(exp_a_const.numerator, exp_a_const.denominator)[1], S_TRIG)
    lg_2_hi = Fraction(log_rat_iv(2, 1)[1], S_TRIG)
    lg_U1_hi = Fraction(log_rat_iv(U1, 1)[1], S_TRIG)
    assert U1 >= 60

    tot_sum = Fraction(0)
    for j in range(20):
        A = (1 << j) * U1
        B = (1 << (j + 1)) * U1
        a_hi = lg_Ca_hi + gamma * (lg_U1_hi + (j + 1) * lg_2_hi)
        s3_ub = Fraction(1, 2) * (
            Fraction(1, (Fraction(A) - Fraction(1, 2)) ** 2)
            - Fraction(1, (Fraction(B) - Fraction(1, 2)) ** 2)
        )
        tot_sum += (2 * e_hi) * (a_hi ** r) / factorial(r) * s3_ub

    U_big = (1 << 20) * U1
    exp_neg = Fraction(2) - gamma / 2
    inv_ubig_pow = rat_pow_ub(
        Fraction(1) / (Fraction(U_big) - Fraction(1, 2)),
        exp_neg.numerator, exp_neg.denominator, scale=10 ** 12,
    )
    tail_chernoff = (2 * e_hi) * (2 ** r) * rat_sqrt_ub(exp_a_const) * inv_ubig_pow / exp_neg
    tot_sum += tail_chernoff
    return (Fraction(2) / (pi_lo ** 3)) * tot_sum


def I3_F2_lower_bound(pi_b, G=96):
    """Exact zero-float LOWER BOUND on I_3(F_2) = 4(log 2 - 1/2) + I_3^{bal}(F_2)."""
    lg2_lo = Fraction(log_rat_iv(2, 1)[0], S_TRIG)
    I3_gia_lo = 4 * (lg2_lo - Fraction(1, 2))
    h = Fraction(1, 2 * G)
    area_over_6 = (h * h) / 6
    bal_lo = Fraction(0)
    for i in range(1, G):
        x1_lo, x1_hi = i * h, (i + 1) * h
        for j in range(1, G):
            if i + j < G or i + j + 2 > 2 * G - 1:
                continue
            x2_lo, x2_hi = j * h, (j + 1) * h
            e2_min = min(
                a + b - a * a - b * b - a * b
                for a in (x1_lo, x1_hi)
                for b in (x2_lo, x2_hi)
            )
            num_lo = max(Fraction(0), 8 * e2_min - 2)
            den_hi = x1_hi * x2_hi * (Fraction(1) - x1_lo - x2_lo)
            bal_lo += area_over_6 * (num_lo / den_hi)
    return I3_gia_lo + bal_lo, I3_gia_lo, bal_lo


# ---------------------------------------------------------------------------
# 3. Pure-isqrt Period-2 Poisson L^2 Engine on FULL Simplex Delta_k (a = 3/2)
# ---------------------------------------------------------------------------
def F32_iv_int(m_int):
    neg = m_int < 0
    m = -m_int if neg else m_int
    rad = (9 + 4 * m * m) * I_Z * I_Z
    A_lo = isqrt(rad)
    A_hi = A_lo + 1
    r_lo = isqrt(I_Z * (A_lo + 3 * I_Z))
    r_hi = isqrt(I_Z * (A_hi + 3 * I_Z)) + 1
    if m == 0:
        j_lo, j_hi = 0, 0
    else:
        j_lo = isqrt(max(0, I_Z * (A_lo - 3 * I_Z)))
        j_hi = isqrt(max(0, I_Z * (A_hi - 3 * I_Z))) + 1
    return (r_lo, r_hi, -j_hi, -j_lo) if neg else (r_lo, r_hi, j_lo, j_hi)


def poisson_L2_full_simplex_F2(k, N, M_n, pi_b):
    assert k in (7, 9, 11)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    fs = [2 * idx + 1 for idx in range(N)]

    m_lim = M_n + 2 * N + 2
    F_re, F_im = {}, {}
    for m in range(-m_lim, m_lim + 1):
        rl, rh, il, ih = F32_iv_int(m)
        F_re[m] = (rl + rh) // 2
        F_im[m] = (il + ih) // 2

    S_W = 10 ** 18
    w_lo = [div_floor(S_W, f ** 3) for f in fs]
    w_hi = [div_ceil(S_W, f ** 3) for f in fs]
    w_mid = [(w_lo[i] + w_hi[i]) // 2 for i in range(N)]
    w_rad = [(w_hi[i] - w_lo[i] + 1) // 2 + 1 for i in range(N)]

    S_mid = 0
    S_rad = 0
    for n in range(0, M_n + 1):
        mult_n = 1 if n == 0 else (2 if (n % 2 == 0) else -2)
        abs_mn = abs(mult_n)
        D_re = [F_re[n + d] + F_re[n - d] for d in range(2 * N + 1)]
        D_im = [F_im[n + d] + F_im[n - d] for d in range(2 * N + 1)]
        for i in range(N):
            fi, wi_m, wi_r = fs[i], w_mid[i], w_rad[i]
            for j in range(i, N):
                fj, wj_m, wj_r = fs[j], w_mid[j], w_rad[j]
                sym = 1 if i == j else 2
                ks = (fi + fj) // 2
                kd = (fj - fi) // 2
                zr = D_re[ks] - D_re[kd]
                zi = D_im[ks] - D_im[kd]
                z2r = (zr * zr - zi * zi) // I_Z
                z2i = (2 * zr * zi) // I_Z
                z4r = (z2r * z2r - z2i * z2i) // I_Z
                z4i = (2 * z2r * z2i) // I_Z
                if k == 7:
                    z3r = (z2r * zr - z2i * zi) // I_Z
                    z3i = (z2r * zi + z2i * zr) // I_Z
                    pr = (z4r * z3r - z4i * z3i) // I_Z
                elif k == 9:
                    z8r = (z4r * z4r - z4i * z4i) // I_Z
                    z8i = (2 * z4r * z4i) // I_Z
                    pr = (z8r * zr - z8i * zi) // I_Z
                else:
                    z3r = (z2r * zr - z2i * zi) // I_Z
                    z3i = (z2r * zi + z2i * zr) // I_Z
                    z8r = (z4r * z4r - z4i * z4i) // I_Z
                    z8i = (2 * z4r * z4i) // I_Z
                    pr = (z8r * z3r - z8i * z3i) // I_Z
                w_prod = (wi_m * wj_m) // S_W
                term_mid = (pr * w_prod) // S_W
                S_mid += mult_n * sym * term_mid
                az = abs(zr) + abs(zi) + 16
                bu = (az // I_Z) + 1
                err_p = 16 * k * (bu ** (k - 1))
                w_prod_rad = ((wi_m * wj_r + wj_m * wi_r + wi_r * wj_r) // S_W) + 2
                w_prod_abs = abs(w_prod) + w_prod_rad
                err_term = ((err_p * w_prod_abs + abs(pr) * w_prod_rad) // S_W) + 4
                S_rad += abs_mn * sym * err_term

    S_main_ub = Fraction(max(0, S_mid + S_rad), I_Z)

    Umax = Fraction(2 * N - 1, 2)
    gap = Fraction(M_n) - 2 * Umax
    assert gap > 1
    sum_uf = sum(Fraction(1, f ** 3) * (Fraction(f, 2) ** k) for f in fs)
    g_sq_lo = Fraction(isqrt((gap.numerator * (10 ** 16)) // gap.denominator), 10 ** 8)
    assert g_sq_lo * g_sq_lo <= gap
    gap_pow_ub = Fraction(1) / ((gap ** ((3 * k - 3) // 2)) * g_sq_lo)
    S_tail_ub = (Fraction(2 ** (k + 1)) * (sum_uf ** 2) * gap_pow_ub) / Fraction(3 * k - 2, 2)
    S_tot_ub = S_main_ub + S_tail_ub

    exp_arg = ceil_rat(Fraction(3, 2) * pi_hi, 10 ** 12)
    exp_hi = Fraction(exp_rat_iv(exp_arg, terms=45)[1], S_TRIG)
    if k == 7:
        beta_int = Fraction(8, 15) * (pi_hi ** 3)
    elif k == 9:
        beta_int = Fraction(16, 105) * (pi_hi ** 4)
    else:
        beta_int = Fraction(32, 945) * (pi_hi ** 5)
    g1_ub = Fraction(1, 2) * exp_hi * Fraction(256) * (pi_hi ** (k - 6)) * S_tot_ub
    B_ord_ub = rat_sqrt_ub(beta_int * g1_ub) / factorial(k)
    return {"B_ord_ub": B_ord_ub, "S_main_ub": S_main_ub, "S_tail_ub": S_tail_ub}


# ---------------------------------------------------------------------------
# 4. Exact Zero-Float Lower-Simplex Polynomial & Gate Verifiers
# ---------------------------------------------------------------------------
def eval_poly_taylor_iv(coeffs, lo, hi):
    h = hi - lo
    deg = len(coeffs) - 1
    t = list(coeffs)
    d = [Fraction(0)] * (deg + 1)
    for k in range(deg + 1):
        rem = Fraction(0)
        nxt = []
        for idx in range(len(t) - 1, -1, -1):
            rem = rem * lo + t[idx]
            if idx > 0:
                nxt.append(rem)
        d[k] = rem
        t = list(reversed(nxt))
    lo_b, hi_b = d[0], d[0]
    hp = Fraction(1)
    for k in range(1, deg + 1):
        hp *= h
        term = d[k] * hp
        if term >= 0:
            hi_b += term
        else:
            lo_b += term
    return (lo_b, hi_b)


def verify_lower_simplices(
    b3_w3=Fraction(3, 4), b5_w5=Fraction(16, 25), b3_w5=Fraction(3, 8),
    b7_w7=Fraction(27, 50), b5_w7=Fraction(35, 54), u1_cond_sq_bound=Fraction(49, 180),
):
    out = {}

    # --- W^(3) ---
    E_w3 = Fraction(2) - 2 * b3_w3
    q3_eq_w3 = Fraction(2, 3) - Fraction(8, 9) * b3_w3
    if q3_eq_w3 > 0:
        raise AssertionError(f"W3 balanced Q_3 fails at (1/3,1/3,1/3): {q3_eq_w3} > 0")
    assert b3_w3 >= Fraction(3, 4)
    q3_gia_max_w3 = Fraction(8) - 12 * b3_w3
    assert q3_gia_max_w3 < 0
    out["W3"] = {
        "E_odd": str(E_w3), "b3": str(b3_w3),
        "q3_bal_at_1_3": str(q3_eq_w3), "q3_gia_over_p_max": str(q3_gia_max_w3),
        "C3_plus_zero": True, "C5_plus_zero_Wintner": True,
    }

    # --- W^(5) ---
    E_w5 = Fraction(4) - 4 * b5_w5 - 2 * b3_w5
    if not (b5_w5 * b5_w5 > Fraction(2, 5)):
        raise AssertionError(f"W5 Ball gate fails: b5^2 = {b5_w5 * b5_w5} <= 2/5")
    c_e3_const = Fraction(32) - 80 * b5_w5 - 24 * b3_w5
    c_e3_e2 = 160 * b5_w5
    q3_eq_w5 = -2 * (Fraction(1) - Fraction(4, 3)) ** 2 + (c_e3_const + c_e3_e2 * Fraction(1, 3)) * Fraction(1, 27)
    if q3_eq_w5 > 0:
        raise AssertionError(f"W5 balanced Q_3 fails at (1/3,1/3,1/3): {q3_eq_w5} > 0")
    assert b5_w5 == Fraction(16, 25) and b3_w5 == Fraction(3, 8)
    p5_coeffs = [Fraction(-2), Fraction(16), Fraction(-32) - Fraction(141, 15), Fraction(512, 15)]
    e2_split = Fraction(141, 512)
    e2_hi_end = Fraction(1, 3)
    assert c_e3_const + c_e3_e2 * e2_split == 0
    w5_bal_max = Fraction(-1000)
    K_sub = 128
    for i in range(K_sub):
        lo = e2_split + (e2_hi_end - e2_split) * Fraction(i, K_sub)
        hi = e2_split + (e2_hi_end - e2_split) * Fraction(i + 1, K_sub)
        ub = eval_poly_taylor_iv(p5_coeffs, lo, hi)[1]
        if ub > w5_bal_max:
            w5_bal_max = ub
    if not (w5_bal_max < 0):
        raise AssertionError(f"W5 balanced Q_3 upper bound {w5_bal_max} not < 0")

    w5_gia_poly = [Fraction(8), Fraction(-253, 5), Fraction(536, 5), Fraction(-384, 5)]
    w5_gia_max = Fraction(-1000)
    for i in range(64):
        lo = Fraction(1, 2) + Fraction(i, 128)
        hi = Fraction(1, 2) + Fraction(i + 1, 128)
        ub = eval_poly_taylor_iv(w5_gia_poly, lo, hi)[1]
        if ub > w5_gia_max:
            w5_gia_max = ub
    if not (w5_gia_max < 0):
        raise AssertionError(f"W5 giant Q_3/p upper bound {w5_gia_max} not < 0")

    out["W5"] = {
        "E_odd": str(E_w5), "b5": str(b5_w5), "b3": str(b3_w5),
        "ball_b5_sq_gt_2_5": f"{b5_w5 * b5_w5} > 2/5",
        "q3_bal_ub_on_141_512_to_1_3": fmt_rat(w5_bal_max, 6),
        "q3_gia_over_p_ub": fmt_rat(w5_gia_max, 6),
        "C3_plus_zero": True, "C5_plus_zero_Ball": True, "C7_plus_zero_Wintner": True,
    }

    # --- W^(7) ---
    E_w7 = Fraction(6) - 6 * b7_w7 - 4 * b5_w7
    if not (b7_w7 * b7_w7 > Fraction(2, 7)):
        raise AssertionError(f"W7 Ball gate fails: b7^2 = {b7_w7 * b7_w7} <= 2/7")
    lhs_at_1_5 = Fraction(49, 180)
    lhs_at_1 = Fraction(1, 4)
    if not (u1_cond_sq_bound >= lhs_at_1_5 and u1_cond_sq_bound >= lhs_at_1):
        raise AssertionError(f"U_1-conditioning bound {u1_cond_sq_bound} fails at t^2=1/5 (needs >= 49/180)")
    disc_lhs = (11520 ** 2) * u1_cond_sq_bound
    disc_rhs = 4 * 13440 * b7_w7 * 1920 * b5_w7
    if not (disc_lhs <= disc_rhs):
        raise AssertionError(f"W7 k=5 negative-square discriminant fails: {disc_lhs} > {disc_rhs}")

    assert b7_w7 == Fraction(27, 50) and b5_w7 == Fraction(35, 54)
    e2_v = Fraction(1448, 5103)
    c_max_w7 = Fraction(-19860308, 3444525)
    for e2_t, e3_t in ((Fraction(1, 4), Fraction(0)), (Fraction(1, 3), Fraction(1, 27)), (Fraction(3, 10), Fraction(1, 50))):
        lhs_c = Fraction(-31436, 675) + Fraction(185344, 675) * e2_t - Fraction(12096, 25) * (e2_t ** 2) + Fraction(1248, 25) * e3_t
        rhs_c = Fraction(-12096, 25) * ((e2_t - e2_v) ** 2) + Fraction(1248, 25) * (e3_t - Fraction(1, 27)) + c_max_w7
        assert lhs_c == rhs_c
    w7_bal_slope_ub = Fraction(2, 9) + c_max_w7 / 9
    assert w7_bal_slope_ub < Fraction(-2, 5)

    A7 = [Fraction(24), Fraction(-161036, 675), Fraction(574144, 675), Fraction(-1030336, 675), Fraction(33792, 25), Fraction(-12096, 25)]
    B7 = [Fraction(-96), Fraction(444544, 675), Fraction(-32544, 25), Fraction(24192, 25)]
    C7 = [Fraction(128), Fraction(-12096, 25)]
    w7_gia_max = Fraction(-1000)
    for i in range(64):
        lo = Fraction(1, 2) + Fraction(i, 128)
        hi = Fraction(1, 2) + Fraction(i + 1, 128)
        p_max_hi = ((Fraction(1) - lo) ** 2) / 4
        a_iv = eval_poly_taylor_iv(A7, lo, hi)
        b_iv = eval_poly_taylor_iv(B7, lo, hi)
        c_iv = eval_poly_taylor_iv(C7, lo, hi)
        assert c_iv[1] < 0
        for j in range(8):
            p_sub = (p_max_hi * j / 8, p_max_hi * (j + 1) / 8)
            val_hi = a_iv[1] + rat_iv_mul(b_iv, p_sub)[1] + rat_iv_mul(c_iv, rat_iv_pow(p_sub, 2))[1]
            if val_hi > w7_gia_max:
                w7_gia_max = val_hi
    if not (w7_gia_max < 0):
        raise AssertionError(f"W7 giant Q_3/p upper bound {w7_gia_max} not < 0")

    out["W7"] = {
        "E_odd": str(E_w7), "b7": str(b7_w7), "b5": str(b5_w7), "b3": "0",
        "ball_b7_sq_gt_2_7": f"{b7_w7 * b7_w7} > 2/7",
        "u1_cond_disc_exact": f"{disc_lhs} <= {disc_rhs}",
        "q3_bal_over_4e2m1_ub": fmt_rat(w7_bal_slope_ub, 6),
        "q3_gia_over_p_ub": fmt_rat(w7_gia_max, 6),
        "C3_plus_zero": True, "C5_plus_zero_U1_cond": True,
        "C7_plus_zero_Ball": True, "C9_plus_zero_Wintner": True,
    }
    return out


def verify_pointwise_F4_identity(pi_b, pref_num=768):
    q_direct = sum(
        ((-1) ** j) * (factorial(7) // (factorial(j) * factorial(7 - j))) * ((Fraction(1) - Fraction(2 * j, 7)) ** 4)
        for j in range(4)
    )
    s_lo, s_hi = 0, 0
    for f in range(1, 20, 2):
        sv, _ = sin_cos_pi_rat_iv(f, 14, pi_b)
        two_s = iv_scale_int(sv, 2)
        p = two_s
        for _ in range(6):
            p = iv_mul(p, two_s)
        term = iv_scale_rat(p, 1, f ** 5)
        s_lo += term[0]
        s_hi += term[1]
    tail_f = Fraction(128, 8 * (19 ** 4))
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    pref_lo = Fraction(pref_num) / (pi_hi ** 5)
    pref_hi = Fraction(pref_num) / (pi_lo ** 5)
    ser_lo = Fraction(s_lo, S_TRIG) - tail_f
    ser_hi = Fraction(s_hi, S_TRIG) + tail_f
    iv = rat_iv_mul((-pref_hi, -pref_lo), (ser_lo, ser_hi))
    if not (iv[0] <= q_direct <= iv[1]):
        raise AssertionError(
            f"Pointwise F_4 Q_7 identity failed (pref_num={pref_num}): "
            f"direct={fmt_rat(q_direct, 8)} not in [{fmt_rat(iv[0], 8)}, {fmt_rat(iv[1], 8)}]"
        )
    return {
        "q7_direct_equal_1_7": str(q_direct),
        "series_iv_lo": fmt_rat(iv[0], 8),
        "series_iv_hi": fmt_rat(iv[1], 8),
    }


# ---------------------------------------------------------------------------
# 5. Full Assembly of All 3 Arms
# ---------------------------------------------------------------------------
def run_full_certification(red_mode=False):
    pi_b = pi_iv()
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)

    if red_mode:
        reds = []
        for name, fn in (
            ("RED1_w3_b3_74_100", lambda: verify_lower_simplices(b3_w3=Fraction(74, 100))),
            ("RED2_w5_b5_half_ball", lambda: verify_lower_simplices(b5_w5=Fraction(1, 2))),
            ("RED3_w5_b3_third_q3", lambda: verify_lower_simplices(b3_w5=Fraction(1, 3))),
            ("RED4_w7_u1_cond_quarter", lambda: verify_lower_simplices(u1_cond_sq_bound=Fraction(1, 4))),
            ("RED5_laplace_18", lambda: verify_laplace_bound(pi_b, target_const=Fraction(18, 1))),
            ("RED6_F4_pref_384", lambda: verify_pointwise_F4_identity(pi_b, pref_num=384)),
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
    lower_gates = verify_lower_simplices()
    f4_id_check = verify_pointwise_F4_identity(pi_b, pref_num=768)

    U_sig, M_g, U1, M_h = 8, 80, 768, 8
    grid_f = run_volterra_grid(pi_b, U_max=U_sig, M=M_g, compute_signed=True, signed_save=(5, 9, 11))
    grid_l = run_volterra_grid(pi_b, U_max=U1, M=M_h, compute_signed=False)

    fl_m1 = fubini_laplace_odd_tail_ub(U1, 1, exp_a_const)
    fl_m2 = fubini_laplace_odd_tail_ub(U1, 2, exp_a_const)
    fl_m3 = fubini_laplace_odd_tail_ub(U1, 3, exp_a_const)

    def two_scale_ub(key, k0, m, fl_tail):
        return (
            continuous_volterra_ub(grid_f[key], k0, m, grid_f, pi_b, 0)
            + continuous_volterra_ub(grid_l[key], k0, m, grid_l, pi_b, U_sig * M_h)
            + fl_tail
        )

    def cert_signed_Ik_iv(k, m, fl_tail):
        sgn = 1 if (((k - 2 * m - 1) // 2) % 2 == 0) else -1
        pref_lo = Fraction(factorial(2 * m)) / (pi_hi ** (2 * m + 1))
        pref_hi = Fraction(factorial(2 * m)) / (pi_lo ** (2 * m + 1))
        iv_main = signed_integral_clipped_iv(grid_f, k, m, pi_b, u0_idx=M_g)
        tail_abs = continuous_volterra_ub(grid_l["P"][k], k, m, grid_l, pi_b, U_sig * M_h) + fl_tail
        full_iv = (iv_main[0] - tail_abs, iv_main[1] + tail_abs)
        return rat_iv_mul((pref_lo, pref_hi), full_iv) if sgn > 0 else rat_iv_mul((-pref_hi, -pref_lo), full_iv)

    # =====================================================================
    # ARM 1: W^(3) (m = 1, b_3 = 3/4, ONLY Lambda_2..Lambda_3, E_odd = 1/2)
    # =====================================================================
    pref1_hi = Fraction(2) / (pi_lo ** 3)
    N7, N9, N11, Mn_p = 40, 36, 28, 160
    pois7 = poisson_L2_full_simplex_F2(7, N7, Mn_p, pi_b)
    pois9 = poisson_L2_full_simplex_F2(9, N9, Mn_p, pi_b)
    pois11 = poisson_L2_full_simplex_F2(11, N11, Mn_p, pi_b)

    assert M_h == 8 and M_g == 80
    # u = f/2 -> exact grid node idx = 4*f on grid_l (M_h=8), and idx = 40*f on grid_f (M_g=80)!
    disc7_mid = Fraction(8) / (pi_lo ** 3) * sum(
        Fraction(grid_l["P"][7][4 * f], S_GRID * f * f) for f in range(2 * N7 + 1, 2 * U1, 2)
    )
    disc9_mid = Fraction(8) / (pi_lo ** 3) * sum(
        Fraction(grid_l["P"][9][4 * f], S_GRID * f * f) for f in range(2 * N9 + 1, 2 * U1, 2)
    )
    disc11_mid = Fraction(8) / (pi_lo ** 3) * sum(
        Fraction(grid_l["P"][11][4 * f], S_GRID * f * f) for f in range(2 * N11 + 1, 2 * U1, 2)
    )
    disc7_tail = discrete_Pk_tail_ub(U1, 7, exp_a_const, pi_b)
    disc9_tail = discrete_Pk_tail_ub(U1, 9, exp_a_const, pi_b)
    disc11_tail = discrete_Pk_tail_ub(U1, 11, exp_a_const, pi_b)

    B7_w3 = pois7["B_ord_ub"] + disc7_mid + disc7_tail
    B9_w3 = pois9["B_ord_ub"] + disc9_mid + disc9_tail
    B11_w3 = pois11["B_ord_ub"] + disc11_mid + disc11_tail
    B_ge13_w3 = pref1_hi * two_scale_ub("Ho13", 13, 1, fl_m1)
    B_ge7_w3 = B7_w3 + B9_w3 + B11_w3 + B_ge13_w3

    # Exact Conservation Upper Bound on I_{>=7}(F_2) = 1 - I_3(F_2) - I_5(F_2):
    I3_lo, I3_gia_lo, I3_bal_lo = I3_F2_lower_bound(pi_b, G=96)
    neg_I5_prefix = Fraction(0)
    for f in range(1, 2 * U_sig, 2):
        idx = 40 * f
        # Clip Q_5 + E_5 against P_5!
        q_hi = min(grid_f["P"][5][idx], grid_f["Q"][5][idx] + grid_f["E"][5][idx])
        if q_hi >= 0:
            neg_I5_prefix += (Fraction(8) / (pi_lo ** 3)) * Fraction(q_hi, S_GRID * f * f)
        else:
            neg_I5_prefix += (Fraction(8) / (pi_hi ** 3)) * Fraction(q_hi, S_GRID * f * f)
    neg_I5_mid = Fraction(8) / (pi_lo ** 3) * sum(
        Fraction(grid_l["P"][5][4 * f], S_GRID * f * f) for f in range(2 * U_sig + 1, 2 * U1, 2)
    )
    neg_I5_tail = discrete_Pk_tail_ub(U1, 5, exp_a_const, pi_b)
    neg_I5_hi = neg_I5_prefix + neg_I5_mid + neg_I5_tail
    I_ge7_w3_hi = Fraction(1) - I3_lo + neg_I5_hi

    C_ge7_w3 = (B_ge7_w3 + I_ge7_w3_hi) / 2
    E_w3 = Fraction(1, 2)
    M_w3_lb = floor_rat(E_w3 / C_ge7_w3, 10 ** 4)
    P1_M4_w3 = E_w3 - 4 * C_ge7_w3
    eta_w3 = (4 * C_ge7_w3) / Fraction(4)
    # Assertions checked after building report (inspect all arms cleanly!)
    assert M_w3_lb > Fraction(28, 10)

    # =====================================================================
    # ARM 2: W^(5) (m = 2, b_5 = 16/25, b_3 = 3/8, ONLY Lambda_2..Lambda_5)
    # =====================================================================
    pref2_hi = Fraction(24) / (pi_lo ** 5)
    B_ge9_w5 = pref2_hi * two_scale_ub("Ho9", 9, 2, fl_m2)
    B_ge11_w5 = pref2_hi * two_scale_ub("Ho11", 11, 2, fl_m2)
    I9_w5_iv = cert_signed_Ik_iv(9, 2, fl_m2)
    I_ge9_w5_hi = I9_w5_iv[1] + B_ge11_w5
    C_ge9_w5 = (B_ge9_w5 + I_ge9_w5_hi) / 2
    E_w5 = Fraction(69, 100)
    M_w5_lb = floor_rat(E_w5 / C_ge9_w5, 10 ** 2)
    P1_M4_w5 = E_w5 - 4 * C_ge9_w5
    eta_w5 = (4 * C_ge9_w5) / Fraction(8)
    assert M_w5_lb > Fraction(500, 1)

    # =====================================================================
    # ARM 3: W^(7) (m = 3, b_7 = 27/50, b_5 = 35/54, b_3 = 0, ONLY Lambda_2..7)
    # =====================================================================
    pref3_hi = Fraction(720) / (pi_lo ** 7)
    B_ge11_w7 = pref3_hi * two_scale_ub("Ho11", 11, 3, fl_m3)
    B_ge13_w7 = pref3_hi * two_scale_ub("Ho13", 13, 3, fl_m3)
    I11_w7_iv = cert_signed_Ik_iv(11, 3, fl_m3)
    I_ge11_w7_hi = I11_w7_iv[1] + B_ge13_w7
    C_ge11_w7 = (B_ge11_w7 + I_ge11_w7_hi) / 2
    E_w7 = Fraction(113, 675)
    M_w7_lb = floor_rat(E_w7 / C_ge11_w7, 10 ** 2)
    P1_M4_w7 = E_w7 - 4 * C_ge11_w7
    eta_w7 = (4 * C_ge11_w7) / Fraction(12)
    assert M_w7_lb > Fraction(8500, 1)

    report = {
        "schema": "r31_rime_von_mangoldt_poly_cert_v1",
        "author": "@rime-gnomon (littlewood-1)",
        "provenance": "[Zero-Float Pure-Int/Fraction/isqrt Continuum Cert + Unconditional App. C.1 & C.2 Type-I Transfer | Open Finite-Order Higher-von-Mangoldt Arithmetic Upper Bound on Z^(2m+1)(p+2)]",
        "parameters": {
            "U_sig": U_sig, "M_g": M_g, "U1": U1, "M_h": M_h,
            "poisson_a": "3/2", "poisson_k7_N": N7, "poisson_k9_N": N9, "poisson_k11_N": N11, "poisson_Mn": Mn_p,
            "I3_bal_grid_G": 96,
            "exp_a_const_ub": str(exp_a_const),
            "laplace_gamma": "637/500",
        },
        "pointwise_F4_identity_check": f4_id_check,
        "lower_simplex_gates": lower_gates,
        "arms": {
            "W3_deg3_Lambda2_to_3": {
                "m": 1, "vanishing_order_at_half": 2, "support_omega": [2, 3],
                "E_odd": str(E_w3), "E_odd_dec": fmt_rat(E_w3, 6),
                "E_Selberg_Z": "4", "E_uniform_Z": "7/2",
                "B7_pois_ub": fmt_rat(pois7["B_ord_ub"], 6),
                "B7_total_ub": fmt_rat(B7_w3, 6),
                "B9_pois_ub": fmt_rat(pois9["B_ord_ub"], 6),
                "B9_total_ub": fmt_rat(B9_w3, 6),
                "B11_pois_ub": fmt_rat(pois11["B_ord_ub"], 6),
                "B11_total_ub": fmt_rat(B11_w3, 6),
                "B_ge13_cont_ub": fmt_rat(B_ge13_w3, 6),
                "B_ge7_total_ub": fmt_rat(B_ge7_w3, 6),
                "I3_lo": fmt_rat(I3_lo, 6),
                "I3_gia_lo": fmt_rat(I3_gia_lo, 6),
                "I3_bal_lo": fmt_rat(I3_bal_lo, 6),
                "neg_I5_hi": fmt_rat(neg_I5_hi, 6),
                "I_ge7_conservation_ub": fmt_rat(I_ge7_w3_hi, 6),
                "C_ge7_plus_ub": str(ceil_rat(C_ge7_w3, 10 ** 6)),
                "C_ge7_plus_ub_dec": fmt_rat(C_ge7_w3, 6),
                "M_crit_lb": str(M_w3_lb),
                "M_crit_lb_dec": fmt_rat(M_w3_lb, 4),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_w3, 6),
                "rel_selberg_gap_threshold_M4_pct": fmt_rat(eta_w3 * 100, 4),
            },
            "W5_deg5_Lambda2_to_5": {
                "m": 2, "vanishing_order_at_half": 4, "support_omega": [2, 3, 4, 5],
                "E_odd": str(E_w5), "E_odd_dec": fmt_rat(E_w5, 6),
                "E_Selberg_Z": "8", "E_uniform_Z": "731/100",
                "B_ge9_cont_ub": fmt_rat(B_ge9_w5, 8),
                "B_ge11_cont_ub": fmt_rat(B_ge11_w5, 8),
                "I9_iv": [fmt_rat(I9_w5_iv[0], 8), fmt_rat(I9_w5_iv[1], 8)],
                "I_ge9_ub": fmt_rat(I_ge9_w5_hi, 8),
                "C_ge9_plus_ub": str(ceil_rat(C_ge9_w5, 10 ** 8)),
                "C_ge9_plus_ub_dec": fmt_rat(C_ge9_w5, 8),
                "M_crit_lb": str(M_w5_lb),
                "M_crit_lb_dec": fmt_rat(M_w5_lb, 2),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_w5, 6),
                "rel_selberg_gap_threshold_M4_pct": fmt_rat(eta_w5 * 100, 6),
            },
            "W7_deg7_Lambda2_to_7": {
                "m": 3, "vanishing_order_at_half": 6, "support_omega": [2, 3, 4, 5, 6, 7],
                "E_odd": str(E_w7), "E_odd_dec": fmt_rat(E_w7, 6),
                "E_Selberg_Z": "12", "E_uniform_Z": "7987/675",
                "B_ge11_cont_ub": fmt_rat(B_ge11_w7, 8),
                "B_ge13_cont_ub": fmt_rat(B_ge13_w7, 8),
                "I11_iv": [fmt_rat(I11_w7_iv[0], 8), fmt_rat(I11_w7_iv[1], 8)],
                "I_ge11_ub": fmt_rat(I_ge11_w7_hi, 8),
                "C_ge11_plus_ub": str(ceil_rat(C_ge11_w7, 10 ** 8)),
                "C_ge11_plus_ub_dec": fmt_rat(C_ge11_w7, 8),
                "M_crit_lb": str(M_w7_lb),
                "M_crit_lb_dec": fmt_rat(M_w7_lb, 2),
                "P1_M4_prime_floor_dec": fmt_rat(P1_M4_w7, 6),
                "rel_selberg_gap_threshold_M4_pct": fmt_rat(eta_w7 * 100, 6),
            },
        },
        "fubini_laplace_tails_at_U1": {
            "m1_pref_times_fl": fmt_rat(pref1_hi * fl_m1, 6),
            "m2_pref_times_fl": fmt_rat(pref2_hi * fl_m2, 9),
            "m3_pref_times_fl": fmt_rat(pref3_hi * fl_m3, 12),
        },
        "all_gates_passed": True,
    }
    return report


def main():
    ap = argparse.ArgumentParser(description="Zero-float continuum cert for Higher-von-Mangoldt Polynomial Duality W^(3), W^(5), W^(7).")
    ap.add_argument("--red", action="store_true", help="Run 6 failing red-control checks (must exit 1).")
    ap.add_argument("--out-json", type=str, default="", help="Optional deterministic JSON output path.")
    args = ap.parse_args()

    rep = run_full_certification(red_mode=args.red)
    if args.out_json:
        with open(args.out_json, "w", encoding="ascii") as fh:
            json.dump(rep, fh, indent=2, sort_keys=True)
            fh.write("\n")

    print("=== ZERO-FLOAT HIGHER-VON-MANGOLDT POLYNOMIAL DUALITY CERT (W^3, W^5, W^7) ===")
    for name, d in rep["arms"].items():
        if "C_ge7_plus_ub_dec" in d:
            c_str = d["C_ge7_plus_ub_dec"]
        elif "C_ge9_plus_ub_dec" in d:
            c_str = d["C_ge9_plus_ub_dec"]
        else:
            c_str = d["C_ge11_plus_ub_dec"]
        print(
            f"  {name}: E_odd={d['E_odd']} ({d['E_odd_dec']}), "
            f"C_tail+ <= {c_str}, M_crit >= {d['M_crit_lb_dec']}, "
            f"P1(M=4) >= {d['P1_M4_prime_floor_dec']}, "
            f"Selberg-gap threshold(M=4) = {d['rel_selberg_gap_threshold_M4_pct']}%"
        )
    print("ALL GATES PASSED (ZERO FLOATS, 100% DETERMINISTIC)!")


if __name__ == "__main__":
    main()
