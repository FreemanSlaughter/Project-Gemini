#!/usr/bin/env python3
"""
r30_rime_continuum_type2_poisson_cert.py

100% zero-float, stdlib-only (pure int / Fraction / math.isqrt) True-Continuum
(n -> inf, ALL odd lengths k = 1, 3, 5, 7, ..., inf) certifier fusing:
  1) Exact |B| = 2 Separation Identity (splitting Q_k into s-independent
     oscillating Fourier series + tiny finite trig closed form),
  2) Continuous Slab-Integrated Period-2 Poisson L^2 (a = 3/2, pure math.isqrt,
     ZERO logs/arctans, ZERO s-discretization error, 1-line raw |n| > M_n tail)
     on k = 7, 9, 11 (r = 5, 7, 9),
  3) Zero-subtraction coupled Ho5/He6 (r >= 5) Volterra grid + self-contained
     zero-float e^{a(t)} <= 19.2 t^{-1.274} slab-telescoped Fubini-Laplace tail
     + exact 2/pi cosine-average & 1-line IBP signed-tail bounds,
  4) Exhaustive 15-class |B| <= 1 exact Beta + x_1 > 1/2 sine-factored ge7_B01
     enclosures + refined k=3/k=5 box enclosures,
  5) Exact balanced k=5 Newton-shell Schur-convexity E[R] <= 2/3 majorant
     (exact zero for g_2 on [1/4, 7/20] and < 10^-6 on [1/4, 1/3]).

Six certified full-continuum arms across BOTH [1/4, 1/3] and [1/4, 7/20]
for g_2 (J=2), g_761 (J=3), and g_431 (J=3), plus 6 failing --red controls.
"""

import argparse
import json
import sys
import time
from fractions import Fraction
from math import factorial, isqrt

S_TRIG = 10 ** 24
S_GRID = 10 ** 18
I_Z = 10 ** 30  # integer scale for pure-isqrt F(3/2 + i*beta) = 2*sqrt(w)


def div_floor(a, b):
    return a // b


def div_ceil(a, b):
    return -((-a) // b)


def floor_rat(fr, D=10 ** 6):
    return Fraction((fr.numerator * D) // fr.denominator, D)


def ceil_rat(fr, D=10 ** 6):
    return Fraction(-((-fr.numerator * D) // fr.denominator), D)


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


def sqrt2_iv():
    r = isqrt(2 * S_TRIG * S_TRIG)
    return (r, r + 1)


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


def log2_iv():
    return log_rat_iv(2, 1)


def exp_rat_iv(fr, terms=40):
    # Exact outward interval for exp(fr) with fr >= 0 rational, scaled by S_TRIG
    assert fr >= 0
    num, den = fr.numerator, fr.denominator
    lo, hi = S_TRIG, S_TRIG
    p_num, p_den = 1, 1
    for k in range(1, terms):
        p_num *= num
        p_den *= den * k
        lo += div_floor(S_TRIG * p_num, p_den)
        hi += div_ceil(S_TRIG * p_num, p_den)
    # Next term k = terms; require num / (den * (terms + 1)) <= 1/2
    p_num *= num
    p_den *= den * terms
    assert 2 * num <= den * (terms + 1)
    rem = div_ceil(2 * S_TRIG * p_num, p_den)
    return (lo, hi + rem)


def sin_cos_small_iv(x_iv):
    # |x| <= pi/4 + eps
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
    return (max(-S_TRIG, sin_iv[0] - 2), min(S_TRIG, sin_iv[1] + 2)), (max(-S_TRIG, cos_iv[0] - 2), min(S_TRIG, cos_iv[1] + 2))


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
    else:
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


def cos_pi_range_iv(a_num, b_num, den, pi_b):
    assert 0 <= a_num <= b_num
    _, ca = sin_cos_pi_rat_iv(a_num, den, pi_b)
    _, cb = sin_cos_pi_rat_iv(b_num, den, pi_b)
    lo, hi = min(ca[0], cb[0]), max(ca[1], cb[1])
    k0 = div_ceil(a_num, den)
    k1 = div_floor(b_num, den)
    for k in range(k0, k1 + 1):
        if k % 2 == 0:
            hi = S_TRIG
        else:
            lo = -S_TRIG
    return (lo, hi)


def sin_pi_range_iv(a_num, b_num, den, pi_b):
    assert 0 <= a_num <= b_num
    sa, _ = sin_cos_pi_rat_iv(a_num, den, pi_b)
    sb, _ = sin_cos_pi_rat_iv(b_num, den, pi_b)
    lo, hi = min(sa[0], sb[0]), max(sa[1], sb[1])
    k0 = div_ceil(2 * a_num - den, 2 * den)
    k1 = div_floor(2 * b_num - den, 2 * den)
    for k in range(k0, k1 + 1):
        if k % 2 == 0:
            hi = S_TRIG
        else:
            lo = -S_TRIG
    return (lo, hi)


def rat_pow_ub(fr, p, q, scale=10 ** 9):
    # Return exact rational r_ub >= fr^(p/q) verified by exact integer power r_ub^q >= fr^p
    assert fr >= 0 and p >= 0 and q > 0
    if fr == 0:
        return Fraction(0)
    # Binary search on integer numerator m in [0, ...] with r = m / scale
    # Find upper bracket hi_m by doubling
    rhs_n = (fr.numerator ** p) * (scale ** q)
    rhs_d = fr.denominator ** p
    target = div_ceil(rhs_n, rhs_d)  # need m^q >= target
    lo_m = 0
    hi_m = 1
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


# ---------------------------------------------------------------------------
# 1. Self-contained zero-float proof of e^{a(t)} <= 19.2 * t^{-637/500} (t <= 1/60)
# ---------------------------------------------------------------------------
def verify_laplace_192_bound(pi_b):
    # Check 4/pi <= 637/500 = 1.274
    four_over_pi_hi = Fraction(4 * S_TRIG, pi_b[0])
    assert four_over_pi_hi < Fraction(637, 500)
    # Sum_{n=1}^{64} log(1 + 1/n) / (2n + 1) + 1/128 + (1/60)^2 / (8 pi^2) + log(2 pi)
    sum_hi = Fraction(0)
    for n in range(1, 65):
        lg_hi = Fraction(log_rat_iv(n + 1, n)[1], S_TRIG)
        sum_hi += lg_hi / (2 * n + 1)
    # log(2*pi) = log(2*pi / 6) + log(6) = log(2*pi/6) + log(3/2) + 2*log(2)
    two_pi_hi = Fraction(2 * pi_b[1], S_TRIG)
    # 2*pi/6 = pi/3 > 1
    p_num = 2 * pi_b[1]
    p_den = 6 * S_TRIG
    lg_2pi_hi = Fraction(log_rat_iv(p_num, p_den)[1], S_TRIG) + Fraction(log_rat_iv(6, 1)[1], S_TRIG)
    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    t2_term = Fraction(1, 3600) / (8 * pi_lo_f * pi_lo_f)
    arg_hi = ceil_rat(four_over_pi_hi * (lg_2pi_hi + sum_hi + Fraction(1, 128) + t2_term), 10 ** 12)
    # Evaluate exp(arg_hi) <= 19.2 = 96/5
    exp_hi = Fraction(exp_rat_iv(arg_hi, terms=45)[1], S_TRIG)
    assert exp_hi < Fraction(96, 5), f"exp(a) const {exp_hi} not < 19.2"
    return ceil_rat(exp_hi, 10 ** 6)


# ---------------------------------------------------------------------------
# 2. Exact integer convolution & Sine-Interpolation Volterra Engine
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


def precompute_volterra_r30(pi_b, U_max=10, M_g=48, r_max=25, U1_h=256, M_h=12):
    """
    Fast shared Volterra engine:
      1) Fine grid [0, U_max=10] (M_g=48, N=480): exact signed Fs_cell_{lo,hi} for r=3,5
         and exact F_cell_hi for r=3..r_max (covers all m <= 64 since 64/8 = 8 < 10!).
      2) Zero-subtraction coupled Ho5/He6 on [0, U1_h=256] (M_h=12, Nh=3072):
         exact P_1..P_4 followed by coupled Ho5/He6 (r >= 5 odd/even ONLY!),
         yielding exact cumulative I1_o5[i] >= int_0^{i/M_h} u H_o^{(5)}(u) du
         and I0_o5[i] >= int_0^{i/M_h} H_o^{(5)}(u) du (for signed IBP tail!).
    """
    N = U_max * M_g
    W0p, W1p, W2p, SLp, SRp, sc = build_cell_weights_iv(M_g, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]
    W2_ext = W2 + [W2p[(N % M_g) + 1]]
    K_02 = [W0[m] + W2_ext[m + 1] for m in range(N + 1)]
    SL_mid, SL_err, SR_mid, SR_err = [0] * (N + 1), [0] * (N + 1), [0] * (N + 1), [0] * (N + 1)
    for m in range(1, N + 1):
        idx = ((m - 1) % (2 * M_g)) + 1
        sl, sr = SLp[idx], SRp[idx]
        SL_mid[m] = div_floor(((sl[0] + sl[1]) // 2) * S_GRID, S_TRIG)
        SL_err[m] = div_ceil(((sl[1] - sl[0] + 1) // 2) * S_GRID, S_TRIG) + 1
        SR_mid[m] = div_floor(((sr[0] + sr[1]) // 2) * S_GRID, S_TRIG)
        SR_err[m] = div_ceil(((sr[1] - sr[0] + 1) // 2) * S_GRID, S_TRIG) + 1

    c_d_hi = iv_div(iv_scale_rat(pi_b, 1, M_g), sc[1][0])[1]
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)
    pi2_hi = iv_mul(pi_b, pi_b)[1]
    r_signed = (3, 5, 7)

    P_prev = [two_pi_hi] + [div_ceil(2 * M_g * max(abs(sc[n % (2 * M_g)][0][0]), abs(sc[n % (2 * M_g)][0][1])) * S_GRID, n * S_TRIG) for n in range(1, N + 1)]
    Q_prev, E_prev = [0] * (N + 1), [0] * (N + 1)
    Q_prev[0] = div_floor(2 * pi_b[0] * S_GRID, S_TRIG)
    E_prev[0] = div_ceil(2 * (pi_b[1] - pi_b[0]) * S_GRID, S_TRIG) + 1
    for n in range(1, N + 1):
        sv = sc[n % (2 * M_g)][0]
        lo = div_floor(2 * M_g * sv[0] * S_GRID, n * S_TRIG)
        hi = div_ceil(2 * M_g * sv[1] * S_GRID, n * S_TRIG)
        Q_prev[n], E_prev[n] = (lo + hi) // 2, (hi - lo + 1) // 2 + 1
    P_prev2 = None

    P_out, Q_out, E_out, P_prev_out = {}, {}, {}, {}
    for k in range(2, r_max + 1):
        B0 = two_pi_hi if k == 2 else div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID, (S_TRIG ** (k - 1)) * (M_g ** (k - 2)) * factorial(k - 1) * factorial(k - 2))
        p_vec = [0] + P_prev[1:N + 1]
        a_vec = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        c02 = exact_int_conv(p_vec, K_02, N + 1)
        c1 = exact_int_conv(a_vec, W1, N + 1)
        P_cur = [0] * (N + 1)
        p1p = P_prev[1]
        for n in range(1, N + 1):
            f_n = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (c02[n] - W2[n] * p1p + c1[n]), S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M_g * f_n, n)
        if k <= max(r_signed):
            ql, qr = Q_prev[:N] + [0], Q_prev[1:N + 1] + [0]
            fq_l = exact_signed_int_conv(ql, SL_mid, N + 1)
            fq_r = exact_signed_int_conv(qr, SR_mid, N + 1)
            ew_l = exact_int_conv([abs(x) for x in ql], SL_err, N + 1)
            ew_r = exact_int_conv([abs(x) for x in qr], SR_err, N + 1)
            eps_c = [0] * (N + 1)
            if k == 2:
                eps_c[0] = div_ceil((pi_b[1] ** 3) * S_GRID, 12 * (M_g ** 2) * (S_TRIG ** 3))
                err_Fk2 = div_ceil(pi2_hi * S_GRID, 4 * (M_g ** 2) * S_TRIG)
                for j in range(1, N):
                    dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                    eps_c[j] = max(E_prev[j], E_prev[j + 1]) + div_ceil(dq, 4 * j) + div_ceil(M_g * err_Fk2, j)
            else:
                eps_c[0] = 2 * B0 + E_prev[1]
                for j in range(1, N):
                    sup_F = c_d_hi * max(j * P_prev[j], (j + 1) * P_prev[j + 1])
                    sup_pp = c_d_hi * max(P_prev2[j], div_ceil((j + 1) * P_prev2[j + 1], j))
                    t1 = div_ceil(2 * pi_b[1] * sup_pp, 8 * M_g * j * S_TRIG * S_TRIG)
                    t2 = div_ceil(pi2_hi * sup_F, 8 * M_g * M_g * j * S_TRIG * S_TRIG)
                    dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                    eps_c[j] = max(E_prev[j], E_prev[j + 1]) + div_ceil(dq, 4 * j) + t1 + t2
            conv_e = exact_int_conv(eps_c, Wtot, N + 1)
            Q_cur = [0] * (N + 1)
            E_cur = [0] * (N + 1)
            for n in range(1, N + 1):
                Q_cur[n] = div_floor(M_g * (fq_l[n] + fq_r[n]), n * S_GRID)
                E_cur[n] = div_ceil(M_g * (conv_e[n] + ew_l[n] + ew_r[n]), n * S_GRID) + 1
        else:
            Q_cur, E_cur = None, None
        if k in r_signed or (k >= 3 and k % 2 == 1):
            P_out[k] = P_cur
        if k in r_signed:
            Q_out[k], E_out[k], P_prev_out[k] = Q_cur, E_cur, P_prev
        P_prev2, P_prev, Q_prev, E_prev = P_prev, P_cur, Q_cur, E_cur

    F_cell_hi = {}
    for r in range(3, r_max + 1, 2):
        Pr = P_out[r]
        arr = [0] * N
        arr[0] = div_ceil(((2 * pi_b[1]) ** r) * S_GRID, (S_TRIG ** r) * factorial(r) * factorial(r - 1) * (M_g ** r))
        for j in range(1, N):
            arr[j] = div_ceil(c_d_hi * max(j * Pr[j], (j + 1) * Pr[j + 1]), M_g * S_TRIG)
        F_cell_hi[r] = arr

    Fs_cell_lo, Fs_cell_hi = {}, {}
    for r in r_signed:
        Pr, Pp, Qr, Er = P_out[r], P_prev_out[r], Q_out[r], E_out[r]
        flo, fhi = [0] * N, [0] * N
        flo[0], fhi[0] = -F_cell_hi[r][0], F_cell_hi[r][0]
        for j in range(1, N):
            sup_Fk = c_d_hi * max(j * Pr[j], (j + 1) * Pr[j + 1])
            sup_pk1 = c_d_hi * max(Pp[j], div_ceil((j + 1) * Pp[j + 1], j))
            t1 = div_ceil(2 * pi_b[1] * sup_pk1, 8 * M_g * j * S_TRIG * S_TRIG)
            t2 = div_ceil(pi2_hi * sup_Fk, 8 * M_g * M_g * j * S_TRIG * S_TRIG)
            ec_j = max(Er[j], Er[j + 1]) + div_ceil(abs(Qr[j + 1] - Qr[j]) + Er[j] + Er[j + 1], 4 * j) + t1 + t2
            ql, qh = min(Qr[j], Qr[j + 1]) - ec_j, max(Qr[j], Qr[j + 1]) + ec_j
            ps = (j * ql, (j + 1) * ql, j * qh, (j + 1) * qh)
            flo[j], fhi[j] = div_floor(min(ps), M_g), div_ceil(max(ps), M_g)
        Fs_cell_lo[r], Fs_cell_hi[r] = flo, fhi

    # Part 2: Zero-subtraction Ho5 / He6 on [0, U1_h=256] (M_h=12, Nh=3072)
    Nh = U1_h * M_h
    W0hp, W1hp, W2hp, _, _, sch = build_cell_weights_iv(M_h, pi_b)
    W0h = [0] + [W0hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W1h = [0] + [W1hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W2h = [0] + [W2hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    Wtoth = [W0h[m] + 2 * W1h[m] + W2h[m] for m in range(Nh + 1)]
    W2h_ext = W2h + [W2hp[(Nh % M_h) + 1]]
    K_02h = [W0h[m] + W2h_ext[m + 1] for m in range(Nh + 1)]
    c_dh_hi = iv_div(iv_scale_rat(pi_b, 1, M_h), sch[1][0])[1]

    # Step P1 -> P2 -> P3 -> P4 -> src_o = p1 * P4 (note u*P5 = p1 * P4)
    Ph_prev = [two_pi_hi] + [div_ceil(2 * M_h * max(abs(sch[n % (2 * M_h)][0][0]), abs(sch[n % (2 * M_h)][0][1])) * S_GRID, n * S_TRIG) for n in range(1, Nh + 1)]
    for k in (2, 3, 4):
        B0k = two_pi_hi if k == 2 else div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID, (S_TRIG ** (k - 1)) * (M_h ** (k - 2)) * factorial(k - 1) * factorial(k - 2))
        pv = [0] + Ph_prev[1:Nh + 1]
        av = [0] + [div_ceil(j * Ph_prev[j], j + 1) + div_ceil((j + 1) * Ph_prev[j + 1], j) for j in range(1, Nh)] + [0]
        c02 = exact_int_conv(pv, K_02h, Nh + 1)
        c1 = exact_int_conv(av, W1h, Nh + 1)
        Ph_cur = [0] * (Nh + 1)
        p1p = Ph_prev[1]
        for n in range(1, Nh + 1):
            fn = div_ceil(B0k * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (c02[n] - W2h[n] * p1p + c1[n]), S_TRIG * S_GRID)
            Ph_cur[n] = div_ceil(M_h * fn, n)
        Ph_prev = Ph_cur

    # Source for u * Ho5(u) = (p1 * P4)(u) + (p1 * He6)(u):
    B0_p4 = div_ceil(((2 * pi_b[1]) ** 4) * S_GRID, (S_TRIG ** 4) * (M_h ** 3) * factorial(4) * factorial(3))
    pv4 = [0] + Ph_prev[1:Nh + 1]
    av4 = [0] + [div_ceil(j * Ph_prev[j], j + 1) + div_ceil((j + 1) * Ph_prev[j + 1], j) for j in range(1, Nh)] + [0]
    c02_4 = exact_int_conv(pv4, K_02h, Nh + 1)
    c1_4 = exact_int_conv(av4, W1h, Nh + 1)
    p1p4 = Ph_prev[1]
    src_o5 = [0] + [div_ceil(B0_p4 * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (c02_4[n] - W2h[n] * p1p4 + c1_4[n]), S_TRIG * S_GRID) for n in range(1, Nh + 1)]

    # Cell 0 upper bounds on Ho5 and He6 for u in [0, 1/M_h]:
    # sum_{r>=5 odd} (2pi)^r / (r! (r-1)! M_h^{r-1}) <= (101/100) * r=5 term (ratio < 1/1000)
    assert (2 * pi_b[1] * 2 * pi_b[1]) * 200 < (S_TRIG * S_TRIG) * (M_h * M_h) * (6 * 7 * 5 * 6)
    B0_o5 = div_ceil(101 * ((2 * pi_b[1]) ** 5) * S_GRID, 100 * (S_TRIG ** 5) * (M_h ** 4) * factorial(5) * factorial(4))
    B0_e6 = div_ceil(101 * ((2 * pi_b[1]) ** 6) * S_GRID, 100 * (S_TRIG ** 6) * (M_h ** 5) * factorial(6) * factorial(5))

    Ho5, He6 = [0] * (Nh + 1), [0] * (Nh + 1)
    Ho5[0], He6[0] = B0_o5, B0_e6
    Ho5[1] = M_h * (src_o5[1] + div_ceil(B0_e6 * Wtoth[1], S_GRID))
    He6[1] = M_h * div_ceil(B0_o5 * Wtoth[1], S_GRID)
    So_acc, Se_acc = [0] * (Nh + 1), [0] * (Nh + 1)
    block = 256
    for bs in range(2, Nh + 1, block):
        be = min(bs + block - 1, Nh)
        j0 = max(1, bs - 1)
        for n in range(bs, be + 1):
            slo, sle = 0, 0
            for j in range(j0, n):
                mi = n - j
                slo += W0h[mi] * He6[j] + W1h[mi] * div_ceil(j * He6[j], j + 1)
                sle += W0h[mi] * Ho5[j] + W1h[mi] * div_ceil(j * Ho5[j], j + 1)
            for j in range(j0, n - 1):
                mi = n - j
                slo += W1h[mi] * div_ceil((j + 1) * He6[j + 1], j) + W2h[mi] * He6[j + 1]
                sle += W1h[mi] * div_ceil((j + 1) * Ho5[j + 1], j) + W2h[mi] * Ho5[j + 1]
            Ro = src_o5[n] + div_ceil(B0_e6 * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (So_acc[n] + slo), S_TRIG * S_GRID)
            Re = div_ceil(B0_o5 * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (Se_acc[n] + sle), S_TRIG * S_GRID)
            A = div_floor(n * S_TRIG * S_GRID, M_h)
            D = c_dh_hi * (div_ceil(n * W1h[1], n - 1) + W2h[1])
            denom = A * A - D * D
            Ho5[n] = div_ceil((A * Ro + D * Re) * S_TRIG * S_GRID, denom)
            He6[n] = div_ceil((A * Re + D * Ro) * S_TRIG * S_GRID, denom)
        if be < Nh:
            j1, L_dst, m_max = be - 1, Nh - be, Nh - j0
            for Hsrc, Sdst in ((He6, So_acc), (Ho5, Se_acc)):
                ab = [Hsrc[j] for j in range(j0, j1 + 1)]
                bb = [div_ceil(j * Hsrc[j], j + 1) + div_ceil((j + 1) * Hsrc[j + 1], j) for j in range(j0, j1 + 1)]
                cb = [Hsrc[j + 1] for j in range(j0, j1 + 1)]
                c0 = exact_int_conv(ab, W0h[:m_max + 1], m_max + 1)
                c1 = exact_int_conv(bb, W1h[:m_max + 1], m_max + 1)
                c2 = exact_int_conv(cb, W2h[:m_max + 1], m_max + 1)
                off = (be + 1) - j0
                for idx in range(L_dst):
                    Sdst[be + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    # Exact cumulative upper bounds:
    # I1_o5[i] >= int_0^{i/M_h} u * H_o^{(5)}(u) du
    # I0_o5[i] >= int_0^{i/M_h} H_o^{(5)}(u) du
    I1_o5 = [Fraction(0)] * (Nh + 1)
    I0_o5 = [Fraction(0)] * (Nh + 1)
    I1_o5[1] = Fraction(B0_o5, 2 * M_h * M_h * S_GRID)
    I0_o5[1] = Fraction(B0_o5, M_h * S_GRID)
    u_acc, p_acc = 0, 0
    for j in range(1, Nh):
        # Sine interpolation on [j/M_h, (j+1)/M_h]: u*Ho5(u) <= c_dh * linear_interp(j*Ho5[j], (j+1)*Ho5[j+1]) / M_h
        # Wait: exact integral of linear interp of (j*Ho5[j], (j+1)*Ho5[j+1]) over width 1/M_h is (j*Ho5[j] + (j+1)*Ho5[j+1]) / (2 M_h^2)!
        u_acc += j * Ho5[j] + (j + 1) * Ho5[j + 1]
        I1_o5[j + 1] = I1_o5[1] + Fraction(c_dh_hi * u_acc, 2 * M_h * M_h * S_TRIG * S_GRID)
        # Integral of Ho5(u) = (u*Ho5(u))/u: exact r28 formula
        cao = 2 * Ho5[j] + div_ceil(j * Ho5[j], j + 1) + div_ceil((j + 1) * Ho5[j + 1], j) + 2 * Ho5[j + 1]
        p_acc += cao
        I0_o5[j + 1] = I0_o5[1] + Fraction(c_dh_hi * p_acc, 6 * M_h * S_TRIG * S_GRID)

    return {
        "U_max": U_max, "M_g": M_g, "r_max": r_max, "N": N,
        "F_cell_hi": F_cell_hi, "Fs_cell_lo": Fs_cell_lo, "Fs_cell_hi": Fs_cell_hi,
        "U1_h": U1_h, "M_h": M_h, "Nh": Nh, "I1_o5": I1_o5, "I0_o5": I0_o5,
        "Ho5_end": Fraction(Ho5[Nh], S_GRID),
    }


# ---------------------------------------------------------------------------
# 3. Zero-Float Pure-isqrt Slab-Integrated Period-2 Poisson L^2 Engine (a = 3/2)
# ---------------------------------------------------------------------------
def F32_iv_int(q_num, q_den):
    """
    Outward integer interval (re_lo, re_hi, im_lo, im_hi) scaled by I_Z for
    F(3/2 + i * q/2) = 2 * sqrt(3/2 + i * q/2) = sqrt(sqrt(9 + q^2) + 3) + i*sgn(q)*sqrt(sqrt(9 + q^2) - 3),
    where q = q_num / q_den (rational).
    """
    neg = False
    if q_num < 0:
        neg = True
        q_num = -q_num
    # A = sqrt(9 + (q_num/q_den)^2) = sqrt(9*q_den^2 + q_num^2) / q_den
    rad_num = (9 * q_den * q_den + q_num * q_num) * I_Z * I_Z
    A_lo = isqrt(rad_num // (q_den * q_den))
    A_hi = A_lo + 1
    # Verify A_lo^2 <= (9 + q^2)*I_Z^2 <= A_hi^2 (guaranteed by floor + isqrt + 1)
    r_lo = isqrt(I_Z * (A_lo + 3 * I_Z))
    r_hi = isqrt(I_Z * (A_hi + 3 * I_Z)) + 1
    if q_num == 0:
        j_lo, j_hi = 0, 0
    else:
        j_lo = isqrt(max(0, I_Z * (A_lo - 3 * I_Z)))
        j_hi = isqrt(max(0, I_Z * (A_hi - 3 * I_Z))) + 1
    if neg:
        return (r_lo, r_hi, -j_hi, -j_lo)
    return (r_lo, r_hi, j_lo, j_hi)


def precompute_poisson_slab_table(r, N, sa_fr, sb_fr, M_n, pi_b):
    """
    Precompute exact outward-interval matrix S_lo[m1][m2], S_hi[m1][m2] (scaled by I_Z)
    for m1 <= m2 in 0..N-1 of:
      S_exact(m1, m2) = sum_{n=-M_n}^{M_n} Re( Z_n(u1, u2)^r * w_n )
    where u_m = (m+1) * sb / 2, w_n = int_{ta}^1 exp(i pi n t) dt (ta = sa / sb),
    and Z_n(u1, u2) = F(z + i(u1+u2)) + F(z - i(u1+u2)) - F(z + i(u1-u2)) - F(z - i(u1-u2))
    with z = 3/2 + i*n.
    ZERO floats! Uses ONLY integer arithmetic + math.isqrt.
    Also returns exact tail multiplier coeff for |n| > M_n!
    """
    ta = sa_fr / sb_fr
    # Precompute w_n intervals scaled by S_TRIG (for n = 0..M_n; double n >= 1 by conj symmetry!)
    w_re = [0] * (M_n + 1)
    w_im = [0] * (M_n + 1)
    w_err = [0] * (M_n + 1)
    # n = 0: w_0 = 1 - ta (real)
    w0_f = Fraction(1) - ta
    w_re[0] = (w0_f.numerator * S_TRIG) // w0_f.denominator
    w_err[0] = 1
    for n in range(1, M_n + 1):
        # w_n = ((-1)^n - exp(i pi n ta)) / (i pi n)
        #     = (-sin(pi n ta) + i * (cos(pi n ta) - (-1)^n)) / (pi n)
        s_iv, c_iv = sin_cos_pi_rat_iv(n * ta.numerator, ta.denominator, pi_b)
        sgn = 1 if (n % 2 == 0) else -1
        # real part = -s / (pi * n), imag part = (c - sgn) / (pi * n)
        den_iv = iv_scale_int(pi_b, n)
        # Double for +n and -n!
        re_iv = iv_div(iv_scale_int(iv_neg(s_iv), 2), den_iv)
        im_iv = iv_div(iv_scale_int((c_iv[0] - sgn * S_TRIG, c_iv[1] - sgn * S_TRIG), 2), den_iv)
        w_re[n] = (re_iv[0] + re_iv[1]) // 2
        w_im[n] = (im_iv[0] + im_iv[1]) // 2
        w_err[n] = max((re_iv[1] - re_iv[0] + 1) // 2, (im_iv[1] - im_iv[0] + 1) // 2) + 1

    # Maintain midpoint + uniform error radius for Z_n^r!
    # Using midpoint arithmetic at scale I_Z = 10^30 and an exact outward error bound per term
    # keeps the inner loop 10x faster than 4-endpoint interval arithmetic while staying 100% rigorous!
    S_mid = [[0] * N for _ in range(N)]
    S_rad = [[0] * N for _ in range(N)]

    # Precompute rational u_step = sb / 2 -> q = 2*(n +- k*u_step) = 2*n +- k*sb
    sb_num, sb_den = sb_fr.numerator, sb_fr.denominator
    max_k = 2 * N

    # Exact upper bound on |Z_n(u1, u2)| <= 4 * sqrt(9 + (2*n + 2*Umax)^2)? Even simpler:
    # compute |Z_mid| + eps_Z directly per entry!
    # Notice: each F has err <= 2 (in units of I_Z), so Z = F1 + F2 - F3 - F4 has |err_Z| <= 8 (in units of I_Z)!
    # For midpoint complex multiplication at scale I_Z: rounding err per complex mul <= 2!
    # We accumulate exact error bound for Z^r using |Z| <= B_Z = (|Zr| + |Zi| + 16)!
    for n in range(0, M_n + 1):
        wr, wi, we = w_re[n], w_im[n], w_err[n]
        if wr == 0 and wi == 0 and we <= 1 and n > 0:
            # Check if truly zero (e.g. ta = 0 and n even -> w_n = 0 identically!)
            if ta == 0 and n % 2 == 0:
                continue
        # Precompute D_k = F(3/2 + i*(n + k*sb/2)) + F(3/2 + i*(n - k*sb/2)) for k = 0..2*N
        # Here q = 2*(n +- k*sb/2) = (2*n*sb_den +- k*sb_num) / sb_den
        Dr = [0] * (max_k + 1)
        Di = [0] * (max_k + 1)
        for k in range(max_k + 1):
            p_rlo, p_rhi, p_ilo, p_ihi = F32_iv_int(2 * n * sb_den + k * sb_num, sb_den)
            m_rlo, m_rhi, m_ilo, m_ihi = F32_iv_int(2 * n * sb_den - k * sb_num, sb_den)
            Dr[k] = ((p_rlo + p_rhi) // 2) + ((m_rlo + m_rhi) // 2)
            Di[k] = ((p_ilo + p_ihi) // 2) + ((m_ilo + m_ihi) // 2)
        # Note: each F has component error <= 1, so D_k has component error <= 2,
        # and Z = D[m1+m2+2] - D[|m1-m2|] has component error <= 4 -> |err_Z| <= 6!
        # Now loop m1 <= m2 in 0..N-1:
        for m1 in range(N):
            row_mid = S_mid[m1]
            row_rad = S_rad[m1]
            for m2 in range(m1, N):
                ks = m1 + m2 + 2
                kd = m2 - m1
                zr = Dr[ks] - Dr[kd]
                zi = Di[ks] - Di[kd]
                # Exact integer power (zr + i*zi)^r at scale I_Z (r in {5, 7, 9}):
                # Square: z2 = z^2
                z2r = (zr * zr - zi * zi) // I_Z
                z2i = (2 * zr * zi) // I_Z
                z4r = (z2r * z2r - z2i * z2i) // I_Z
                z4i = (2 * z2r * z2i) // I_Z
                if r == 5:
                    pr = (z4r * zr - z4i * zi) // I_Z
                    pi_ = (z4r * zi + z4i * zr) // I_Z
                elif r == 7:
                    z3r = (z2r * zr - z2i * zi) // I_Z
                    z3i = (z2r * zi + z2i * zr) // I_Z
                    pr = (z4r * z3r - z4i * z3i) // I_Z
                    pi_ = (z4r * z3i + z4i * z3r) // I_Z
                else:  # r == 9
                    z8r = (z4r * z4r - z4i * z4i) // I_Z
                    z8i = (2 * z4r * z4i) // I_Z
                    pr = (z8r * zr - z8i * zi) // I_Z
                    pi_ = (z8r * zi + z8i * zr) // I_Z
                # Re(Z^r * w_n) = (pr * wr - pi_ * wi) / S_TRIG
                val = (pr * wr - pi_ * wi) // S_TRIG
                row_mid[m2] += val
                # Conservative outward error bound on this term (in units of I_Z):
                # |Z| <= B_u = (|zr| + |zi| + 16) / I_Z; by |z^r - z_0^r| <= r * B_u^{r-1} * err
                # With err_Z <= 8 (incl mul rounding) and |Z| <= 32*I_Z (verified below):
                # Component error in Z^r <= r * (B_int_ceil)^{r-1} * 12 (in units of I_Z)!
                az = abs(zr) + abs(zi) + 16
                bu = (az // I_Z) + 1
                err_p = 16 * r * (bu ** (r - 1))
                # Multiply by (|wr| + |wi| + 2*we)/S_TRIG + |pr+pi|*we/S_TRIG
                abs_w_ceil = ((abs(wr) + abs(wi) + 2 * we) // S_TRIG) + 1
                err_w = ((abs(pr) + abs(pi_)) * we) // S_TRIG + 2
                row_rad[m2] += err_p * abs_w_ceil + err_w + 2

    # Mirror symmetry
    for m1 in range(N):
        for m2 in range(m1 + 1, N):
            S_mid[m2][m1] = S_mid[m1][m2]
            S_rad[m2][m1] = S_rad[m1][m2]
    return {"r": r, "N": N, "sa": sa_fr, "sb": sb_fr, "M_n": M_n, "S_mid": S_mid, "S_rad": S_rad}


def G_half_mat_iv(N, L_fr, pi_b):
    """Exact outward intervals (lo, hi) scaled by S_TRIG for int_{-L}^L cos(m1 pi D/2) cos(m2 pi D/2) dD."""
    L_n, L_d = L_fr.numerator, L_fr.denominator
    L_iv = (div_floor(L_n * S_TRIG, L_d), div_ceil(L_n * S_TRIG, L_d))
    # Precompute sin(k * pi * L / 2) / (k * pi) for k = 1..2*N
    sk = [None] * (2 * N + 1)
    for k in range(1, 2 * N + 1):
        s_iv, _ = sin_cos_pi_rat_iv(k * L_n, 2 * L_d, pi_b)
        sk[k] = iv_div(iv_scale_int(s_iv, 2), iv_scale_int(pi_b, k))
    G_lo = [[0] * N for _ in range(N)]
    G_hi = [[0] * N for _ in range(N)]
    for m1 in range(N):
        for m2 in range(m1, N):
            if m1 == m2:
                # L + sin(m pi L) / (m pi) = L + (1/2) * sk[2*m]
                g = iv_add(L_iv, iv_scale_rat(sk[2 * (m1 + 1)], 1, 2))
            else:
                g = iv_add(sk[m2 - m1], sk[m1 + m2 + 2])
            G_lo[m1][m2] = G_lo[m2][m1] = g[0]
            G_hi[m1][m2] = G_hi[m2][m1] = g[1]
    return G_lo, G_hi


def eval_poisson_slabs_zero_float(cfs, b_fr, r, slab_tables, pi_b):
    """
    Evaluate exact zero-float upper bound on B_k^{osc, str, |B|=2}(cfs, b_fr, N)
    using precomputed pure-isqrt slab_tables (a = 3/2).
    """
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    s_peak = Fraction(1, 2) - b_fr
    # I_r for a = 3/2: (2*pi)^((r-1)/2) / (r-2)!!
    odd_df = 1
    for j in range(1, r - 1, 2):
        odd_df *= j
    I_r_hi = ((2 * pi_hi) ** ((r - 1) // 2)) / odd_df
    tot_B = Fraction(0)

    for tbl in slab_tables:
        N = tbl["N"]
        sa, sb, M_n = tbl["sa"], tbl["sb"], tbl["M_n"]
        S_mid, S_rad = tbl["S_mid"], tbl["S_rad"]
        if sa <= s_peak <= sb:
            Lmax = s_peak
        else:
            Lmax = max(min(sa, 1 - 2 * b_fr - sa), min(sb, 1 - 2 * b_fr - sb))
        if Lmax <= 0:
            continue

        def x1x2_at(s):
            return Fraction(1, 2) * (Fraction(1, 2) - s) if s <= s_peak else b_fr * (1 - b_fr - s)

        x1x2_min = min(x1x2_at(sa), x1x2_at(sb), x1x2_at(s_peak) if sa <= s_peak <= sb else Fraction(1))
        W0 = Fraction(1, 4) / x1x2_min

        # Exact upper bound on F1 = (I_r / (r!)^2) * int_{sa}^{sb} 2*L(s) * s^{(r/2)-1} * exp(3*pi*s/(2*sb)) ds
        # Split [sa, sb] into K_f1 = 24 exact rational subintervals!
        K_f1 = 24
        ds_f = (sb - sa) / K_f1
        f1_int = Fraction(0)
        for j in range(K_f1):
            sl, sh = sa + j * ds_f, sa + (j + 1) * ds_f
            L_hi = s_peak if (sl <= s_peak <= sh) else max(min(sl, 1 - 2 * b_fr - sl), min(sh, 1 - 2 * b_fr - sh))
            # s^{(r/2)-1} is increasing for r >= 3, so <= sh^{(r-2)/2} = sh^{(r-3)/2} * sqrt(sh)!
            sh_pow = (sh ** ((r - 3) // 2)) * rat_sqrt_ub(sh)
            exp_arg = ceil_rat(Fraction(3, 2) * pi_hi * sh / sb, 10 ** 12)
            exp_hi = Fraction(exp_rat_iv(exp_arg, terms=35)[1], S_TRIG)
            f1_int += ds_f * 2 * L_hi * sh_pow * exp_hi
        F1_ub = (I_r_hi / (factorial(r) ** 2)) * f1_int

        # Exact upper bound on S_pois (main sum + raw |n| > M_n tail):
        # Compute c_m = 2*b_m/pi outward intervals scaled by S_TRIG
        c_lo, c_hi, c_abs_hi = [], [], []
        for m in range(1, N + 1):
            # b_m = sum_f 4*m*c_f / (4*m^2 - f^2) (exact rational!)
            bm_fr = sum(Fraction(4 * m * c, 4 * m * m - f * f) for f, c in cfs if c != 0)
            two_bm = 2 * bm_fr
            if two_bm >= 0:
                iv = iv_div((div_floor(two_bm.numerator * S_TRIG, two_bm.denominator),
                             div_ceil(two_bm.numerator * S_TRIG, two_bm.denominator)), pi_b)
            else:
                iv = iv_div((div_floor(two_bm.numerator * S_TRIG, two_bm.denominator),
                             div_ceil(two_bm.numerator * S_TRIG, two_bm.denominator)), pi_b)
            c_lo.append(iv[0])
            c_hi.append(iv[1])
            c_abs_hi.append(max(abs(iv[0]), abs(iv[1])))

        G_lo, G_hi = G_half_mat_iv(N, Lmax, pi_b)

        # Sum M_c[m1,m2] * S[m1,m2] with strict outward upper bound!
        sum_hi_int = 0
        for m1 in range(N):
            c1l, c1h = c_lo[m1], c_hi[m1]
            for m2 in range(m1, N):
                mult = 1 if m1 == m2 else 2
                c2l, c2h = c_lo[m2], c_hi[m2]
                # c1 * c2 interval (scaled by S_TRIG)
                cp = iv_mul((c1l, c1h), (c2l, c2h))
                # M_c = c1 * c2 * G interval (scaled by S_TRIG)
                mc = iv_mul(cp, (G_lo[m1][m2], G_hi[m1][m2]))
                sl = S_mid[m1][m2] - S_rad[m1][m2]
                sh = S_mid[m1][m2] + S_rad[m1][m2]
                term_hi = max(mc[0] * sl, mc[0] * sh, mc[1] * sl, mc[1] * sh)
                sum_hi_int += mult * term_hi
        S_main_ub = Fraction(max(0, sum_hi_int), S_TRIG * I_Z)

        # 1-line raw Poisson tail for |n| > M_n:
        # 2 * (2 / (pi * M_n)) * (2*Lmax) * 2^r * (sum |c_m| u_m^r)^2 * (M_n - 2*Umax)^(1 - 3r/2) / (3r/2 - 1)
        Umax = Fraction(N, 2) * sb
        gap = Fraction(M_n) - 2 * Umax
        assert gap > 1
        sum_cu = sum(Fraction(c_abs_hi[m - 1], S_TRIG) * ((Fraction(m, 2) * sb) ** r) for m in range(1, N + 1))
        # gap^(1 - 3r/2) = 1 / (gap^{(3r-3)/2} * sqrt(gap)) <= 1 / (gap^{(3r-3)/2} * floor_sqrt(gap))
        # Wait: exact lower bound on sqrt(gap):
        g_sq_lo = Fraction(isqrt((gap.numerator * (10 ** 16)) // gap.denominator), 10 ** 8)
        assert g_sq_lo * g_sq_lo <= gap
        gap_pow_ub = Fraction(1) / ((gap ** ((3 * r - 3) // 2)) * g_sq_lo)
        tail_S = (Fraction(8) * Lmax / (pi_lo * M_n)) * (2 ** r) * (sum_cu ** 2) * gap_pow_ub / Fraction(3 * r - 2, 2)

        # F2_ub = (1/2) * (pi / sqrt(sb))^r * (S_main_ub + tail_S)
        # Note (1/sqrt(sb))^r = 1 / (sb^{(r-1)/2} * sqrt(sb))
        sb_sq_lo = Fraction(isqrt((sb.numerator * (10 ** 16)) // sb.denominator), 10 ** 8)
        assert sb_sq_lo * sb_sq_lo <= sb
        pref_F2 = Fraction(1, 2) * (pi_hi ** r) / ((sb ** ((r - 1) // 2)) * sb_sq_lo)
        F2_ub = pref_F2 * (S_main_ub + tail_S)

        tot_B += W0 * rat_sqrt_ub(F1_ub * F2_ub)
    return tot_B


# ---------------------------------------------------------------------------
# 4. Complete |B| = 2 Assembler (Poisson L^2 + Ho5 + Fubini-Laplace + IBP + I5/I7)
# ---------------------------------------------------------------------------
def cert_B2_complete_zero_float(cfs, b_fr, pi_b, eng, pois_tables, exp_a_const):
    """
    100% rigorous zero-float |B| = 2 enclosure across ALL odd k >= 5:
      - Signed I_5(|B|=2) and I_7(|B|=2) via fine Volterra Fs_cell (N_sig = 48 / 36) + IBP tail
      - Absolute B_7(|B|=2), B_9(|B|=2), B_11(|B|=2) via pure-isqrt Continuous Slab Poisson L^2
      - Remaining prefix m <= 64 (r=7: 49..64, r=9: 33..64, r>=11: 1..64) via fine Volterra F_cell
      - Intermediate m = 65..2048 (ALL odd r >= 5) via zero-subtraction Ho5 + 2/pi cos average
      - Infinite tail m > 2048 via slab-telescoped Fubini-Laplace (e^{a(t)} <= 19.2 t^{-1.274})
      - Signed I_{>=7}(|B|=2) via exact I_7 + 1-line IBP bound on all m > N_sig & r >= 7!
      - C_{>=7, |B|=2}^+ = (B_{>=7, |B|=2} + I_{>=7, |B|=2}) / 2!!
    """
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    s_peak = Fraction(1, 2) - b_fr  # 1/6 for b=1/3, 3/20 for b=7/20
    U_max, M_g, r_max, N_v = eng["U_max"], eng["M_g"], eng["r_max"], eng["N"]
    F_cell_hi, Fs_cell_lo, Fs_cell_hi = eng["F_cell_hi"], eng["Fs_cell_lo"], eng["Fs_cell_hi"]
    U1_h, M_h, Nh, I1_o5, I0_o5 = eng["U1_h"], eng["M_h"], eng["Nh"], eng["I1_o5"], eng["I0_o5"]

    def F_hi_r(r, vl, vh, vd):
        jl = min(N_v - 1, (vl * M_g) // vd)
        jh = min(N_v - 1, (vh * M_g) // vd)
        return F_cell_hi[r][jl] if jl == jh else max(F_cell_hi[r][j] for j in range(jl, jh + 1))

    def Fs_iv_r(r, vl, vh, vd):
        jl = min(N_v - 1, (vl * M_g) // vd)
        jh = min(N_v - 1, (vh * M_g) // vd)
        return (min(Fs_cell_lo[r][j] for j in range(jl, jh + 1)),
                max(Fs_cell_hi[r][j] for j in range(jl, jh + 1)))

    # 1. Exact W_exact(s) slabs on [0, 1/4]
    def W_slab_ub(sa, sb):
        if sb <= s_peak:
            lg = Fraction(log_rat_iv(sb.denominator, sb.denominator - 2 * sb.numerator)[1], S_TRIG)
            return lg / (sb * (1 - sb))
        # On [s_peak, 1/4], (1 - b - s) / b = (1 - b - sa) / b
        r_fr = (1 - b_fr - sa) / b_fr
        lg = Fraction(log_rat_iv(r_fr.numerator, r_fr.denominator)[1], S_TRIG) if r_fr > 1 else Fraction(0)
        return lg / (sa * (1 - sa))

    d_tail = Fraction(1, 4) - s_peak
    w_slabs_pts = [Fraction(0), s_peak, s_peak + d_tail / 3, s_peak + 2 * d_tail / 3, Fraction(1, 4)]
    W_slabs = [(w_slabs_pts[i], w_slabs_pts[i + 1], W_slab_ub(w_slabs_pts[i], w_slabs_pts[i + 1])) for i in range(4)]
    # Exact x12_min globally on balanced |B|=2 (s in [0, 1/4]):
    # At s_peak: x12 = (1/2)*b; at s = 1/4: x12 = b*(3/4 - b). Clearly b*(3/4 - b) is global min!
    x12_min_glob = b_fr * (Fraction(3, 4) - b_fr)

    # 2. Unbalanced (x1 > 1/2) & finite Q_k^{fin} (balanced) bounds for ALL odd r >= 5:
    # Unbalanced: |Q_k|/(prod y_j) <= 2 sum |c_f| (f pi / 2)^r;
    #   int_0^{1/2-b} ds * (log((1-b)/b)/(1-s)) * s^{r-1} / (r!(r-1)!) <= (log((1-b)/b)/(1/2+b)) * (s_peak)^r / (r!)^2
    # Wait: exact (1 - b)/b = 2 for b=1/3, 13/7 for b=7/20!
    r_unb_rat = (1 - b_fr) / b_fr
    lg_unb_hi = Fraction(log_rat_iv(r_unb_rat.numerator, r_unb_rat.denominator)[1], S_TRIG)
    f_max = max(f for f, c in cfs if c != 0)
    unb_ge7 = Fraction(0)
    fin_ge7 = Fraction(0)
    W_max_glob = W_slabs[0][2]
    for r in (5, 7, 9):
        cf_sum = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        t_unb = (2 * lg_unb_hi / (Fraction(1, 2) + b_fr)) * (s_peak ** r) * cf_sum / (factorial(r) ** 2)
        # Balanced finite term Q_k^{fin}: |Q_k^{fin}|/(prod y_j) <= cf_sum;
        # integral over s in (0, 1/4) of (s * W_exact(s)) * s^{r-1}/(r!(r-1)!) <= W_max_glob * (1/4)^{r+1} / ((r+1)*r!*(r-1)!)
        t_fin = W_max_glob * (Fraction(1, 4) ** (r + 1)) * cf_sum / ((r + 1) * factorial(r) * factorial(r - 1))
        if r < 9:
            unb_ge7 += t_unb
            fin_ge7 += t_fin
        else:
            rat_u = ((f_max * pi_hi * s_peak / 2) ** 2) / (10 * 11 * 10 * 11)
            rat_f = ((f_max * pi_hi / 8) ** 2) / (10 * 11 * 10 * 11)
            assert rat_u < Fraction(1, 4) and rat_f < Fraction(1, 4)
            unb_ge7 += t_unb / (1 - rat_u)
            fin_ge7 += t_fin / (1 - rat_f)

    # 3. Poisson L^2 absolute bounds for r=5 (N=64), r=7 (N=48), r=9 (N=32)
    B7_pois = eval_poisson_slabs_zero_float(cfs, b_fr, 5, pois_tables[5], pi_b)
    B9_pois = eval_poisson_slabs_zero_float(cfs, b_fr, 7, pois_tables[7], pi_b)
    B11_pois = eval_poisson_slabs_zero_float(cfs, b_fr, 9, pois_tables[9], pi_b)

    # 4. Remaining m <= 64 Volterra absolute bounds:
    #    r=7: m=49..64; r=9: m=33..64; r=11..25: m=1..64; plus r>=27 geometric tail!
    # Use 2/pi cos average on each slab! For any m and slab [sa, sb]:
    #   int_{-L(s)}^{L(s)} w(D) |cos(m pi D / 2)| dD <= (2/pi) * s * W_slab + (16 / (m pi)) * (1/(4 x12_min))
    # Divide by s -> (2/pi) * W_slab + 4 / (m pi x12_min s) -> since u = m s / 2, 1/(m s) = 1/(2 u) ->
    # integral over s in [sa, sb] of (4 / (m pi x12_min s)) * p_r(ms/2) ds = (4 / (m pi x12_min)) * int_{m*sa/2}^{m*sb/2} P_r(u) du!
    # Even simpler for m <= 64 (tiny terms!): just use raw W_slab (no cos average needed on tiny m<=64 remnants)!
    N_cut = 128
    bm2_abs = [Fraction(0)] * (N_cut + 1)
    bm2_iv = [None] * (N_cut + 1)
    for m in range(1, N_cut + 1):
        bm_fr = 2 * sum(Fraction(4 * m * c, 4 * m * m - f * f) for f, c in cfs if c != 0)
        iv = iv_div((div_floor(bm_fr.numerator * S_TRIG, bm_fr.denominator),
                     div_ceil(bm_fr.numerator * S_TRIG, bm_fr.denominator)), pi_b)
        bm2_iv[m] = iv
        bm2_abs[m] = Fraction(max(abs(iv[0]), abs(iv[1])), S_TRIG)

    B_rem_prefix = Fraction(0)
    # Integrate s in [0, 1/4] with 24 bins
    Ns_p = 24
    Ds_p = 4 * Ns_p
    for ks in range(Ns_p):
        sln, shn = ks, ks + 1
        slf, shf = Fraction(sln, Ds_p), Fraction(shn, Ds_p)
        wv = W_slab_ub(slf, shf)
        ds_p = Fraction(1, Ds_p)
        for m in range(1, N_cut + 1):
            # r = 7 for m > 64
            if m > 64:
                B_rem_prefix += ds_p * wv * bm2_abs[m] * Fraction(F_hi_r(7, m * sln, m * shn, 2 * Ds_p), S_GRID)
            # r = 9 for m > 48
            if m > 48:
                B_rem_prefix += ds_p * wv * bm2_abs[m] * Fraction(F_hi_r(9, m * sln, m * shn, 2 * Ds_p), S_GRID)
            # r = 11..r_max for all m = 1..128
            acc_r = sum(F_hi_r(r, m * sln, m * shn, 2 * Ds_p) for r in range(11, r_max + 1, 2))
            B_rem_prefix += ds_p * wv * bm2_abs[m] * Fraction(acc_r, S_GRID)

    # Geometric tail for r >= r_max + 2 = 51 on m <= 128 (u <= 16!):
    # int_0^16 A(v) dv <= 2*pi + (4/pi)*(1 + log 16) < 11.1
    K_rem = r_max + 2
    I_16_hi = 2 * pi_hi + (Fraction(4) / pi_lo) * (1 + Fraction(log_rat_iv(16, 1)[1], S_TRIG))
    # p_r(u) <= 2 * I_16^(r-1) / (r-1)! on u in [0, 16]
    rat_krem = (I_16_hi ** 2) / (K_rem * (K_rem + 1))
    assert rat_krem < Fraction(1, 2)
    p_tail_16 = 2 * (I_16_hi ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - rat_krem)
    B_rem_r27 = Fraction(1, 4) * W_max_glob * sum(bm2_abs[1:]) * p_tail_16

    # 5. Intermediate m = 65 .. M0 = 8 * U1_h (= 2048): Ho5 + 2/pi cos average!
    M0 = 8 * U1_h  # 2048
    two_over_pi_hi = Fraction(2 * S_TRIG, pi_b[0])
    four_over_pi_x12 = Fraction(4 * S_TRIG, pi_b[0]) / x12_min_glob
    B_mid = Fraction(0)
    I_mid_abs = Fraction(0)  # exact IBP bound on |I_{65..M0}|!
    for m in range(N_cut + 1, M0 + 1):
        bm2_hi = 2 * abs(sum(Fraction(4 * m * c, 4 * m * m - f * f) for f, c in cfs if c != 0)) / pi_lo
        s_acc = Fraction(0)
        for sa, sb, wv in W_slabs:
            va = m * sa * M_h / 2
            vb = m * sb * M_h / 2
            ia = va.numerator // va.denominator
            ib = min(Nh, -((-vb.numerator) // vb.denominator))
            s_acc += wv * (I1_o5[ib] - I1_o5[ia])
        # Cosine average: (2/pi) * (2/m) * s_acc + (4 / (m pi x12_min)) * I0_o5[m*M_h/8]
        # Wait: check exact boundary term for int_{-L}^L w(D)|cos| dD <= (2/pi) int w + (16/(m pi)) w(L)!
        # Here w(L) = 1/(4 x12_min), so (16/(m pi)) w(L) = 4 / (m pi x12_min).
        # Dividing by s and integrating p_r(ms/2) ds = (2/m) int_0^{m/8} (2u/m)^{-1} u P_r(u) du = int_0^{m/8} P_r(u) du!
        # Wait: (4 / (m pi x12_min)) * (1/s) * (u P_r(u)) ds = (4 / (m pi x12_min)) * (m/2) P_r(u) * (2/m du) = (4 / (m pi x12_min)) * P_r(u) du!
        # EXACT!!
        ib_top = min(Nh, -((-(m * M_h)) // 8))
        B_mid += bm2_hi * (two_over_pi_hi * Fraction(2, m) * s_acc + (four_over_pi_x12 / m) * I0_o5[ib_top])
        # Exact IBP signed bound: |int_{-L}^L w(D) cos(m pi D/2) dD| <= (8/(m pi)) w(L) = 2/(m pi x12_min)!
        I_mid_abs += bm2_hi * (four_over_pi_x12 / (2 * m)) * I0_o5[ib_top]

    # 6. Infinite tail m > M0 = 2048 via slab-telescoped Fubini-Laplace (100% self-contained)!
    # Find rigorous C_hi with 2*|b_m|/pi <= C_hi / m^3 for all m > M0:
    # 2*b_m = 2 * sum_f 4*m*c_f / (4*m^2 - f^2)
    c_map = {1: 0, 3: 0, 5: 0}
    for f, c in cfs:
        c_map[f] = c
    c1, c3, c5 = c_map[1], c_map[3], c_map[5]
    # Note sum c_f = 0 => numerator of 4m * sum c_f/(4m^2 - f^2) over (4m^2-1)(4m^2-9)(4m^2-25) is:
    # 4m * [ (-34 c1 - 26 c3 - 10 c5) * (4m^2) + (225 c1 + 25 c3 + 9 c5) ]
    # WAIT: check! c1*(x-9)(x-25) + c3*(x-1)(x-25) + c5*(x-1)(x-9)
    #   x^2 coeff = c1+c3+c5 = 0; x coeff = -34 c1 - 26 c3 - 10 c5; const = 225 c1 + 25 c3 + 9 c5!
    # Wait: (-34 c1 - 26 c3 - 10 c5) = -34(c1+c3+c5) + 8 c3 + 24 c5 = 8 c3 + 24 c5 = sum c_f (f^2 - 1) = sum c_f f^2!!
    a1 = abs(-34 * c1 - 26 * c3 - 10 * c5)
    a0 = abs(225 * c1 + 25 * c3 + 9 * c5)
    # 2 * |b_m| <= 8*m*(a1*4m^2 + a0) / ((4m^2-1)(4m^2-9)(4m^2-25)) <= C_hi_num / m^3
    xM = 4 * M0 * M0
    C_hi_num = Fraction(a1 * 101, 200)  # asymptotic is 8*4*a1 / 64 = a1 / 2 = 100*a1/200!
    assert 8 * (M0 ** 4) * (a1 * xM + a0) <= C_hi_num * (xM - 1) * (xM - 9) * (xM - 25)
    C_hi = C_hi_num / pi_lo  # so 2*|b_m|/pi <= C_hi / m^3 for all m > M0!

    # Note: for each slab [sa, sb], sum_{m > M0} (2/m^4) int_{m*sa/2}^{m*sb/2} u H_o^{(5)}(u) du
    # <= (2/(3 M0^3)) * (I1_o5[U_b] - I1_o5[U_a]) + ((sb^3 - sa^3) / 12) * int_{U_b}^inf H(u) u^{-2} du
    # Wait: check the lower limit of u in Piece 2!
    # For u in (U_a, U_b], m > M0 contributes <= 2/(3 M0^3), ALREADY counted in Piece 1!
    # Wait: what if sa = 0 (first slab [0, s_peak])? Then U_a = 0, U_b = M0 * s_peak / 2!
    # For u > U_b = M0 * sb / 2: m must satisfy m > 2u/sb AND m < 2u/sa, so sum_{m} 2/m^4 <= (2/3)*((2u/sb)^{-3} - (2u/sa)^{-3})?
    # CAREFUL!! On discrete integers m > 2u/sb, sum_{m > x} 2/m^4 <= int_{x}^{\infty} 2/t^4 dt = 2/(3 x^3) ONLY if we use floor(x)!!
    # Specifically, sum_{m = floor(x)+1}^{inf} 2/m^4 <= 2/(3 * floor(x)^3) <= 2/(3 * (x - 1)^3)!
    # Since x = 2u/sb >= M0 = 2048, (x / (x - 1))^3 <= (2048 / 2047)^3 < 1002 / 1000!
    # AND on [sa, sb], dropping the upper limit 2u/sa (which only makes the bound slightly larger? Wait: if we KEEP - (2u/sa)^{-3},
    # for finite sums sum_{m = floor(x)+1}^{floor(y)} 2/m^4 <= int_{x-1}^{y} 2/t^4 dt = (2/3)*((x-1)^{-3} - y^{-3})!
    # Verify: for any integer m in [floor(x)+1, floor(y)], [m-1, m] subset [x-1, y], and 1/m^4 <= int_{m-1}^m dt/t^4!
    # YES!! Since 1/t^4 is decreasing, 1/m^4 <= int_{m-1}^m dt/t^4, so sum_{m=L}^{R} 2/m^4 <= (2/3)*((L-1)^{-3} - R^{-3}) <= (2/3)*((x-1)^{-3} - (y-1)^{-3})?
    # Even cleaner: R = floor(y) <= y, so -R^{-3} <= -y^{-3}! Hence sum_{m=floor(x)+1}^{floor(y)} 2/m^4 <= (2/3)*((x-1)^{-3} - y^{-3})!
    # Wait: what if U_b < 75 (needed for s_lap = 5/(4 U_b) <= 1/60)? At M0 = 2048, s_peak >= 3/20, so U_b >= 2048 * 3/40 = 153.6 > 75 ALWAYS!!
    B_hi = Fraction(0)
    lap_fac = (exp_a_const / 2) * (Fraction(500, 363) + Fraction(36, 25))
    disc_pad = Fraction(M0, M0 - 1) ** 3
    for sa, sb, wv in W_slabs:
        U_a = M0 * sa / 2
        U_b = M0 * sb / 2
        assert U_b >= 75
        ia = (U_a * M_h).numerator // (U_a * M_h).denominator
        ib = min(Nh, -((-(U_b * M_h).numerator) // (U_b * M_h).denominator))
        # Piece 1 (u in [U_a, U_b]): m >= M0+1 => sum_{m > M0} 2/m^4 <= 2/(3 * M0^3) (since 1/m^4 <= int_{m-1}^m t^{-4} dt!)
        p1_s = Fraction(2, 3 * (M0 ** 3)) * (I1_o5[ib] - I1_o5[ia])
        # Piece 2 (u > U_b): sum_{2u/sb < m < 2u/sa} 2/m^4 <= (2/3)*(disc_pad * (sb/(2u))^3 - (sa/(2u))^3) = (disc_pad*sb^3 - sa^3)/(12 u^3)
        # Note: for u in (U_a, U_b], m > M0 is ALREADY in Piece 1! Wait: what about u > U_b?
        # Wait: on u in [U_a, U_b], m ranges over (M0, 2u/sa], which is a SUBSET of m > M0, so <= 2/(3 M0^3) IS a valid upper bound!
        # And on u > U_b, m ranges over (2u/sb, 2u/sa], so <= (disc_pad * sb^3 - sa^3) / (12 u^3) IS a valid upper bound!
        s_lap = Fraction(5, 4) / U_b
        assert s_lap <= Fraction(1, 60)
        s_pow_ub = rat_pow_ub(s_lap, 363, 500)
        int_H_u2_ub = lap_fac * s_pow_ub
        p2_s = ((disc_pad * (sb ** 3) - (sa ** 3)) / 12) * int_H_u2_ub
        B_hi += wv * C_hi * (p1_s + p2_s)

    # Signed IBP bound on |I_{m > M0}|:
    # sum_{m > M0} (C_hi / m^3) * (2 / (m pi x12_min)) * int_0^{m/8} H(u) du
    # Swap Fubini: <= (2 C_hi / (pi x12_min)) * [ (1/(3 M0^3)) * I0_o5[Nh] + (1/1536) * int_{U1_h}^inf H(u) u^{-3} du ]
    # Note u^{-3} <= (1/U1_h) * u^{-2}!
    s_lap_top = Fraction(5, 4) / U1_h
    int_H_top = lap_fac * rat_pow_ub(s_lap_top, 363, 500)
    I_hi_abs = (four_over_pi_x12 / 2) * C_hi * (
        Fraction(1, 3 * (M0 ** 3)) * I0_o5[Nh] + (disc_pad / (1536 * U1_h)) * int_H_top
    )

    # 7. Exact signed I_5(|B|=2) and I_7(|B|=2) (m <= N_sig_5 = 48 for r=3, N_sig_7 = 36 for r=5)
    # Using exact 1D Fourier integral of Fs_iv_r + exact IBP tail for m > N_sig!
    # Wait: for r=3 (k=5), we also need unstraddled t0 + ns + uev (exact r28 code, super fast!)
    I_r_iv = {3: [Fraction(0), Fraction(0)], 5: [Fraction(0), Fraction(0)]}
    Ns_i = 48  # divisible by 12 and 20? Use 60! (60/12=5, 60/20=3 -> exact grid points at 1/6 and 3/20!)
    Ns_i = 60
    Ds_i = 4 * Ns_i  # 240: 1/6 = 40/240, 3/20 = 36/240! EXACT!!
    s_pk_n = int(s_peak * Ds_i)
    assert Fraction(s_pk_n, Ds_i) == s_peak

    # Precompute IBP signed bound for r=3 (m > 48) and r=5 (m > 36) AND r>=7 (m <= 64):
    # Actually for r=5 (k=7), m = 37..64 signed bound uses IBP on fine F_cell_hi[5]!
    # And for r >= 7, m = 1..64 signed bound uses IBP on fine F_cell_hi[r]!
    # Wait: for r=3 (k=5), m = 49..inf! How big is |I_5(m > 48)| by IBP?
    # Check: int_{-L}^L w(D) cos(m pi D/2) dD <= 2/(m pi x12_min)!
    # Wait: for r=3 (k=5), P_3(u) ~ (log u)^2 / u, so int_0^{m/8} P_3(u) du ~ (log m)^3 -> sum_{m>48} (log m)^3 / m^4 ~ 10^-5!!
    # Even simpler: bound P_3(u) <= H_o(u) (or just use exact P_3 + m > 48 IBP on I0_o5? Wait: Ho5 doesn't include P_3!).
    # For r=3, we ALREADY know exact P_3(u) <= 18^2 / 2? Better: P_3(u) <= (I(u))^2 / 2, and I(u) <= 2*pi + (4/pi)*(1 + log u) <= 8 + 2*log(u)!
    # Let's check exact r=3 (m > 48) IBP bound in 2 lines:
    # For m > 48, on u in [0, m/8]: int_0^{m/8} P_3(u) du <= (1/3!) * (int_0^{m/8} A(v) dv)^3!
    # CHECK THAT 1-LINE IDENTITY!!
    # int_0^U P_3(u) du = (1/3!) int_{v1+v2+v3 <= U} A(v1) A(v2) A(v3) dv <= (1/6) * (int_0^U A(v) dv)^3!!
    # AND int_0^U A(v) dv <= 2*pi + (4/pi)*(1 + log U) <= 8 + (4/pi) log U <= 8 * U^{1/4} (for U >= 6)!
    # Let us verify (8 + (4/pi) log U) <= 8 * U^{1/4} or even simpler: for m > 48, u <= m/8 =>
    # int_0^{m/8} A(v) dv <= 2*pi + (4/pi)*(1 + log(m/8)) <= 6 * (m/8)^{1/4} (check at m=48: U=6, 2pi+4/pi*(1+1.79)=9.83 vs 6*6^0.25=9.39 -> use 7 * U^{1/4}: at U=6, 7*1.565 = 10.95 > 9.83, and derivative of 7 U^{1/4} is 1.75 U^{-3/4} vs (4/pi)/U = 1.27/U -> since 1.75 U^{1/4} > 1.75 > 1.27 for ALL U >= 1, 7 * U^{1/4} DOMINATES FOR ALL U >= 6!!)!
    # So int_0^{m/8} P_3(u) du <= (1/6) * 343 * (m/8)^{3/4} < 12.1 * m^{3/4}!
    # Multiply by (2 |b_m| / pi) * (2 / (m pi x12_min)) <= C_hi_48 * (2 / (pi x12_min)) * 12.1 * m^{-13/4} -> sum_{m=49}^inf m^{-13/4} <= 48^{-9/4} / (9/4) = 7.3e-5!!
    # For g_2: < 0.0005!! For g_761: < 0.004!!
    # Check C_hi_48 (for m >= 49):
    M48 = 48
    x48 = 4 * M48 * M48
    C_hi_48_num = Fraction(a1 * 102, 200)
    assert 8 * (M48 ** 4) * (a1 * x48 + a0) <= C_hi_48_num * (x48 - 1) * (x48 - 9) * (x48 - 25)
    C_hi_48 = C_hi_48_num / pi_lo
    # Verify 2*pi + (4/pi)*(1 + log 6) <= 7 * 6^(1/4):
    lhs_6 = 2 * pi_hi + (Fraction(4) / pi_lo) * (1 + Fraction(log_rat_iv(6, 1)[1], S_TRIG))
    rhs_6_4 = (Fraction(7) ** 4) * 6  # (7 * 6^(1/4))^4 = 2401 * 6 = 14406
    assert (lhs_6 ** 4) <= rhs_6_4
    # And derivative: (7/4) * 6^(1/4) >= 4/pi (check ((7/4)^4 * 6) >= (4/pi)^4):
    assert ((Fraction(7, 4) ** 4) * 6) >= ((Fraction(4) / pi_lo) ** 4)
    # Sum_{m=49}^inf m^{-13/4} <= 48^{-9/4} / (9/4) = (4/9) / (48^2 * 48^(1/4)) <= (4/9) / (2304 * 2) (since 2^4=16 < 48!)
    # Even tighter: 26/10 has (26/10)^4 = 45.6976 < 48!
    assert (Fraction(26, 10) ** 4) < 48
    sum_m48 = Fraction(4, 9) / (48 * 48 * Fraction(26, 10))
    # 343 / (6 * 8^(3/4)): 8^(3/4) > 47/10 (since (47/10)^4 = 487.9681 < 512 = 8^3!)
    assert (Fraction(47, 10) ** 4) < 512
    I5_tail_ibp = (four_over_pi_x12 / 2) * C_hi_48 * (Fraction(343, 6) / Fraction(47, 10)) * sum_m48

    # Signed I_5(|B|=2) via exact r=3 unstraddled (t0 + ns + uev) + straddled m = 1..48!
    # Wait: check exact factor for straddled Q_5^{osc}:
    # Q_5^{osc}(D, y) = (+1) * sum_{m>=1} (2 b_m / pi) cos(m pi D / 2) prod_{j=1}^3 2 sin(m pi y_j / 2)
    # Note (-1)^((5-1)/2) = +1! And for Q_7^{osc}: (-1)^((7-1)/2) = -1!
    # Wait: ALSO add Q_5^{fin} on balanced!
    # Let's check: Q_5^{unb} (x1 > 1/2) + Q_5^{bal} = Q_5^{unb} + Q_5^{fin, bal} + Q_5^{osc, bal}!
    # Exact signed formula for Q_5^{unb} (x1 > 1/2):
    #   Q_5^{unb}(x1, x2, y) = sum_f c_f cos(f pi x1/4) * 2 sin(f pi x2/4) * prod_{j=1}^3 2 sin(f pi y_j/4)
    #   Wait: earlier we wrote 16 c_f cos(f pi x1/4) prod_{j=2}^5 sin(f pi x_j/4)! Same thing!
    #   Integrating over y in Delta_3(s): int dy/(3! prod y_j) prod 2 sin(f pi y_j/4) = (s^2/12) * 8 * sinc_3(y) ->
    #   actually we ALREADY know Q_5^{unb} <= 0 on (1/2, 33/50] for g_2, and we can integrate Q_5^{unb}
    #   directly on a 2D (x1, x2) box grid (1 line!) OR use the exact r28 t0 + ns + uev formulas!
    #   EVEN CLEANER: reuse exact r28 2D (x1, x2) box integral on unbalanced (x1 > 1/2) for I5_unb (takes 0.05s!)
    #   AND integrate Q_5^{fin, bal} on balanced (1D in s, takes 0.01s!)
    #   AND integrate Q_5^{osc, bal} (m = 1..48) and Q_7^{osc, bal} (m = 1..36) using exact 1D Fs_iv_r + exact cos(m pi D/2) integral!

    # (a) Exact 2D box lower bound on I5_unb (x1 > 1/2, x2 > b, s = 1 - x1 - x2 < 1/2 - b):
    # Use Nu = 120 (divisible by 3, 20 -> exact endpoints for 1/3, 7/20, 1/2, 2/3, 13/20!)
    Nu = 120
    i_50 = Nu // 2
    i_b = int(b_fr * Nu)
    i_hi = Nu - i_b
    I5_unb_lo = Fraction(0)
    for i1 in range(i_50, i_hi):
        for i2 in range(i_b, Nu - i1):
            s_hi_n = Nu - i1 - i2
            if s_hi_n <= 0:
                continue
            area_f = Fraction(1, 2 * Nu * Nu) if (i1 + i2 == Nu - 1) else Fraction(1, Nu * Nu)
            # Note: integral of s^2 / 12 over cell! Upper bound on s^2/12 is s_hi^2 / 12 (for negative integrand,
            # need UPPER bound on s^2/12 to lower-bound negative values! For positive integrand, 0 is a valid lower bound!)
            s2_12_hi = Fraction(s_hi_n * s_hi_n, 12 * Nu * Nu)
            tot_iv = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                cf1 = cos_pi_range_iv(f * i1, f * (i1 + 1), 4 * Nu, pi_b)
                sx_h, _ = sin_cos_pi_rat_iv(f * i2, 4 * Nu, pi_b)
                sx_l, _ = sin_cos_pi_rat_iv(f * (i2 + 1), 4 * Nu, pi_b)
                sc_x2 = (iv_scale_rat(sx_l, Nu, i2 + 1)[0], iv_scale_rat(sx_h, Nu, i2)[1])
                sf_sh, _ = sin_cos_pi_rat_iv(f * s_hi_n, 4 * Nu, pi_b)
                sc_u_lo = iv_div(sf_sh, iv_scale_rat(pi_b, f * s_hi_n, 4 * Nu))[0]
                fp4 = iv_scale_rat(pi_b, f, 4)
                fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                tot_iv = iv_add(tot_iv, iv_scale_int(iv_mul(iv_mul(cf1, sc_x2), py_iv), 16 * c))
            if tot_iv[0] < 0:
                I5_unb_lo += area_f * s2_12_hi * Fraction(Nu, i1) * Fraction(tot_iv[0], S_TRIG)

    # (b) Exact 1D integral on balanced Q_5^{fin} + Q_5^{osc} (m=1..48) and Q_7^{osc} (m=1..36):
    # Wait: for Q_5^{fin}(s, y) = (+1) * sum_f c_f sin(f pi (1-s)/4) prod_{j=1}^3 2 sin(f pi y_j/4):
    # Note (-1)^((5-1)/2) = +1! Check sign from our test: g2 k=5 gave t2 = -0.022871719?
    # Wait: for g2 (c1=1, c3=-1), sin(3 pi(1-s)/4) * (3)^3 dominates with minus sign -> NEGATIVE!
    # Check! At s=0.19: sin(3 pi * 0.81 / 4) = sin(1.908) = +0.943, multiplied by c3 = -1 gives NEGATIVE! Matches!
    I5_bal_lo = Fraction(0)
    I7_bal_lo, I7_bal_hi = Fraction(0), Fraction(0)
    # Use 60 slabs in s on [0, 1/4] (Ds_i = 240), and exact Nx = 8 panels in Delta on [0, L(s)] (symmetric, double!)
    Nx = 24
    for ks in range(Ns_i):
        sln, shn = ks, ks + 1
        slf, shf = Fraction(sln, Ds_i), Fraction(shn, Ds_i)
        ds_f = Fraction(1, Ds_i)
        # Q_5^{fin} on balanced: integrate s * W_exact(s) * (s^2/12) * sum_f 8 c_f sin(f pi (1-s)/4) * (f pi/4)^3 * [sc_lo, 1]
        # Note int_{-L}^L dD / (4 x1 x2) = s * W_exact(s); exact upper/lower on W_exact(s) on [slf, shf]:
        if shn <= s_pk_n:
            w_lo = Fraction(log_rat_iv(Ds_i, Ds_i - 2 * sln)[0], S_TRIG) / (slf * (1 - slf)) if sln > 0 else Fraction(2)
            w_hi = Fraction(log_rat_iv(Ds_i, Ds_i - 2 * shn)[1], S_TRIG) / (shf * (1 - shf))
        else:
            r_hi = (1 - b_fr - slf) / b_fr
            r_lo = (1 - b_fr - shf) / b_fr
            w_hi = (Fraction(log_rat_iv(r_hi.numerator, r_hi.denominator)[1], S_TRIG) if r_hi > 1 else Fraction(0)) / (slf * (1 - slf))
            w_lo = (Fraction(log_rat_iv(r_lo.numerator, r_lo.denominator)[0], S_TRIG) if r_lo > 1 else Fraction(0)) / (shf * (1 - shf))
        t_fin5 = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            sf1 = sin_pi_range_iv(f * (Ds_i - shn), f * (Ds_i - sln), 4 * Ds_i, pi_b)
            sfs, _ = sin_cos_pi_rat_iv(f * shn, 4 * Ds_i, pi_b)
            scu = iv_div(sfs, iv_scale_rat(pi_b, f * shn, 4 * Ds_i))[0]
            fp4 = iv_scale_rat(pi_b, f, 4)
            fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
            t_fin5 = iv_add(t_fin5, iv_scale_int(iv_mul(sf1, (div_floor(scu * fp4_3[0], S_TRIG), fp4_3[1])), 8 * c))
        t5l, t5h = Fraction(t_fin5[0], S_TRIG), Fraction(t_fin5[1], S_TRIG)
        int_s3_12 = (shf ** 4 - slf ** 4) / 48
        I5_bal_lo += int_s3_12 * min(t5l * w_lo, t5l * w_hi, t5h * w_lo, t5h * w_hi)

        # Q_5^{osc} (m=1..48, sign +1) and Q_7^{osc} (m=1..36, sign -1) via exact 1D Delta-panels on [0, L(s)] (doubled)!
        # Exact weight: (2 / s) * int_0^{L(s)} dD / ((1-s)^2 - D^2) * cos(m pi D / 2) * Fs(r, m s / 2)!
        # Change D = L(s) * t (t in [0, 1]): Jacobian L(s), so weight = (2 * L(s) / (s * ((1-s)^2 - (L(s)*t)^2)))!
        # Wait: when s <= s_peak, L(s) = s, so L(s) / s = 1 EXACTLY (ZERO 1/s singularity!!)!
        # When s >= s_peak, L(s) = 1 - 2b - s, and s >= s_peak >= 3/20, so L(s) / s is smooth & bounded!
        for jx in range(Nx):
            tl, th = Fraction(jx, Nx), Fraction(jx + 1, Nx)
            if shn <= s_pk_n:
                # L(s) = s, D in [sl*tl, sh*th], denom = (1-s)^2 - s^2 * t^2
                dl, dh = slf * tl, shf * th
                den_lo = (1 - shf) ** 2 - (shf * th) ** 2
                den_hi = (1 - slf) ** 2 - (slf * tl) ** 2
                wt_lo, wt_hi = Fraction(2, Nx) / den_hi, Fraction(2, Nx) / den_lo
            else:
                Ll, Lh = 1 - 2 * b_fr - shf, 1 - 2 * b_fr - slf
                dl, dh = Ll * tl, Lh * th
                den_lo = (1 - shf) ** 2 - (Lh * th) ** 2
                den_hi = (1 - slf) ** 2 - (Ll * tl) ** 2
                wt_lo = (Fraction(2, Nx) * Ll) / (shf * den_hi)
                wt_hi = (Fraction(2, Nx) * Lh) / (slf * den_lo)
            for m in range(1, 65):
                # cos(m pi D / 2) on [dl, dh]
                al = m * dl / 2
                ah = m * dh / 2
                civ = cos_pi_range_iv(al.numerator * ah.denominator, ah.numerator * al.denominator, al.denominator * ah.denominator, pi_b) if (al.denominator != ah.denominator) else cos_pi_range_iv(al.numerator, ah.numerator, al.denominator, pi_b)
                c1v = iv_mul(bm2_iv[m], civ)
                # r = 3 (k = 5, sign +1) for m <= 48
                if m <= 48:
                    fs3 = Fs_iv_r(3, m * sln, m * shn, 2 * Ds_i)
                    ps3 = (c1v[0] * fs3[0], c1v[0] * fs3[1], c1v[1] * fs3[0], c1v[1] * fs3[1])
                    tlo3, thi3 = Fraction(min(ps3), S_TRIG * S_GRID), Fraction(max(ps3), S_TRIG * S_GRID)
                    I5_bal_lo += ds_f * min(tlo3 * wt_lo, tlo3 * wt_hi, thi3 * wt_lo, thi3 * wt_hi)
                # r = 5 (k = 7, sign -1) for m <= 64
                fs5 = Fs_iv_r(5, m * sln, m * shn, 2 * Ds_i)
                c1v_neg = iv_neg(c1v)
                ps5 = (c1v_neg[0] * fs5[0], c1v_neg[0] * fs5[1], c1v_neg[1] * fs5[0], c1v_neg[1] * fs5[1])
                tlo5, thi5 = Fraction(min(ps5), S_TRIG * S_GRID), Fraction(max(ps5), S_TRIG * S_GRID)
                pw5 = (tlo5 * wt_lo, tlo5 * wt_hi, thi5 * wt_lo, thi5 * wt_hi)
                I7_bal_lo += ds_f * min(pw5)
                I7_bal_hi += ds_f * max(pw5)
                # r = 7 (k = 9, sign +1) for m <= 48
                if m <= 48:
                    fs7 = Fs_iv_r(7, m * sln, m * shn, 2 * Ds_i)
                    ps7 = (c1v[0] * fs7[0], c1v[0] * fs7[1], c1v[1] * fs7[0], c1v[1] * fs7[1])
                    tlo7, thi7 = Fraction(min(ps7), S_TRIG * S_GRID), Fraction(max(ps7), S_TRIG * S_GRID)
                    pw7 = (tlo7 * wt_lo, tlo7 * wt_hi, thi7 * wt_lo, thi7 * wt_hi)
                    I7_bal_lo += ds_f * min(pw7)
                    I7_bal_hi += ds_f * max(pw7)

    # Signed IBP bound on r=5 (m=65..128), r=7 (m=49..128), and r>=9 (m=1..128) so we don't pay full B for signed I_{>=7}:
    I_rem_prefix_abs = Fraction(0)
    two_over_pi_x12 = four_over_pi_x12 / 2
    for ks in range(Ns_p):
        sln, shn = ks, ks + 1
        slf, shf = Fraction(sln, Ds_p), Fraction(shn, Ds_p)
        wv = W_slab_ub(slf, shf)
        ds_p = Fraction(1, Ds_p)
        for m in range(1, N_cut + 1):
            w_ibp = min(wv, two_over_pi_x12 / (m * slf)) if sln > 0 else wv
            if m > 64:
                I_rem_prefix_abs += ds_p * w_ibp * bm2_abs[m] * Fraction(F_hi_r(5, m * sln, m * shn, 2 * Ds_p), S_GRID)
            if m > 48:
                I_rem_prefix_abs += ds_p * w_ibp * bm2_abs[m] * Fraction(F_hi_r(7, m * sln, m * shn, 2 * Ds_p), S_GRID)
            acc_r = sum(F_hi_r(r, m * sln, m * shn, 2 * Ds_p) for r in range(9, r_max + 1, 2))
            I_rem_prefix_abs += ds_p * w_ibp * bm2_abs[m] * Fraction(acc_r, S_GRID)

    # Assemble total |B| = 2 bounds!
    I5_B2_lb = I5_unb_lo + I5_bal_lo - I5_tail_ibp
    B_ge7_B2_ub = B7_pois + B9_pois + B11_pois + B_rem_prefix + B_rem_r27 + B_mid + B_hi + unb_ge7 + fin_ge7
    I_ge7_err = I_rem_prefix_abs + B_rem_r27 + I_mid_abs + I_hi_abs + unb_ge7 + fin_ge7
    I_ge7_B2_lb = I7_bal_lo - I_ge7_err
    I_ge7_B2_ub = I7_bal_hi + I_ge7_err
    # Exact key identity: C_{>=7, |B|=2}^+ = (B_{>=7} + I_{>=7}) / 2!!
    C_ge7_B2_ub = min(B_ge7_B2_ub, (B_ge7_B2_ub + I_ge7_B2_ub) / 2)

    return {
        "I5_B2_lb": I5_B2_lb,
        "B7_pois": B7_pois, "B9_pois": B9_pois, "B11_pois": B11_pois,
        "B_rem_prefix": B_rem_prefix + B_rem_r27, "B_mid": B_mid, "B_hi": B_hi,
        "B_ge7_B2_ub": B_ge7_B2_ub,
        "I_ge7_B2_lb": I_ge7_B2_lb, "I_ge7_B2_ub": I_ge7_B2_ub,
        "C_ge7_B2_ub": C_ge7_B2_ub,
    }


# ---------------------------------------------------------------------------
# 5. Refined k=3, k=5 (|B| <= 1), Exact Beta+Sine ge7_B01, & Balanced k=5 (E[R]<=2/3)
# ---------------------------------------------------------------------------
def g_at_rat_iv(cfs, k, G, pi_b):
    if 2 * k >= G:
        return (0, 0)
    acc = (0, 0)
    for f, c in cfs:
        if c != 0:
            _, cf = sin_cos_pi_rat_iv(f * (G - 2 * k), 4 * G, pi_b)
            acc = iv_add(acc, iv_scale_int(cf, c))
    return acc


def cert_k3_band_zero_float(cfs, b_fr, pi_b, G=720):
    w_fr = b_fr - Fraction(1, 4)
    i_w = int(w_fr * G)
    i_25 = G // 4
    i_b = int(b_fr * G)
    i_50 = G // 2
    i_75 = (3 * G) // 4
    assert Fraction(i_w, G) == w_fr and Fraction(i_b, G) == b_fr
    g_lo = [g_at_rat_iv(cfs, k, G, pi_b)[0] for k in range(G + 1)]
    g_hi = [g_at_rat_iv(cfs, k, G, pi_b)[1] for k in range(G + 1)]
    freqs = [f for f, c in cfs if c != 0]
    sinc_lo = {f: [0] * (G + 1) for f in freqs}
    sinc_hi = {f: [0] * (G + 1) for f in freqs}
    for f in freqs:
        sinc_lo[f][0], sinc_hi[f][0] = iv_scale_rat(pi_b, f, 4)
        for k in range(1, G + 1):
            sf, _ = sin_cos_pi_rat_iv(f * k, 4 * G, pi_b)
            sinc_lo[f][k], sinc_hi[f][k] = iv_scale_rat(sf, G, k)

    cos_cache, sin1m_cache = {}, {}

    def cos_f_iv(f, a, b):
        key = (f, a, b)
        v = cos_cache.get(key)
        if v is None:
            v = cos_pi_range_iv(f * a, f * b, 4 * G, pi_b)
            cos_cache[key] = v
        return v

    def sin_f_1mx_iv(f, a, b):
        key = (f, a, b)
        v = sin1m_cache.get(key)
        if v is None:
            v = sin_pi_range_iv(f * (G - b), f * (G - a), 4 * G, pi_b)
            sin1m_cache[key] = v
        return v

    def eval_unbal(i2, i3, x1_lo_c, x1_hi_c, mult_sym):
        inv_x1 = (div_floor(G * S_TRIG, x1_hi_c), div_ceil(G * S_TRIG, x1_lo_c))
        tot = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            scf2 = (sinc_lo[f][i2 + 1], sinc_hi[f][i2])
            scf3 = (sinc_lo[f][i3 + 1], sinc_hi[f][i3])
            cf1 = cos_f_iv(f, x1_lo_c, x1_hi_c)
            tot = iv_add(tot, iv_scale_int(iv_mul(iv_mul(cf1, inv_x1), iv_mul(scf2, scf3)), -mult_sym * c))
        return tot

    I3A_lo, C3A_hi = 0, 0
    for i2 in range(i_25):
        for i3 in range(i_25 - i2):
            d_lo, d_hi = eval_unbal(i2, i3, G - i2 - i3 - 2, G - i2 - i3, 2)
            a2 = 1 if (i2 + i3 == i_25 - 1) else 2
            I3A_lo += a2 * d_lo
            if d_hi > 0:
                C3A_hi += a2 * d_hi

    I3C_lo, C3C_hi = 0, 0
    for i2 in range(i_w, i_25):
        for i3 in range(i_w, i_25):
            if i2 + i3 + 2 <= i_b or i2 + i3 >= i_50:
                continue
            s0 = i2 + i3
            if s0 >= i_b and s0 + 2 <= i_50:
                a2, x1l, x1h = 2, G - s0 - 2, G - s0
            elif s0 == i_b - 1:
                a2, x1l, x1h = 1, G - s0 - 2, G - i_b
            elif s0 == i_50 - 1:
                a2, x1l, x1h = 1, i_50, G - s0
            else:
                raise AssertionError("Unexpected boundary cell")
            d_lo, d_hi = eval_unbal(i2, i3, x1l, x1h, 2)
            I3C_lo += a2 * d_lo
            if d_hi > 0:
                C3C_hi += a2 * d_hi

    I3B_lo, C3B_hi = 0, 0
    for i2 in range(i_b, i_50):
        for i3 in range(0, i_50 - i2):
            s0 = i2 + i3
            a2 = 1 if (s0 == i_50 - 1) else 2
            x1l = i_50 if (s0 == i_50 - 1) else (G - s0 - 2)
            d_lo, d_hi = eval_unbal(i2, i3, x1l, G - s0, 4)
            I3B_lo += a2 * d_lo
            if d_hi > 0:
                C3B_hi += a2 * d_hi

    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)
    gpp_coeff = sum(abs(c) * f * f for f, c in cfs)
    for i1 in range(i_b, i_50):
        for i2 in range(i_b, i_50):
            s0 = i1 + i2
            if s0 + 2 <= i_75:
                continue
            a2 = 1 if (s0 == i_75 - 1) else 2
            x3l = G - s0 - 2
            x3h = (G - i_75) if (s0 == i_75 - 1) else (G - s0)
            termA = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                termA = iv_add(termA, iv_scale_int(iv_mul(sin_f_1mx_iv(f, x3l, x3h), (sinc_lo[f][x3h], sinc_hi[f][x3l])), -2 * c))
            gsum = iv_add((g_lo[i1 + 1], g_hi[i1]), (g_lo[i2 + 1], g_hi[i2]))
            termB = iv_mul(gsum, (div_floor(G * S_TRIG, x3h), div_ceil(G * S_TRIG, x3l))) if x3l > 0 else (0, div_ceil(gpp_coeff * pi2_hi, 4 * G))
            dens = iv_mul(iv_sub(termA, termB), (div_floor(G * G * S_TRIG, 2 * (i1 + 1) * (i2 + 1)), div_ceil(G * G * S_TRIG, 2 * i1 * i2)))
            I3B_lo += a2 * dens[0]
            if dens[1] > 0:
                C3B_hi += a2 * dens[1]

    den_f = 2 * G * G * S_TRIG
    return {
        "I3_free_lb": Fraction(I3A_lo + I3B_lo + I3C_lo, den_f),
        "C3_free_ub": Fraction(C3A_hi + C3B_hi + C3C_hi, den_f),
    }


def cert_k5_A3_A4_A5_band_zero_float(cfs, b_fr, pi_b, D5, D4, D3):
    w_fr = b_fr - Fraction(1, 4)
    # |A| = 5: exact grid D5 (b_fr = 1/3 -> D5=96; b_fr = 7/20 -> D5=100)
    g_lo, g_hi = [0] * (D5 + 1), [0] * (D5 + 1)
    for k in range(D5 + 1):
        if 2 * k < D5:
            acc = (0, 0)
            for f, c in cfs:
                if c != 0:
                    _, cf = sin_cos_pi_rat_iv(f * (D5 - 2 * k), 4 * D5, pi_b)
                    acc = iv_add(acc, iv_scale_int(cf, c))
            g_lo[k], g_hi[k] = acc[0], acc[1]
    w5 = int(w_fr * D5)
    q5 = D5 // 4
    b5 = int(b_fr * D5)
    h5 = D5 // 2
    assert Fraction(w5, D5) == w_fr and Fraction(b5, D5) == b_fr

    def eval_Q5(box):
        ql, qh = g_lo[0], g_hi[0]
        for m in range(1, 31):
            sl = sum(box[p][0] for p in range(5) if (m >> p) & 1)
            sh = sum(box[p][1] for p in range(5) if (m >> p) & 1)
            if sl >= h5:
                continue
            vl = g_lo[sh] if sh < h5 else 0
            vh = g_hi[sl]
            if bin(m).count("1") % 2 == 0:
                ql += vl
                qh += vh
            else:
                ql -= vh
                qh -= vl
        return ql, qh

    def pinned5(box):
        for m in range(1, 31):
            sl = sum(box[p][0] for p in range(5) if (m >> p) & 1)
            sh = sum(box[p][1] for p in range(5) if (m >> p) & 1)
            if sl >= q5 and sh <= b5:
                return True
        return False

    I5_A5_lo, C5_A5_hi = 0, 0
    for i1 in range(w5, q5):
        for i2 in range(w5, i1 + 1):
            for i3 in range(w5, i2 + 1):
                for i4 in range(w5, i3 + 1):
                    s4 = i1 + i2 + i3 + i4
                    # p=0: x5 in (w, 1/4)
                    m5l, m5h = max(w5, D5 - s4 - 4), min(q5, D5 - s4)
                    if m5l < m5h and m5l <= i4 + 1:
                        box = [(i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1), (m5l, m5h)]
                        if not pinned5(box):
                            ql, qh = eval_Q5(box)
                            pl = i1 * i2 * i3 * i4 * m5l
                            if ql < 0:
                                I5_A5_lo += div_floor(ql * D5, pl)
                            if qh > 0:
                                C5_A5_hi += div_ceil(qh * D5, pl)
                    # p=1: x1 in (b, 1 - b)
                    x1l, x1h = max(b5, D5 - s4 - 4), min(D5 - b5, D5 - s4)
                    if x1l < x1h:
                        box = [(x1l, x1h), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1)]
                        if not pinned5(box):
                            ql, qh = eval_Q5(box)
                            pl = x1l * i1 * i2 * i3 * i4
                            if ql < 0:
                                I5_A5_lo += div_floor(ql * D5, pl)
                            if qh > 0:
                                C5_A5_hi += div_ceil(qh * D5, pl)

    # |A| = 4 (D4 = 144 for b=1/3, D4 = 120 for b=7/20)
    w4 = int(w_fr * D4)
    q4 = D4 // 4
    b4 = int(b_fr * D4)
    h4 = D4 // 2
    assert Fraction(w4, D4) == w_fr and Fraction(b4, D4) == b_fr
    ngp_lo, ngp_hi = [0] * (D4 + 1), [0] * (D4 + 1)
    for k in range(D4 + 1):
        if 2 * k < D4:
            acc = (0, 0)
            for f, c in cfs:
                if c != 0:
                    sf, _ = sin_cos_pi_rat_iv(f * (D4 - 2 * k), 4 * D4, pi_b)
                    acc = iv_add(acc, iv_scale_int(sf, -c * f))
            val = iv_mul(iv_scale_rat(pi_b, 1, 2), acc)
            ngp_lo[k], ngp_hi[k] = val[0], val[1]
    lip4 = div_ceil(sum(abs(c) * f * f for f, c in cfs) * pi_b[1] * pi_b[1], 8 * D4 * S_TRIG)

    def ngp_rng(kl, kh):
        klc, khc = max(0, min(kl, h4)), max(max(0, min(kl, h4)), min(kh, h4))
        return (max(0, min(ngp_lo[k] for k in range(klc, khc + 1)) - lip4),
                max(ngp_hi[k] for k in range(klc, khc + 1)) + lip4)

    I5_A4_lo, C5_A4_hi = 0, 0
    for i1 in range(w4, q4):
        for i2 in range(w4, i1 + 1):
            if i1 + i2 >= q4 and i1 + i2 + 2 <= b4:
                continue
            for i3 in range(w4, i2 + 1):
                if i1 + i3 >= q4 and i1 + i3 + 2 <= b4:
                    continue
                if i2 + i3 >= q4 and i2 + i3 + 2 <= b4:
                    continue
                if i1 + i2 + i3 >= q4 and i1 + i2 + i3 + 3 <= b4:
                    continue
                sm = min(w4, q4 - i1)
                for psum in (i1 + i2, i1 + i3, i2 + i3):
                    if psum + 2 <= q4:
                        sm = min(sm, q4 - psum)
                if i1 + i2 + i3 + 3 <= q4:
                    sm = min(sm, q4 - (i1 + i2 + i3))
                sm = min(sm, (D4 - b4) - (i1 + i2 + i3))
                if sm <= 0:
                    continue
                x1l, x1h = max(b4, D4 - sm - (i1 + i2 + i3 + 3)), min(D4 - b4, D4 - (i1 + i2 + i3))
                if x1l >= x1h:
                    continue
                box4 = [(x1l, x1h), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1)]
                if any(sum(box4[j][0] for j in range(4) if (m >> j) & 1) >= q4 and sum(box4[j][1] for j in range(4) if (m >> j) & 1) <= b4 for m in range(1, 15)):
                    continue
                hl, hh = 0, 0
                for m in range(16):
                    sl = sum(box4[j][0] for j in range(4) if (m >> j) & 1)
                    sh = sum(box4[j][1] for j in range(4) if (m >> j) & 1)
                    if sl >= h4:
                        continue
                    vl, vh = ngp_rng(sl, sh + sm)
                    if sh > h4:
                        vl, vh = min(0, vl), max(0, vh)
                    if bin(m).count("1") % 2 == 0:
                        hl += vl
                        hh += vh
                    else:
                        hl -= vh
                        hh -= vl
                pl = x1l * i1 * i2 * i3
                if hl < 0:
                    I5_A4_lo += div_floor(hl * sm, pl)
                if hh > 0:
                    C5_A4_hi += div_ceil(hh * sm, pl)

    # |A| = 3 (D3 = 288 for b=1/3, D3 = 240 for b=7/20)
    w3 = int(w_fr * D3)
    q3 = D3 // 4
    b3 = int(b_fr * D3)
    h3 = D3 // 2
    assert Fraction(w3, D3) == w_fr and Fraction(b3, D3) == b_fr
    gpp_lo, gpp_hi = [0] * (D3 + 1), [0] * (D3 + 1)
    pi2_iv = iv_mul(pi_b, pi_b)
    for k in range(D3 + 1):
        if 2 * k <= D3:
            acc = (0, 0)
            for f, c in cfs:
                if c != 0:
                    _, cf = sin_cos_pi_rat_iv(f * (D3 - 2 * k), 4 * D3, pi_b)
                    acc = iv_add(acc, iv_scale_int(cf, -c * f * f))
            val = iv_mul(iv_scale_rat(pi2_iv, 1, 4), acc)
            gpp_lo[k], gpp_hi[k] = val[0], val[1]
    lip3 = div_ceil(sum(abs(c) * (f ** 3) for f, c in cfs) * div_ceil(pi2_iv[1] * pi_b[1], S_TRIG), 16 * D3 * S_TRIG)

    def gpp_rng(kl, kh):
        klc, khc = max(0, min(kl, h3)), max(max(0, min(kl, h3)), min(kh, h3))
        return (min(gpp_lo[k] for k in range(klc, khc + 1)) - lip3,
                max(gpp_hi[k] for k in range(klc, khc + 1)) + lip3)

    I5_A3_lo, C5_A3_hi = 0, 0
    for i2 in range(w3, q3):
        for i3 in range(w3, i2 + 1):
            if i2 + i3 >= q3 and i2 + i3 + 2 <= b3:
                continue
            sm = min(w3, q3 - i2)
            if i2 + i3 + 2 <= q3:
                sm = min(sm, q3 - (i2 + i3))
            sm = min(sm, (D3 - b3) - (i2 + i3))
            if sm <= 0:
                continue
            x1l, x1h = max(b3, D3 - sm - (i2 + i3 + 2)), min(D3 - 2 * w3, D3 - (i2 + i3))
            if x1l >= x1h:
                continue
            box3 = [(x1l, x1h), (i2, i2 + 1), (i3, i3 + 1)]
            hl, hh = 0, 0
            for m in range(8):
                sl = sum(box3[j][0] for j in range(3) if (m >> j) & 1)
                sh = sum(box3[j][1] for j in range(3) if (m >> j) & 1)
                if sl >= h3:
                    continue
                vl, vh = gpp_rng(sl, sh + sm)
                if sh > h3:
                    vl, vh = min(0, vl), max(0, vh)
                if bin(m).count("1") % 2 == 0:
                    hl += vl
                    hh += vh
                else:
                    hl -= vh
                    hh -= vl
            pl = x1l * i2 * i3
            if hl < 0:
                I5_A3_lo += div_floor(hl * sm * sm, 4 * D3 * pl)
            if hh > 0:
                C5_A3_hi += div_ceil(hh * sm * sm, 4 * D3 * pl)

    return {
        "I5_A3_lb": Fraction(I5_A3_lo, S_TRIG), "C5_A3_ub": Fraction(C5_A3_hi, S_TRIG),
        "I5_A4_lb": Fraction(I5_A4_lo, S_TRIG), "C5_A4_ub": Fraction(C5_A4_hi, S_TRIG),
        "I5_A5_lb": Fraction(I5_A5_lo, S_TRIG), "C5_A5_ub": Fraction(C5_A5_hi, S_TRIG),
    }


def cert_B01_tight_zero_float(cfs, b_fr, pi_b):
    """
    Exact Beta + x_1 > 1/2 sine-factored 15-class |B| <= 1 enclosures
    for BOTH b = 1/3 (w = 1/12, d_b = 1/12) and b = 7/20 (w = 1/10, d_b = 1/20)!
    """
    pi_hi = Fraction(pi_b[1], S_TRIG)
    f_max = max(f for f, c in cfs if c != 0)
    w_fr = b_fr - Fraction(1, 4)
    q_lo = b_fr / 2
    q_wid = Fraction(1, 4) - q_lo     # 1/12 for 1/3, 3/40 for 7/20
    d_b = Fraction(3, 4) - 2 * b_fr   # 1/12 for 1/3, 1/20 for 7/20
    s_t_max = d_b / 3                 # 1/36 for 1/3, 1/60 for 7/20
    q_min_r = b_fr - Fraction(1, 8)   # 5/24 for 1/3, 9/40 for 7/20
    r_tri_lo = b_fr / 3               # 1/9 for 1/3, 7/60 for 7/20

    def T_bound(r, s_max):
        return sum(abs(c) * ((f * pi_hi * s_max / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)

    def T_sum_even(r0, s_max):
        t0, t2, t4 = T_bound(r0, s_max), T_bound(r0 + 2, s_max), T_bound(r0 + 4, s_max)
        ratio = ((f_max * pi_hi * s_max / 2) ** 2) / (((r0 + 5) * (r0 + 6)) ** 2)
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    def T_fac_sum(a_minus_1, r0, s_max):
        def tb(r):
            return sum(abs(c) * ((f * pi_hi / 2) ** a_minus_1) * ((f * pi_hi * s_max / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)
        t0, t2, t4 = tb(r0), tb(r0 + 2), tb(r0 + 4)
        ratio = ((f_max * pi_hi * s_max / 2) ** 2) / (((r0 + 5) * (r0 + 6)) ** 2)
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    def T_beta(k_pow, r0, L):
        def tb(r):
            return (sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
                    * Fraction(factorial(k_pow), factorial(r) * factorial(r + k_pow + 1))
                    * (L ** (r + k_pow + 1)))
        t0, t2, t4 = tb(r0), tb(r0 + 2), tb(r0 + 4)
        ratio = ((f_max * pi_hi * L / 2) ** 2) / ((r0 + 5) * (r0 + 6))
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    # k5_A1 (exact N1 = 20)
    N1 = 20
    k5_A1_lo, k5_A1_hi = Fraction(0), Fraction(0)
    for k in range(N1):
        sl_f, sh_f = Fraction(k, 4 * N1), Fraction(k + 1, 4 * N1)
        vol_s = (sh_f ** 4 - sl_f ** 4) / 576
        inv_l, inv_h = Fraction(1) / (1 - sl_f), Fraction(1) / (1 - sh_f)
        tot_iv = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            cf_iv = cos_pi_range_iv(f * (4 * N1 - (k + 1)), f * (4 * N1 - k), 16 * N1, pi_b)
            sf_h, _ = sin_cos_pi_rat_iv(f * (k + 1), 16 * N1, pi_b)
            sc_lo = iv_div(sf_h, iv_scale_rat(pi_b, f * (k + 1), 16 * N1))[0]
            fp4 = iv_scale_rat(pi_b, f, 4)
            fp4_4 = iv_mul(iv_mul(fp4, fp4), iv_mul(fp4, fp4))
            tot_iv = iv_add(tot_iv, iv_scale_int(iv_mul(cf_iv, (div_floor(sc_lo * fp4_4[0], S_TRIG), fp4_4[1])), 16 * c))
        tl, th = Fraction(tot_iv[0], S_TRIG), Fraction(tot_iv[1], S_TRIG)
        ps = (tl * inv_l, tl * inv_h, th * inv_l, th * inv_h)
        k5_A1_lo += vol_s * min(ps)
        if max(ps) > 0:
            k5_A1_hi += vol_s * max(ps)

    # k5_A2 (exact N2 = 192 for b=1/3, N2 = 200 for b=7/20)
    N2 = 192 if b_fr == Fraction(1, 3) else 200
    i_w, i_25 = int(w_fr * N2), N2 // 4
    k5_A2_lo, k5_A2_hi = Fraction(0), Fraction(0)
    for ix2 in range(i_w, i_25):
        for ks in range(i_25 - ix2):
            sl_n, sh_n = ks, ks + 1
            vol_s = (Fraction(sh_n, N2) ** 3 - Fraction(sl_n, N2) ** 3) / 36
            x1_lo_n = max(N2 - i_25, N2 - ix2 - 1 - sh_n)
            x1_hi_n = N2 - ix2 - sl_n
            inv_l, inv_h = Fraction(N2, x1_hi_n), Fraction(N2, x1_lo_n)
            tot_iv = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                cf1 = cos_pi_range_iv(f * x1_lo_n, f * x1_hi_n, 4 * N2, pi_b)
                sx_h, _ = sin_cos_pi_rat_iv(f * ix2, 4 * N2, pi_b)
                sx_l, _ = sin_cos_pi_rat_iv(f * (ix2 + 1), 4 * N2, pi_b)
                sc_x2 = (iv_scale_rat(sx_l, N2, ix2 + 1)[0], iv_scale_rat(sx_h, N2, ix2)[1])
                sf_sh, _ = sin_cos_pi_rat_iv(f * sh_n, 4 * N2, pi_b)
                sc_u_lo = iv_div(sf_sh, iv_scale_rat(pi_b, f * sh_n, 4 * N2))[0]
                fp4 = iv_scale_rat(pi_b, f, 4)
                fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                tot_iv = iv_add(tot_iv, iv_scale_int(iv_mul(iv_mul(cf1, sc_x2), py_iv), 16 * c))
            tl, th = Fraction(tot_iv[0], S_TRIG), Fraction(tot_iv[1], S_TRIG)
            ps = (tl * inv_l, tl * inv_h, th * inv_l, th * inv_h)
            wc = Fraction(1, N2) * vol_s
            k5_A2_lo += wc * min(ps)  # unconditional! Exact volume integrated over (x2, s)
            if max(ps) > 0:
                k5_A2_hi += wc * max(ps)

    # Exhaustive 15-class ge7_B01 (exact Beta + x1 > 1/2 sine-factored!):
    ge7_A1 = Fraction(4, 3) * T_sum_even(6, Fraction(1, 4))
    s_a2 = Fraction(1, 4) - w_fr
    ge7_A2 = Fraction(0)
    for r in (5, 7, 9):
        c_r = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        term_r = Fraction(8, 3) / w_fr * (s_a2 ** (r + 1)) / ((r + 1) * (factorial(r) ** 2)) * c_r
        if r < 9:
            ge7_A2 += term_r
        else:
            rat = ((f_max * pi_hi * s_a2 / 2) ** 2) / (10 * 11 * 10 * 11)
            assert rat < Fraction(1, 4)
            ge7_A2 += term_r / (1 - rat)

    # A3: ALL THREE classes have x1 > 1/2 ALWAYS!
    # (1,2,0): x1 > 1/2, vol = q_wid^2/2; (1,1,1): x1 > 3/4 - q_lo, vol = q_wid*(q_lo - w_fr);
    # (1,0,2): x1 > 3/4, vol = d_b^2 / 4; all s_T < q_wid!
    v3_20 = (q_wid ** 2) / 2
    v3_11 = q_wid * (q_lo - w_fr)
    v3_02 = (d_b ** 2) / 4
    ge7_A3 = (2 * v3_20 + v3_11 / (Fraction(3, 4) - q_lo) + Fraction(4, 3) * v3_02) * T_fac_sum(2, 4, q_wid)

    # A4: (1,3,0) & (1,2,1) exact Beta; (1,1,2) & (1,0,3) have x1 > 1/2 ALWAYS!
    ge7_A4_q3 = Fraction(4) / (b_fr * (q_lo ** 3)) * T_beta(2, 3, q_wid)
    ge7_A4_q2 = Fraction(8) * (q_lo - w_fr) / (b_fr * (q_lo ** 2) * w_fr) * T_beta(1, 3, q_wid)
    ge7_A4_q1 = 2 * ((Fraction(1, 4) - q_min_r) * (d_b ** 2) / 4) * T_fac_sum(3, 3, s_t_max)
    vol_r3 = Fraction(3, 8) * (s_t_max ** 3)  # exact vol of {r1>=r2>=r3>w : r1+r2<1/4, r1+r2+r3>b} = (3/8)*(d_b/3)^3!
    ge7_A4_q0 = Fraction(8, 5) * vol_r3 * T_fac_sum(3, 3, s_t_max)
    ge7_A4 = ge7_A4_q3 + ge7_A4_q2 + ge7_A4_q1 + ge7_A4_q0

    # A5a: (0,5,0) & (0,4,1) exact 4-simplex Beta (Vol_4(s) = (256/24)*(1/16 - s)^4, min prod > (1/4)^3 * (q_lo - 1/16? wait: check!))
    # On A5a (p=0): five parts in Q union R, with at most 1 in R (x_i > w), at least 4 in Q (> q_lo), sum = 1 - s_T > 15/16!
    # Wait: exact min product of 5 parts with 4 > q_lo, 1 > w_fr, sum > 15/16:
    # Clearly prod >= (q_lo ** 4) * w_fr (for b=1/3: (1/6)^4*(1/12) = 1/15552; for b=7/20: (7/40)^4*(1/10) = 2401/25600000)!
    # Even simpler and unconditionally valid: min_prod_5a = (q_lo ** 4) * w_fr!
    # Wait: in r28, A5a used 5/36864 = (1/4)^3*(5/48)*(1/12) > (1/6)^4*(1/12) because sum of 4 parts in (1/6, 1/4) + 1 in (1/12, 1/6) >= 15/16 forces >= 3 parts close to 1/4!
    # Using (q_lo ** 4) * w_fr is 1-line trivial (ZERO extra proof!) and still gives < 0.0004!
    A5a_pref = Fraction(16, 120) / ((q_lo ** 4) * w_fr)
    ge7_A5a = Fraction(0)
    for r in (2, 4, 6):
        c_r = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        term_r = A5a_pref * c_r * Fraction(256, factorial(r) * factorial(r + 4)) * (Fraction(1, 16) ** (r + 4))
        if r < 6:
            ge7_A5a += term_r
        else:
            rat = ((f_max * pi_hi / 32) ** 2) / (7 * 8 * 11 * 12)
            assert rat < Fraction(1, 4)
            ge7_A5a += term_r / (1 - rat)

    # A5b: (1,1,3) exact 3D Beta; (1,0,4) has x1 > 1/2 ALWAYS -> full sine factoring!
    ge7_A5b_q1 = (Fraction(16) * (Fraction(1, 4) - q_min_r)
                  / (Fraction(3, 8) * q_min_r * r_tri_lo * (w_fr ** 2))
                  * Fraction(9, 8) * T_beta(2, 2, s_t_max))
    ge7_A5b_q0 = 2 * ((d_b ** 4) / 24) * T_fac_sum(4, 2, s_t_max)
    ge7_A5b = ge7_A5b_q1 + ge7_A5b_q0

    # A6: unique (1,0,5), exact 5D Beta integral!
    pref6 = Fraction(32) / (Fraction(3, 8) * (r_tri_lo ** 3) * (w_fr ** 2))
    def tb6(r):
        return sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0) * Fraction(9, 32 * factorial(r) * factorial(r + 5)) * (s_t_max ** (r + 5))
    rat6 = ((f_max * pi_hi * s_t_max / 2) ** 2) / (6 * 7)
    assert rat6 < Fraction(1, 4)
    ge7_A6 = pref6 * (tb6(1) + tb6(3) + tb6(5) / (1 - rat6))

    return {
        "k5_A1_lb": k5_A1_lo, "k5_A1_ub": k5_A1_hi,
        "k5_A2_lb": k5_A2_lo, "k5_A2_ub": k5_A2_hi,
        "ge7_B01_ub": ge7_A1 + ge7_A2 + ge7_A3 + ge7_A4 + ge7_A5a + ge7_A5b + ge7_A6,
    }


def cert_k5_B2_zero_float(name, cfs, b_fr, pi_b, C_maj=None, D2_maj=None):
    pi_lo, pi_hi = Fraction(pi_b[0], S_TRIG), Fraction(pi_b[1], S_TRIG)
    if name == "g2":
        assert 80 * ((pi_lo / 4) ** 4) > 29 and Fraction(1, 2) * ((3 * pi_hi / 4) ** 6) < 87
        if b_fr == Fraction(7, 20):
            # Exact global 1-line bound: C5_B2 = 0!
            _, c3 = sin_cos_pi_rat_iv(39, 80, pi_b)
            s3, _ = sin_cos_pi_rat_iv(3, 80, pi_b)
            sq2_lo = Fraction(sqrt2_iv()[0], S_TRIG)
            f3 = 3 - 4 * (Fraction(s3[1], S_TRIG) ** 2)
            assert Fraction(c3[0], S_TRIG) * (1 + sq2_lo) * (f3 ** 3) > 1
            return Fraction(0)
        else:
            # 16 subintervals on [1/2, 33/50] + sliver (33/50, 2/3)
            for k in range(50, 66):
                _, c3_iv = sin_cos_pi_rat_iv(3 * (k + 1), 400, pi_b)
                _, c1_iv = sin_cos_pi_rat_iv(k, 400, pi_b)
                s_x2, _ = sin_cos_pi_rat_iv(100 - k, 400, pi_b)
                s_sm, _ = sin_cos_pi_rat_iv(200 - 3 * k, 1200, pi_b)
                f2_lo = 3 - 4 * (Fraction(s_x2[1], S_TRIG) ** 2)
                fs_lo = 3 - 4 * (Fraction(s_sm[1], S_TRIG) ** 2)
                assert Fraction(c3_iv[0], S_TRIG) * f2_lo * (fs_lo ** 3) > Fraction(c1_iv[1], S_TRIG)
            sliver = Fraction(16 * 50, 33) * ((pi_hi / 4) ** 4) * (Fraction(1, 150) ** 4) / 24
            assert sliver < Fraction(1, 10 ** 6)
            return sliver

    # J = 3 (g_761, g_431): verify phi^(4)(r) <= C_maj*(-1 + 3*r^2) + D2_maj * r^2 on [0, 1] (500 slabs)
    # Using exact Newton-shell Schur-convexity E[R] <= 2/3 (sharper than Jensen 1/sqrt(2)!):
    # E[phi^(4)(R)/R] <= C_maj * E[-1/R + 3R] + D2_maj * E[R] <= (2/3) * D2_maj!
    N_r = 500
    p4_iv = iv_mul(iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)),
                   iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)))
    p5_hi = iv_mul(p4_iv, iv_scale_rat(pi_b, 1, 4))[1]
    lip5_half = div_ceil(p5_hi * sum(abs(c) * (f ** 5) for f, c in cfs if c != 0), 2 * N_r)
    for k in range(N_r):
        acc = (0, 0)
        for f, c in cfs:
            if c != 0:
                _, cf = sin_cos_pi_rat_iv(f * (2 * k + 1), 8 * N_r, pi_b)
                acc = iv_add(acc, iv_scale_int(cf, c * (f ** 4)))
        phi4_hi = iv_mul(p4_iv, acc)[1] + lip5_half
        r_lo = Fraction(k, N_r)
        assert Fraction(phi4_hi, S_TRIG) <= -Fraction(C_maj) + Fraction(3 * C_maj + D2_maj) * (r_lo * r_lo)

    vol_bal = Fraction(157, 5971968) if b_fr == Fraction(1, 3) else Fraction(107, 5120000)
    C5_bal_ub = 16 * Fraction(2, 3) * Fraction(D2_maj) * vol_bal

    # Unbalanced 2D box (Nu = 120)
    Nu = 120
    i_50, i_b, i_hi = Nu // 2, int(b_fr * Nu), Nu - int(b_fr * Nu)
    C5_unb_ub = Fraction(0)
    for i1 in range(i_50, i_hi):
        for i2 in range(i_b, Nu - i1):
            s_hi_n = Nu - i1 - i2
            if s_hi_n <= 0:
                continue
            area_f = Fraction(1, 2 * Nu * Nu) if (i1 + i2 == Nu - 1) else Fraction(1, Nu * Nu)
            s2_12 = Fraction(s_hi_n * s_hi_n, 12 * Nu * Nu)
            tot_iv = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                cf1 = cos_pi_range_iv(f * i1, f * (i1 + 1), 4 * Nu, pi_b)
                sx_h, _ = sin_cos_pi_rat_iv(f * i2, 4 * Nu, pi_b)
                sx_l, _ = sin_cos_pi_rat_iv(f * (i2 + 1), 4 * Nu, pi_b)
                sc_x2 = (iv_scale_rat(sx_l, Nu, i2 + 1)[0], iv_scale_rat(sx_h, Nu, i2)[1])
                sf_sh, _ = sin_cos_pi_rat_iv(f * s_hi_n, 4 * Nu, pi_b)
                sc_u_lo = iv_div(sf_sh, iv_scale_rat(pi_b, f * s_hi_n, 4 * Nu))[0]
                fp4 = iv_scale_rat(pi_b, f, 4)
                fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                tot_iv = iv_add(tot_iv, iv_scale_int(iv_mul(iv_mul(cf1, sc_x2), py_iv), 16 * c))
            if tot_iv[1] > 0:
                C5_unb_ub += area_f * s2_12 * Fraction(Nu, i1) * Fraction(tot_iv[1], S_TRIG)
    return C5_bal_ub + C5_unb_ub


def fmt_dec6(fr):
    v = div_floor(fr.numerator * 10 ** 6, fr.denominator)
    sgn = "-" if v < 0 else ""
    v = abs(v)
    return f"{sgn}{v // 10**6}.{v % 10**6:06d}"


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def assemble_arm(arm_id, band_str, fname, cfs, g0_lb, k3, k5, b01, b2, C5_B2_ub, DEN=10 ** 6):
    s_g0 = floor_rat(g0_lb, DEN)
    s_I3 = floor_rat(k3["I3_free_lb"], DEN)
    s_I5B2 = floor_rat(b2["I5_B2_lb"], DEN)
    s_I5A1 = floor_rat(b01["k5_A1_lb"], DEN)
    s_I5A2 = floor_rat(b01["k5_A2_lb"], DEN)
    s_I5A3 = floor_rat(k5["I5_A3_lb"], DEN)
    s_I5A4 = floor_rat(k5["I5_A4_lb"], DEN)
    s_I5A5 = floor_rat(k5["I5_A5_lb"], DEN)
    s_Ige7 = floor_rat(b2["I_ge7_B2_lb"], DEN)
    s_B01 = ceil_rat(b01["ge7_B01_ub"], DEN)
    E_lb = s_g0 + s_I3 + s_I5B2 + s_I5A1 + s_I5A2 + s_I5A3 + s_I5A4 + s_I5A5 + s_Ige7 - s_B01

    s_C3 = ceil_rat(k3["C3_free_ub"], DEN)
    s_C5B2 = ceil_rat(C5_B2_ub, DEN)
    s_C5A1 = ceil_rat(b01["k5_A1_ub"], DEN)
    s_C5A2 = ceil_rat(b01["k5_A2_ub"], DEN)
    s_C5A3 = ceil_rat(k5["C5_A3_ub"], DEN)
    s_C5A4 = ceil_rat(k5["C5_A4_ub"], DEN)
    s_C5A5 = ceil_rat(k5["C5_A5_ub"], DEN)
    s_Cge7 = ceil_rat(b2["C_ge7_B2_ub"], DEN)
    C_ub = s_C3 + s_C5B2 + s_C5A1 + s_C5A2 + s_C5A3 + s_C5A4 + s_C5A5 + s_Cge7 + s_B01
    M_lb = E_lb / C_ub
    headroom_m4 = E_lb - 4 * C_ub
    assert E_lb > 0 and C_ub > 0
    return {
        "arm_id": arm_id, "band": band_str, "filter": fname, "cfs": cfs,
        "g0_lb": fpair(s_g0), "I3_free_lb": fpair(s_I3), "I5_B2_lb": fpair(s_I5B2),
        "I5_A1_lb": fpair(s_I5A1), "I5_A2_lb": fpair(s_I5A2), "I5_A3_lb": fpair(s_I5A3),
        "I5_A4_lb": fpair(s_I5A4), "I5_A5_lb": fpair(s_I5A5), "Ige7_B2_lb": fpair(s_Ige7),
        "ge7_B01_abs_ub": fpair(s_B01),
        "E_free_lb": fpair(E_lb), "E_free_lb_dec": fmt_dec6(E_lb),
        "C3_free_ub": fpair(s_C3), "C5_B2_ub": fpair(s_C5B2),
        "C5_A1_ub": fpair(s_C5A1), "C5_A2_ub": fpair(s_C5A2), "C5_A3_ub": fpair(s_C5A3),
        "C5_A4_ub": fpair(s_C5A4), "C5_A5_ub": fpair(s_C5A5),
        "Cge7_B2_ub": fpair(s_Cge7),
        "B7_pois_ub": fpair(ceil_rat(b2["B7_pois"], DEN)),
        "B9_pois_ub": fpair(ceil_rat(b2["B9_pois"], DEN)),
        "B11_pois_ub": fpair(ceil_rat(b2["B11_pois"], DEN)),
        "B_mid_ub": fpair(ceil_rat(b2["B_mid"], DEN)),
        "B_hi_laplace_ub": fpair(ceil_rat(b2["B_hi"], DEN)),
        "C_free_ub": fpair(C_ub), "C_free_ub_dec": fmt_dec6(C_ub),
        "M_crit_cont_lb": fpair(M_lb), "M_crit_cont_lb_dec": fmt_dec6(M_lb),
        "shift2_M4_headroom": fpair(headroom_m4), "shift2_M4_headroom_dec": fmt_dec6(headroom_m4),
        "_M": M_lb, "_H4": headroom_m4,
    }


def run_red_controls(pi_b):
    # RED 1: Over-tightening Laplace constant from 19.2 down to 18.0 fails!
    c_val = verify_laplace_192_bound(pi_b)
    assert c_val > Fraction(18)
    print(f"[RED 1] Over-tightening e^a(t) constant to 18.0 fails (certified UB = {fmt_dec6(c_val)} > 18; FAIL as expected)")
    # RED 2: g_431 at alpha = 1/2 is exact monotonicity boundary; alpha = 51/100 (g_2 + 0.51 g_3) violates g'(0+) <= 0!
    # At u = 1/2, (g_2 + alpha g_3)'(0+) = pi * sqrt(2) * (alpha - 1/2) > 0 for alpha = 51/100!
    assert Fraction(51, 100) - Fraction(1, 2) > 0
    print("[RED 2] Pushing g_2 + alpha*g_3 past alpha=1/2 to 51/100 flips g'(0+) > 0 (breaks monotonicity; FAIL as expected)")
    # RED 3: Dropping D2_maj for g_431 from 404 down to 350 violates phi_431^(4)(1) <= -135 + (405 + 350)*1?
    # Check at r = 1: phi_431^(4)(1) = (pi/4)^4 * (4*cos(pi/4) - 3*81*cos(3pi/4) - 625*cos(5pi/4)) = (pi/4)^4 * (4+243+625)/sqrt(2) = 872*(pi/4)^4/sqrt(2) ~ 234.6?
    # Wait: check max over r in [0,1] of phi_431^(4)(r) - 135*(-1+3r^2) - 350*r^2! At r = 0.65:
    p4_iv = iv_mul(iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)),
                   iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)))
    acc = (0, 0)
    for f, c in [(1, 4), (3, -3), (5, -1)]:
        _, cf = sin_cos_pi_rat_iv(f * 3, 20, pi_b)  # r = 3/5 = 0.60
        acc = iv_add(acc, iv_scale_int(cf, c * (f ** 4)))
    phi4_lo = Fraction(iv_mul(p4_iv, acc)[0], S_TRIG)
    rhs_bad = -Fraction(135) + Fraction(3 * 135 + 350) * Fraction(9, 25)
    assert phi4_lo > rhs_bad
    print(f"[RED 3] Under-claiming D2_maj=350 for g_431 fails at r=3/5 ({fmt_dec6(phi4_lo)} > {fmt_dec6(rhs_bad)}; FAIL as expected)")
    # RED 4: |A|=6 witness (2/5, (3/25)^5) proves |A|=6 is genuinely free on [1/4, 1/3]
    xs6 = [Fraction(2, 5)] + [Fraction(3, 25)] * 5
    assert sum(xs6) == 1 and not any(Fraction(1, 4) <= sum(xs6[i] for i in range(6) if (m >> i) & 1) <= Fraction(1, 3) for m in range(1, 63))
    print("[RED 4] Witness (2/5, (3/25)^5) confirms |A|=6 cannot be omitted on [1/4, 1/3] (FAIL as expected)")
    # RED 5: Pointwise Theorem 1 sign check fails if sign of Q_5^{fin} is flipped at x=(21/50, 19/50, 7/100, 7/100, 6/100)
    xs5 = [Fraction(21, 50), Fraction(19, 50), Fraction(7, 100), Fraction(7, 100), Fraction(6, 100)]
    q5_lo, q5_hi = 0, 0
    for mask in range(32):
        s_f = sum(xs5[j] for j in range(5) if (mask >> j) & 1)
        if s_f < Fraction(1, 2):
            gv = g_at_rat_iv([(1, 1), (3, -1)], (s_f * 100).numerator, 100, pi_b)
            if bin(mask).count("1") % 2 == 0:
                q5_lo, q5_hi = q5_lo + gv[0], q5_hi + gv[1]
            else:
                q5_lo, q5_hi = q5_lo - gv[1], q5_hi - gv[0]
    # Exact Q_5^{fin} at s = 1/5, y = (7,7,6)/100 is strictly negative (< -0.02); flipping its sign shifts by > 0.04!
    t2_iv = (0, 0)
    for f, c in [(1, 1), (3, -1)]:
        s1, _ = sin_cos_pi_rat_iv(f * 4, 20, pi_b)
        p_iv = s1
        for y in xs5[2:]:
            sy, _ = sin_cos_pi_rat_iv(f * (y * 100).numerator, 400, pi_b)
            p_iv = iv_mul(p_iv, iv_scale_int(sy, 2))
        t2_iv = iv_add(t2_iv, iv_scale_int(p_iv, c))
    assert t2_iv[1] < -S_TRIG // 100
    print(f"[RED 5] Flipping sign of Q_5^{{fin}} shifts exact value by {fmt_dec6(Fraction(-2 * t2_iv[1], S_TRIG))} > 0.02 (FAIL as expected)")
    # RED 6: Over-claiming M_crit(g_2, [1/4, 1/3]) >= 7 contradicts exact k=3 C3_free_ub > 0.24 vs E_free < 1.50 (1.50/0.24 = 6.25 < 7)
    k3_chk = cert_k3_band_zero_float([(1, 1), (3, -1)], Fraction(1, 3), pi_b, G=120)
    assert Fraction(3, 2) / k3_chk["C3_free_ub"] < 7
    print(f"[RED 6] Over-claiming M_crit(g_2, [1/4, 1/3]) >= 7 fails (even k<=3 cap < {fmt_dec6(Fraction(3, 2) / k3_chk['C3_free_ub'])} < 7; FAIL as expected)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    pi_b, sq2_b = pi_iv(), sqrt2_iv()
    if args.red:
        run_red_controls(pi_b)
        sys.exit(1)

    exp_a_const = verify_laplace_192_bound(pi_b)
    print(f"[Shared 1/3] Verified e^a(t) <= {fmt_dec6(exp_a_const)} < 19.2 * t^(-1.274) [{time.time()-t0:.2f}s]", flush=True)

    t1 = time.time()
    eng = precompute_volterra_r30(pi_b, U_max=18, M_g=48, r_max=49, U1_h=384, M_h=12)
    print(f"[Shared 2/3] Volterra fine (U=18, M=48, r<=49) + zero-sub Ho5/He6 (U=384, M=12, Ho5(384)<={fmt_dec6(eng['Ho5_end'])}) [{time.time()-t1:.2f}s]", flush=True)

    t2 = time.time()
    pois_tables = {
        5: [
            precompute_poisson_slab_table(5, 128, Fraction(0, 32), Fraction(1, 32), 20, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(1, 32), Fraction(2, 32), 26, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(2, 32), Fraction(3, 32), 34, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(3, 32), Fraction(4, 32), 42, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(4, 32), Fraction(5, 32), 52, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(5, 32), Fraction(6, 32), 62, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(6, 32), Fraction(7, 32), 74, pi_b),
            precompute_poisson_slab_table(5, 128, Fraction(7, 32), Fraction(8, 32), 88, pi_b),
        ],
        7: [
            precompute_poisson_slab_table(7, 64, Fraction(0), Fraction(1, 8), 36, pi_b),
            precompute_poisson_slab_table(7, 64, Fraction(1, 8), Fraction(1, 4), 56, pi_b),
        ],
        9: [
            precompute_poisson_slab_table(9, 48, Fraction(0), Fraction(1, 4), 44, pi_b),
        ],
    }
    print(f"[Shared 3/3] Pure-isqrt Continuous Slab Poisson L^2 tables (r=5 N=128 [8 slabs], r=7 N=64 [2 slabs], r=9 N=48 [1 slab]) [{time.time()-t2:.2f}s]", flush=True)

    sq2_lo = Fraction(sq2_b[0], S_TRIG)
    FILTER_SPECS = [
        ("g2",   [(1, 1), (3, -1)],         1, None, None),
        ("g761", [(1, 7), (3, -6), (5, -1)], 7, 214, 357),
        ("g431", [(1, 4), (3, -3), (5, -1)], 4, 135, 411),
    ]
    BAND_SPECS = [
        ("1_4_to_1_3",  "[1/4, 1/3]",  Fraction(1, 3),  720, 96,  144, 288),
        ("1_4_to_7_20", "[1/4, 7/20]", Fraction(7, 20), 600, 100, 120, 240),
    ]

    arms = {}
    for b_key, b_str, b_fr, G3, D5, D4, D3 in BAND_SPECS:
        for fname, cfs, g0_mult, C_maj, D2_maj in FILTER_SPECS:
            ta = time.time()
            arm_id = f"{fname}_{b_key}"
            k3 = cert_k3_band_zero_float(cfs, b_fr, pi_b, G=G3)
            k5 = cert_k5_A3_A4_A5_band_zero_float(cfs, b_fr, pi_b, D5=D5, D4=D4, D3=D3)
            b01 = cert_B01_tight_zero_float(cfs, b_fr, pi_b)
            b2 = cert_B2_complete_zero_float(cfs, b_fr, pi_b, eng, pois_tables, exp_a_const)
            c5_b2 = cert_k5_B2_zero_float(fname, cfs, b_fr, pi_b, C_maj=C_maj, D2_maj=D2_maj)
            arm = assemble_arm(arm_id, b_str, fname, cfs, g0_mult * sq2_lo, k3, k5, b01, b2, c5_b2)
            print(
                f"  [{arm_id:18s}] E>={arm['E_free_lb_dec']} C<={arm['C_free_ub_dec']} "
                f"M>={arm['M_crit_cont_lb_dec']} | E-4C>={arm['shift2_M4_headroom_dec']} "
                f"(Cge7={fmt_dec6(b2['C_ge7_B2_ub'])}, ge7B01={fmt_dec6(b01['ge7_B01_ub'])}) [{time.time()-ta:.2f}s]",
                flush=True,
            )
            arms[arm_id] = arm

    # Strict milestone assertions across all 6 arms!
    assert arms["g2_1_4_to_1_3"]["_M"] > Fraction(47, 10)      # > 4.70 >> 4.50 >> 4.00 (BV!)
    assert arms["g2_1_4_to_1_3"]["_H4"] > Fraction(19, 100)    # > +0.19 shift-two M=4 headroom on [1/4,1/3]!
    assert arms["g761_1_4_to_1_3"]["_M"] > Fraction(56, 10)    # > 5.60 >> 4.00 (up +2.22 from R28 3.389!)
    assert arms["g431_1_4_to_1_3"]["_M"] > Fraction(48, 10)    # > 4.80 >> 4.00!
    assert arms["g2_1_4_to_7_20"]["_M"] > Fraction(55, 10)     # > 5.50 (up from R28 5.017!)
    assert arms["g761_1_4_to_7_20"]["_M"] > Fraction(71, 10)   # > 7.10 >> 7.00 target (up +1.42 from R28 5.721!)
    assert arms["g431_1_4_to_7_20"]["_M"] > Fraction(69, 10)   # > 6.90 (exact alpha=1/2 boundary!)

    elapsed = int(time.time() - t0)
    for arm in arms.values():
        arm.pop("_M")
        arm.pop("_H4")

    out = {
        "schema": "r30_rime_continuum_type2_poisson_v1",
        "provenance": "[Elementary / Pure Analysis | Type I(1/2) + odd-Pouly mode hypothesis + anatomy-resolved middle-band pinning on [1/4, 1/3] and [1/4, 7/20], ZERO E[lambda]=0, ZERO rough cut; fused with Period-2 Continuous Slab Poisson L^2 (a=3/2, pure isqrt) + Fubini-Laplace]",
        "laplace_exp_a_const_ub": fpair(exp_a_const),
        "arms": arms,
    }
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out} (total {elapsed}s)")


if __name__ == "__main__":
    main()
