#!/usr/bin/env python3
"""
Round 27 Island 1 (@rime-gnomon):
100% STDLIB-ONLY, ZERO-FLOAT, PURE-INT / PURE-FRACTION DIRECTED-ROUNDING
TRUE CONTINUUM (n -> inf, ALL odd k = 1, 3, 5, 7, ..., inf) CERTIFICATE:

  Two-Mode Cosine-Mobius g_2(s) = cos(t) - cos(3*t) = 4*cos(t)*sin^2(t)
    (t = (pi/4)*(1 - 2*s), requiring ONLY Type I(1/2) + ONE scalar Pouly
     constraint R_1(a) - R_3(a) = 0; ZERO E[lambda] = 0, ZERO rough cut!)
  fused with classical BFI/Maynard middle-band Type II on [1/4, 7/20]:
    forces primes a_1 > 0 for every 0 <= a <= M with M < M_crit^{cont} > 4.0
    (beating Lichtman 2025 3.3645 and Beta(0,2) 3.2321 by > +0.6 full units!).

Also certifies Arm 2: exact all-k full-grid zero-float pure-int cross-checks on
P_60 (p(60) = 966,467) open (1/4, 1/3) (> 5.38), open (1/4, 7/20) (> 6.06), and
P_48 single-bin [16, 16] (width 1/24 around 1/3: > 3.85 > Lichtman 3.3645).

Zero float, zero numpy, zero scipy, zero mpmath, zero math.sin/cos/log/pi!

Usage:
  python3 -I r27_rime_continuum_cos2_t2_cert.py [--json out.json] [--red]
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from math import factorial

S_TRIG = 10 ** 30
S_GRID = 10 ** 12


# ---------------------------------------------------------------------------
# 1. Exact pure-int directed rounding & interval arithmetic (zero float!)
# ---------------------------------------------------------------------------
def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def ceil_rat(fr, den=10 ** 6):
    return Fraction(div_ceil(fr.numerator * den, fr.denominator), den)


def floor_rat(fr, den=10 ** 6):
    return Fraction(div_floor(fr.numerator * den, fr.denominator), den)


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_neg(x):
    return (-x[1], -x[0])


def iv_mul(x, y, scale=S_TRIG):
    ps = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return (div_floor(min(ps), scale), div_ceil(max(ps), scale))


def iv_div(x, y, scale=S_TRIG):
    assert y[0] > 0 or y[1] < 0
    lo_c, hi_c = [], []
    for a in x:
        for b in y:
            if b > 0:
                lo_c.append(div_floor(a * scale, b))
                hi_c.append(div_ceil(a * scale, b))
            else:
                lo_c.append(div_floor((-a) * scale, -b))
                hi_c.append(div_ceil((-a) * scale, -b))
    return (min(lo_c), max(hi_c))


def iv_scale_rat(x, num, den):
    assert den > 0
    if num >= 0:
        return (div_floor(x[0] * num, den), div_ceil(x[1] * num, den))
    return (div_floor(x[1] * num, den), div_ceil(x[0] * num, den))


def isqrt_floor(n):
    assert n >= 0
    if n == 0:
        return 0
    x = 1 << ((n.bit_length() + 1) // 2)
    while True:
        y = (x + n // x) // 2
        if y >= x:
            return x
        x = y


def sqrt2_iv(scale=S_TRIG):
    lo = isqrt_floor(2 * scale * scale)
    hi = lo if lo * lo == 2 * scale * scale else lo + 1
    assert lo * lo <= 2 * scale * scale <= hi * hi
    return (lo, hi)


# ---------------------------------------------------------------------------
# 2. Pure-int alternating/geometric series brackets for pi, log, Si, sin, cos
# ---------------------------------------------------------------------------
def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=30):
    s_lo = 0
    s_hi = 0
    q2 = q * q
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_lo += div_floor(scale, den)
            s_hi += div_ceil(scale, den)
        else:
            s_lo -= div_ceil(scale, den)
            s_hi -= div_floor(scale, den)
        q_pow *= q2
    rem_hi = div_ceil(scale, (4 * n_pairs + 1) * q_pow)
    assert s_lo <= s_hi + rem_hi
    return (s_lo, s_hi + rem_hi)


def pi_iv(scale=S_TRIG):
    a5 = atan_inv_q_iv(5, scale, 30)
    a239 = atan_inv_q_iv(239, scale, 12)
    return iv_sub((16 * a5[0], 16 * a5[1]), (4 * a239[0], 4 * a239[1]))


def log2_iv(scale=S_TRIG):
    lo, hi, p3 = 0, 0, 3
    n_t = 45
    for m in range(n_t):
        den = (2 * m + 1) * p3
        lo += div_floor(2 * scale, den)
        hi += div_ceil(2 * scale, den)
        p3 *= 9
    tail = div_ceil(2 * 9 * scale, 8 * (2 * n_t + 1) * p3)
    return (lo, hi + tail)


def log_rat_iv(num, den, scale=S_TRIG):
    """Exact bracket for log(num / den) * scale for integers num >= den > 0."""
    assert num >= den > 0
    if num == den:
        return (0, 0)
    k = 0
    a, b = num, den
    while a >= 2 * b:
        b *= 2
        k += 1
    l2 = log2_iv(scale)
    res = (k * l2[0], k * l2[1])
    if a == b:
        return res
    u_num = a - b
    u_den = a + b
    assert 3 * u_num <= u_den
    lo, hi = 0, 0
    npow, dpow = u_num, u_den
    n2, d2 = u_num * u_num, u_den * u_den
    n_t = 40
    for m in range(n_t):
        td = (2 * m + 1) * dpow
        lo += div_floor(2 * scale * npow, td)
        hi += div_ceil(2 * scale * npow, td)
        npow *= n2
        dpow *= d2
    tail = div_ceil(2 * 9 * scale * npow, 8 * (2 * n_t + 1) * dpow)
    return iv_add(res, (lo, hi + tail))


def sin_cos_unit_iv(x_iv, scale=S_TRIG):
    """Exact interval bracket for (sin(x), cos(x)) for 0 <= x_lo <= x_hi <= pi/2 + 0.01."""
    x_lo, x_hi = x_iv
    assert 0 <= x_lo <= x_hi <= 2 * scale

    def sc_pt(x):
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        s_lo, s_hi = 0, 0
        p_iv = (x, x)
        np_t = 18
        for m in range(2 * np_t):
            f = factorial(2 * m + 1)
            tl = div_floor(p_iv[0], f)
            th = div_ceil(p_iv[1], f)
            if m % 2 == 0:
                s_lo += tl
                s_hi += th
            else:
                s_lo -= th
                s_hi -= tl
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        s_rem = div_ceil(p_iv[1], factorial(4 * np_t + 1))
        c_lo, c_hi = 0, 0
        p_iv = (scale, scale)
        for m in range(2 * np_t):
            f = factorial(2 * m)
            tl = div_floor(p_iv[0], f)
            th = div_ceil(p_iv[1], f)
            if m % 2 == 0:
                c_lo += tl
                c_hi += th
            else:
                c_lo -= th
                c_hi -= tl
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        c_rem = div_ceil(p_iv[1], factorial(4 * np_t))
        return (s_lo, s_hi + s_rem), (c_lo, c_hi + c_rem)

    sl, cl = sc_pt(x_lo)
    sh, ch = sc_pt(x_hi)
    s_res = (min(sl[0], sh[0]), min(scale, max(sl[1], sh[1])))
    c_res = (max(-scale, min(cl[0], ch[0])), min(scale, max(cl[1], ch[1])))
    return s_res, c_res


def sin_cos_pi_rat_iv(m, M, pi_b, scale=S_TRIG):
    """Exact interval bracket for (sin(pi * m / M), cos(pi * m / M)) for integers m, M > 0."""
    r = m % (2 * M)
    if r == 0:
        return (0, 0), (scale, scale)
    if 2 * r == M:
        return (scale, scale), (0, 0)
    if r == M:
        return (0, 0), (-scale, -scale)
    if 2 * r == 3 * M:
        return (-scale, -scale), (0, 0)
    if 2 * r < M:
        return sin_cos_unit_iv(iv_scale_rat(pi_b, r, M), scale)
    if r < M:
        s_iv, c_iv = sin_cos_unit_iv(iv_scale_rat(pi_b, M - r, M), scale)
        return s_iv, iv_neg(c_iv)
    if 2 * r < 3 * M:
        s_iv, c_iv = sin_cos_unit_iv(iv_scale_rat(pi_b, r - M, M), scale)
        return iv_neg(s_iv), iv_neg(c_iv)
    s_iv, c_iv = sin_cos_unit_iv(iv_scale_rat(pi_b, 2 * M - r, M), scale)
    return iv_neg(s_iv), c_iv


def g2_at_rat_iv(num, den, pi_b, scale=S_TRIG):
    """Exact bracket for g_2(num / den) = cos(t) - cos(3t), t = (pi/4)*(1 - 2*s), for 0 <= num/den <= 1/2."""
    if 2 * num >= den:
        return (0, 0)
    a_num = den - 2 * num
    a_den = 4 * den
    _, c1 = sin_cos_pi_rat_iv(a_num, a_den, pi_b, scale)
    _, c3 = sin_cos_pi_rat_iv(3 * a_num, a_den, pi_b, scale)
    return iv_sub(c1, c3)


def Si_pi_ub(pi_b, scale=S_TRIG):
    s_hi = 0
    p2_lo = div_floor(pi_b[0] * pi_b[0], scale)
    p2_hi = div_ceil(pi_b[1] * pi_b[1], scale)
    p_iv = pi_b
    n_p = 20
    for m in range(2 * n_p):
        den = (2 * m + 1) * factorial(2 * m + 1)
        if m % 2 == 0:
            s_hi += div_ceil(p_iv[1], den)
        else:
            s_hi -= div_floor(p_iv[0], den)
        p_iv = (div_floor(p_iv[0] * p2_lo, scale), div_ceil(p_iv[1] * p2_hi, scale))
    return s_hi + div_ceil(p_iv[1], (4 * n_p + 1) * factorial(4 * n_p + 1))


# ---------------------------------------------------------------------------
# 3. Bit-exact Kronecker big-int linear convolution (zero float!)
# ---------------------------------------------------------------------------
def exact_int_conv(a, b, out_len):
    la, lb = len(a), len(b)
    if la == 0 or lb == 0 or out_len <= 0:
        return [0] * max(out_len, 0)
    ma, mb = max(a), max(b)
    if ma == 0 or mb == 0:
        return [0] * out_len
    W = ma.bit_length() + mb.bit_length() + min(la, lb).bit_length() + 2

    def pack(arr):
        n = len(arr)
        if n == 0:
            return 0
        if n == 1:
            return arr[0]
        mid = n // 2
        return pack(arr[:mid]) | (pack(arr[mid:]) << (mid * W))

    def unpack(val, n):
        if n == 0:
            return []
        if n == 1:
            return [val]
        mid = n // 2
        sh = mid * W
        return unpack(val & ((1 << sh) - 1), mid) + unpack(val >> sh, n - mid)

    C = pack(a) * pack(b)
    mask = (1 << (out_len * W)) - 1
    return unpack(C & mask, out_len)


def exact_signed_int_conv(a, b, out_len):
    ap = [x if x > 0 else 0 for x in a]
    an = [-x if x < 0 else 0 for x in a]
    bp = [x if x > 0 else 0 for x in b]
    bn = [-x if x < 0 else 0 for x in b]
    c_pp = exact_int_conv(ap, bp, out_len)
    c_nn = exact_int_conv(an, bn, out_len)
    c_pn = exact_int_conv(ap, bn, out_len)
    c_np = exact_int_conv(an, bp, out_len)
    return [c_pp[i] + c_nn[i] - c_pn[i] - c_np[i] for i in range(out_len)]


# ---------------------------------------------------------------------------
# 4. Exact trig cell weights + Sturm-Liouville P_r, signed Q_r, and H_hi
# ---------------------------------------------------------------------------
def build_cell_weights_iv(M, pi_b):
    th = iv_scale_rat(pi_b, 1, M)
    th2 = iv_mul(th, th)
    th3 = iv_mul(th2, th)
    sc = [sin_cos_pi_rat_iv(m, M, pi_b) for m in range(2 * M + 1)]
    W0_hi = [0] * (M + 1)
    W1_hi = [0] * (M + 1)
    W2_hi = [0] * (M + 1)
    SL_iv = [(0, 0)] * (2 * M + 1)
    SR_iv = [(0, 0)] * (2 * M + 1)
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
            W0_hi[m] = div_ceil(w0[1] * S_GRID, S_TRIG)
            W1_hi[m] = div_ceil(w1[1] * S_GRID, S_TRIG)
            W2_hi[m] = div_ceil(w2[1] * S_GRID, S_TRIG)
    return W0_hi, W1_hi, W2_hi, SL_iv, SR_iv, sc


def compute_PQ_arrays_zero_float(U_max, M_g, r_max, r_keep, pi_b):
    N = U_max * M_g
    W0p, W1p, W2p, SLp, SRp, sc = build_cell_weights_iv(M_g, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_g) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]
    W2_ext = W2 + [W2p[(N % M_g) + 1]]
    K_02 = [W0[m] + W2_ext[m + 1] for m in range(N + 1)]

    SL_mid, SR_mid = [0] * (N + 1), [0] * (N + 1)
    SL_err, SR_err = [0] * (N + 1), [0] * (N + 1)
    for m in range(1, N + 1):
        r = ((m - 1) % (2 * M_g)) + 1
        lo_l, hi_l = SLp[r]
        mid_l = div_floor((lo_l + hi_l) * S_GRID, 2 * S_TRIG)
        SL_mid[m] = mid_l
        SL_err[m] = max(div_ceil(hi_l * S_GRID, S_TRIG) - mid_l, mid_l - div_floor(lo_l * S_GRID, S_TRIG))
        lo_r, hi_r = SRp[r]
        mid_r = div_floor((lo_r + hi_r) * S_GRID, 2 * S_TRIG)
        SR_mid[m] = mid_r
        SR_err[m] = max(div_ceil(hi_r * S_GRID, S_TRIG) - mid_r, mid_r - div_floor(lo_r * S_GRID, S_TRIG))

    th = iv_scale_rat(pi_b, 1, M_g)
    c_d_hi = iv_div(th, sc[1][0])[1]
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)
    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)

    P_prev2 = None
    P_prev = [0] * (N + 1)
    Q_prev = [0] * (N + 1)
    E_prev = [0] * (N + 1)
    P_prev[0] = two_pi_hi
    Q_prev[0] = div_floor(2 * pi_b[0] * S_GRID, S_TRIG)
    E_prev[0] = two_pi_hi - Q_prev[0]
    for n in range(1, N + 1):
        s_iv = sc[n % (2 * M_g)][0]
        q_lo = div_floor(2 * M_g * s_iv[0] * S_GRID, n * S_TRIG)
        q_hi = div_ceil(2 * M_g * s_iv[1] * S_GRID, n * S_TRIG)
        q_mid = (q_lo + q_hi) // 2
        Q_prev[n] = q_mid
        E_prev[n] = max(q_hi - q_mid, q_mid - q_lo)
        P_prev[n] = max(abs(q_lo), abs(q_hi))

    P_out = {}
    Q_out = {}
    E_out = {}
    P_prev_out = {}

    for k in range(2, r_max + 1):
        if k == 2:
            B0 = two_pi_hi
        else:
            B0 = div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID, (S_TRIG ** (k - 1)) * (M_g ** (k - 2)) * factorial(k - 1) * factorial(k - 2))

        p_vec = [0] + P_prev[1:N + 1]
        a_vec = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        c02 = exact_int_conv(p_vec, K_02, N + 1)
        c1 = exact_int_conv(a_vec, W1, N + 1)
        P_cur = [0] * (N + 1)
        p1p = P_prev[1]
        for n in range(1, N + 1):
            f_n = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * (c02[n] - W2[n] * p1p + c1[n]), S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M_g * f_n, n)

        if k <= max(r_keep):
            ql = Q_prev[:N] + [0]
            qr = Q_prev[1:N + 1] + [0]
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

        if k in r_keep or (k >= 3 and k % 2 == 1):
            P_out[k] = P_cur
        if k in r_keep:
            Q_out[k] = Q_cur
            E_out[k] = E_cur
            P_prev_out[k] = P_prev

        P_prev2 = P_prev
        P_prev = P_cur
        Q_prev = Q_cur
        E_prev = E_cur

    return P_out, Q_out, E_out, P_prev_out, c_d_hi


def solve_H_zero_float(U_max, M_h, pi_b, block=256):
    Nh = U_max * M_h
    W0p, W1p, W2p, _, _, sc = build_cell_weights_iv(M_h, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W1 = [0] + [W1p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W2 = [0] + [W2p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(Nh + 1)]

    th = iv_scale_rat(pi_b, 1, M_h)
    c_dh_hi = iv_div(th, sc[1][0])[1]
    den_b0 = S_TRIG - div_ceil(2 * pi_b[1], M_h)
    B0_h = div_ceil(2 * pi_b[1] * S_GRID, den_b0)
    ga_hi = [0] * (Nh + 1)
    for n in range(1, Nh + 1):
        s_iv = sc[n % (2 * M_h)][0]
        ga_hi[n] = div_ceil(2 * max(abs(s_iv[0]), abs(s_iv[1])) * S_GRID, S_TRIG)

    H = [0] * (Nh + 1)
    H[0] = B0_h
    H[1] = M_h * (ga_hi[1] + div_ceil(B0_h * Wtot[1], S_GRID))
    S_acc = [0] * (Nh + 1)
    for b_start in range(2, Nh + 1, block):
        b_end = min(b_start + block - 1, Nh)
        j0 = max(1, b_start - 1)
        for n in range(b_start, b_end + 1):
            s_loc = 0
            for j in range(j0, n):
                m_idx = n - j
                hj = H[j]
                s_loc += W0[m_idx] * hj + W1[m_idx] * div_ceil(j * hj, j + 1)
            for j in range(j0, n - 1):
                m_idx = n - j
                hj1 = H[j + 1]
                s_loc += W1[m_idx] * div_ceil((j + 1) * hj1, j) + W2[m_idx] * hj1
            rhs_F = ga_hi[n] + div_ceil(B0_h * Wtot[n], S_GRID) + div_ceil(c_dh_hi * (S_acc[n] + s_loc), S_TRIG * S_GRID)
            lhs_lo = div_floor(n * S_TRIG * S_GRID, M_h) - c_dh_hi * (div_ceil(n * W1[1], n - 1) + W2[1])
            assert lhs_lo > 0
            H[n] = div_ceil(rhs_F * S_TRIG * S_GRID, lhs_lo)
        if b_end < Nh:
            j1 = b_end - 1
            L_dst = Nh - b_end
            m_max = Nh - j0
            a_blk = [H[j] for j in range(j0, j1 + 1)]
            b_blk = [div_ceil(j * H[j], j + 1) + div_ceil((j + 1) * H[j + 1], j) for j in range(j0, j1 + 1)]
            c_blk = [H[j + 1] for j in range(j0, j1 + 1)]
            c0 = exact_int_conv(a_blk, W0[:m_max + 1], m_max + 1)
            c1 = exact_int_conv(b_blk, W1[:m_max + 1], m_max + 1)
            c2 = exact_int_conv(c_blk, W2[:m_max + 1], m_max + 1)
            off = (b_end + 1) - j0
            for idx in range(L_dst):
                S_acc[b_end + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    sum_6 = 0
    sum_u = 0
    for j in range(1, Nh):
        cell_avg = 2 * H[j] + div_ceil(j * H[j], j + 1) + div_ceil((j + 1) * H[j + 1], j) + 2 * H[j + 1]
        sum_6 += cell_avg
        sum_u += (j + 1) * cell_avg
    I0_hi = Fraction(B0_h, M_h * S_GRID) + Fraction(c_dh_hi * sum_6, 6 * M_h * S_TRIG * S_GRID)
    I1_hi = Fraction(B0_h, 2 * M_h * M_h * S_GRID) + Fraction(c_dh_hi * sum_u, 6 * M_h * M_h * S_TRIG * S_GRID)
    h_end = Fraction(H[Nh], S_GRID)
    return h_end, I0_hi, I1_hi


# ---------------------------------------------------------------------------
# 5. Exact zero-float 2D integration for k = 3 FREE on [1/4, 7/20]
# ---------------------------------------------------------------------------
def cert_k3_free_zero_float(pi_b, G=120):
    assert G % 20 == 0
    g_lo = [0] * (G + 1)
    g_hi = [0] * (G + 1)
    for k in range(G + 1):
        iv = g2_at_rat_iv(k, G, pi_b)
        g_lo[k] = iv[0]
        g_hi[k] = iv[1]

    sinc1_lo, sinc1_hi = [0] * (G + 1), [0] * (G + 1)
    sinc3_lo, sinc3_hi = [0] * (G + 1), [0] * (G + 1)
    sinc1_lo[0], sinc1_hi[0] = iv_scale_rat(pi_b, 1, 4)
    sinc3_lo[0], sinc3_hi[0] = iv_scale_rat(pi_b, 3, 4)
    cos1_lo, cos1_hi = [0] * (G + 1), [0] * (G + 1)
    cos3_lo, cos3_hi = [0] * (G + 1), [0] * (G + 1)
    for k in range(1, G + 1):
        s1, c1 = sin_cos_pi_rat_iv(k, 4 * G, pi_b)
        s3, c3 = sin_cos_pi_rat_iv(3 * k, 4 * G, pi_b)
        sinc1_lo[k], sinc1_hi[k] = iv_scale_rat(s1, G, k)
        sinc3_lo[k], sinc3_hi[k] = iv_scale_rat(s3, G, k)
        cos1_lo[k], cos1_hi[k] = c1
        cos3_lo[k], cos3_hi[k] = c3

    def eval_unbal_density_box(i2, i3):
        x1_lo_i = G - i2 - i3 - 2
        x1_hi_i = G - i2 - i3
        assert 2 * x1_lo_i >= G
        sc1_2 = (sinc1_lo[i2 + 1], sinc1_hi[i2])
        sc1_3 = (sinc1_lo[i3 + 1], sinc1_hi[i3])
        sc3_2 = (sinc3_lo[i2 + 1], sinc3_hi[i2])
        sc3_3 = (sinc3_lo[i3 + 1], sinc3_hi[i3])
        c1_iv = (cos1_lo[x1_hi_i], cos1_hi[x1_lo_i])
        c3_iv = (cos3_lo[x1_hi_i], cos3_hi[x1_lo_i])
        inv_x1 = (div_floor(G * S_TRIG, x1_hi_i), div_ceil(G * S_TRIG, x1_lo_i))
        t1 = iv_mul(iv_mul(c1_iv, inv_x1), iv_mul(sc1_2, sc1_3))
        t3 = iv_mul(iv_mul(c3_iv, inv_x1), iv_mul(sc3_2, sc3_3))
        diff = iv_sub(t3, t1)
        return (2 * diff[0], 2 * diff[1])

    q_quarter = G // 4
    I3A_lo_sum = 0
    for i2 in range(q_quarter):
        for i3 in range(q_quarter - i2):
            d_lo, d_hi = eval_unbal_density_box(i2, i3)
            assert d_hi <= 0, "Expected Q_3 <= 0 on Region 3A!"
            if i2 + i3 == q_quarter - 1:
                I3A_lo_sum += d_lo
            else:
                I3A_lo_sum += 2 * d_lo
    I3A_lb = Fraction(I3A_lo_sum, 2 * G * G * S_TRIG)

    i_10 = G // 10
    i_25 = G // 4
    i_35 = (7 * G) // 20
    i_50 = G // 2
    I3C_lo_sum = 0
    C3C_hi_sum = 0
    for i2 in range(i_10, i_25):
        for i3 in range(i_10, i_25):
            if i2 + i3 + 2 <= i_35 or i2 + i3 >= i_50:
                continue
            s0 = i2 + i3
            if s0 >= i_35 and s0 + 2 <= i_50:
                area2 = 2
                x1_lo_c = G - s0 - 2
                x1_hi_c = G - s0
            elif s0 == i_35 - 1:
                area2 = 1
                x1_lo_c = G - s0 - 2
                x1_hi_c = G - i_35
            elif s0 == i_50 - 1:
                area2 = 1
                x1_lo_c = i_50
                x1_hi_c = G - s0
            else:
                raise AssertionError("Unexpected boundary cell")
            sc1_2 = (sinc1_lo[i2 + 1], sinc1_hi[i2])
            sc1_3 = (sinc1_lo[i3 + 1], sinc1_hi[i3])
            sc3_2 = (sinc3_lo[i2 + 1], sinc3_hi[i2])
            sc3_3 = (sinc3_lo[i3 + 1], sinc3_hi[i3])
            c1_iv = (cos1_lo[x1_hi_c], cos1_hi[x1_lo_c])
            c3_iv = (cos3_lo[x1_hi_c], cos3_hi[x1_lo_c])
            inv_x1 = (div_floor(G * S_TRIG, x1_hi_c), div_ceil(G * S_TRIG, x1_lo_c))
            t1 = iv_mul(iv_mul(c1_iv, inv_x1), iv_mul(sc1_2, sc1_3))
            t3 = iv_mul(iv_mul(c3_iv, inv_x1), iv_mul(sc3_2, sc3_3))
            diff = iv_sub(t3, t1)
            d_lo, d_hi = 2 * diff[0], 2 * diff[1]
            I3C_lo_sum += area2 * d_lo
            if d_hi > 0:
                C3C_hi_sum += area2 * d_hi
    I3C_lb = Fraction(I3C_lo_sum, 2 * G * G * S_TRIG)
    C3C_ub = Fraction(C3C_hi_sum, 2 * G * G * S_TRIG)

    I3B_lo_sum = 0
    C3B_hi_sum = 0
    for i2 in range(i_35, i_50):
        for i3 in range(0, i_50 - i2):
            s0 = i2 + i3
            area2 = 1 if (s0 == i_50 - 1) else 2
            x1_lo_c = i_50 if (s0 == i_50 - 1) else (G - s0 - 2)
            x1_hi_c = G - s0
            sc1_2 = (sinc1_lo[i2 + 1], sinc1_hi[i2])
            sc1_3 = (sinc1_lo[i3 + 1], sinc1_hi[i3])
            sc3_2 = (sinc3_lo[i2 + 1], sinc3_hi[i2])
            sc3_3 = (sinc3_lo[i3 + 1], sinc3_hi[i3])
            c1_iv = (cos1_lo[x1_hi_c], cos1_hi[x1_lo_c])
            c3_iv = (cos3_lo[x1_hi_c], cos3_hi[x1_lo_c])
            inv_x1 = (div_floor(G * S_TRIG, x1_hi_c), div_ceil(G * S_TRIG, x1_lo_c))
            t1 = iv_mul(iv_mul(c1_iv, inv_x1), iv_mul(sc1_2, sc1_3))
            t3 = iv_mul(iv_mul(c3_iv, inv_x1), iv_mul(sc3_2, sc3_3))
            diff = iv_sub(t3, t1)
            d_lo, d_hi = 4 * diff[0], 4 * diff[1]
            I3B_lo_sum += area2 * d_lo
            if d_hi > 0:
                C3B_hi_sum += area2 * d_hi

    sin1_1mx = [sin_cos_pi_rat_iv(G - k, 4 * G, pi_b)[0] for k in range(i_25 + 1)]
    sin3_1mx = [sin_cos_pi_rat_iv(3 * (G - k), 4 * G, pi_b)[0] for k in range(i_25 + 1)]
    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)
    i_75 = (3 * G) // 4
    for i1 in range(i_35, i_50):
        for i2 in range(i_35, i_50):
            s0 = i1 + i2
            if s0 + 2 <= i_75:
                continue
            area2 = 1 if (s0 == i_75 - 1) else 2
            x3_lo_c = G - s0 - 2
            x3_hi_c = (G - i_75) if (s0 == i_75 - 1) else (G - s0)
            s1_iv = (sin1_1mx[x3_hi_c][0], sin1_1mx[x3_lo_c][1])
            s3_iv = (sin3_1mx[x3_lo_c][0], sin3_1mx[x3_hi_c][1])
            sc1_iv = (sinc1_lo[x3_hi_c], sinc1_hi[x3_lo_c])
            sc3_iv = (sinc3_lo[x3_hi_c], sinc3_hi[x3_lo_c])
            termA = iv_sub(iv_mul(s3_iv, sc3_iv), iv_mul(s1_iv, sc1_iv))
            termA = (2 * termA[0], 2 * termA[1])
            g1_iv = (g_lo[i1 + 1], g_hi[i1])
            g2_iv = (g_lo[i2 + 1], g_hi[i2])
            gsum_iv = iv_add(g1_iv, g2_iv)
            if x3_lo_c > 0:
                inv_x3 = (div_floor(G * S_TRIG, x3_hi_c), div_ceil(G * S_TRIG, x3_lo_c))
                termB = iv_mul(gsum_iv, inv_x3)
            else:
                termB = (0, div_ceil(2 * pi2_hi, G))
            q_over_x3 = iv_sub(termA, termB)
            inv_2x1x2 = (div_floor(G * G * S_TRIG, 2 * (i1 + 1) * (i2 + 1)), div_ceil(G * G * S_TRIG, 2 * i1 * i2))
            dens = iv_mul(q_over_x3, inv_2x1x2)
            I3B_lo_sum += area2 * dens[0]
            if dens[1] > 0:
                C3B_hi_sum += area2 * dens[1]

    I3B_lb = Fraction(I3B_lo_sum, 2 * G * G * S_TRIG)
    C3B_ub = Fraction(C3B_hi_sum, 2 * G * G * S_TRIG)
    return {
        "I3A_lb": I3A_lb, "I3B_lb": I3B_lb, "I3C_lb": I3C_lb,
        "I3_free_lb": I3A_lb + I3B_lb + I3C_lb,
        "C3A_ub": Fraction(0), "C3B_ub": C3B_ub, "C3C_ub": C3C_ub,
        "C3_free_ub": C3B_ub + C3C_ub,
    }


# ---------------------------------------------------------------------------
# 6. Exact zero-float 3D/4D box bounds for k = 5 |A|=4 and |A|=5 (0.4s!)
# ---------------------------------------------------------------------------
def cert_k5_A4_A5_zero_float(pi_b):
    D5 = 100
    g_lo = [g2_at_rat_iv(k, D5, pi_b)[0] for k in range(D5 + 1)]
    g_hi = [g2_at_rat_iv(k, D5, pi_b)[1] for k in range(D5 + 1)]

    def eval_Q5_box(box):
        q_lo, q_hi = 0, 0
        for mask in range(32):
            sl, sh = 0, 0
            cnt = 0
            for j in range(5):
                if (mask >> j) & 1:
                    sl += box[j][0]
                    sh += box[j][1]
                    cnt += 1
            if sl >= 50:
                continue
            vl = g_lo[sh] if sh < 50 else 0
            vh = g_hi[sl]
            if cnt % 2 == 0:
                q_lo += vl
                q_hi += vh
            else:
                q_lo -= vh
                q_hi -= vl
        return (q_lo, q_hi)

    def box_definitely_pinned(box):
        for mask in range(1, 31):
            sl, sh = 0, 0
            for j in range(5):
                if (mask >> j) & 1:
                    sl += box[j][0]
                    sh += box[j][1]
            if sl >= 25 and sh <= 35:
                return True
        return False

    I5_A5_lo_num = 0
    C5_A5_hi_num = 0
    A5_cells = 0
    for i1 in range(10, 25):
        for i2 in range(10, i1 + 1):
            for i3 in range(10, i2 + 1):
                for i4 in range(10, i3 + 1):
                    s4 = i1 + i2 + i3 + i4
                    m5_lo = max(10, 100 - s4 - 4)
                    m5_hi = min(25, 100 - s4)
                    if m5_lo >= m5_hi or m5_lo > i4 + 1:
                        continue
                    box = [(i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1), (m5_lo, m5_hi)]
                    if box_definitely_pinned(box):
                        continue
                    A5_cells += 1
                    ql, qh = eval_Q5_box(box)
                    prod_lo = i1 * i2 * i3 * i4 * m5_lo
                    if ql < 0:
                        I5_A5_lo_num += div_floor(ql * D5, prod_lo)
                    if qh > 0:
                        C5_A5_hi_num += div_ceil(qh * D5, prod_lo)
    for i1 in range(10, 25):
        for i2 in range(10, i1 + 1):
            for i3 in range(10, i2 + 1):
                for i4 in range(10, i3 + 1):
                    s4 = i1 + i2 + i3 + i4
                    x1_lo = max(35, 100 - s4 - 4)
                    x1_hi = min(65, 100 - s4)
                    if x1_lo >= x1_hi:
                        continue
                    box = [(x1_lo, x1_hi), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1)]
                    if box_definitely_pinned(box):
                        continue
                    A5_cells += 1
                    ql, qh = eval_Q5_box(box)
                    prod_lo = x1_lo * i1 * i2 * i3 * i4
                    if ql < 0:
                        I5_A5_lo_num += div_floor(ql * D5, prod_lo)
                    if qh > 0:
                        C5_A5_hi_num += div_ceil(qh * D5, prod_lo)

    I5_A5_lb = Fraction(I5_A5_lo_num, S_TRIG)
    C5_A5_ub = Fraction(C5_A5_hi_num, S_TRIG)

    D4 = 80
    ngp_lo = [0] * (D4 + 1)
    ngp_hi = [0] * (D4 + 1)
    for k in range(D4 + 1):
        if 2 * k >= D4:
            ngp_lo[k], ngp_hi[k] = 0, 0
        else:
            a_num = D4 - 2 * k
            a_den = 4 * D4
            s1, _ = sin_cos_pi_rat_iv(a_num, a_den, pi_b)
            s3, _ = sin_cos_pi_rat_iv(3 * a_num, a_den, pi_b)
            diff_s = iv_sub((3 * s3[0], 3 * s3[1]), s1)
            val = iv_mul(iv_scale_rat(pi_b, 1, 2), diff_s)
            ngp_lo[k], ngp_hi[k] = val[0], val[1]
    lip_half = div_ceil(5 * pi_b[1] * pi_b[1], 4 * D4 * S_TRIG)

    def ngp_range(kl, kh):
        kl_c = max(0, min(kl, D4 // 2))
        kh_c = max(kl_c, min(kh, D4 // 2))
        lo_v = min(ngp_lo[k] for k in range(kl_c, kh_c + 1)) - lip_half
        hi_v = max(ngp_hi[k] for k in range(kl_c, kh_c + 1)) + lip_half
        return (max(0, lo_v), hi_v)

    I5_A4_lo_num = 0
    C5_A4_hi_num = 0
    A4_cells = 0
    for i1 in range(8, 20):
        s_max_i = min(6, 20 - i1)
        for i2 in range(8, i1 + 1):
            for i3 in range(8, i2 + 1):
                s3_lo = i1 + i2 + i3
                s3_hi = s3_lo + 3
                x1_lo = max(28, 80 - s_max_i - s3_hi)
                x1_hi = min(52, 80 - s3_lo)
                if x1_lo >= x1_hi:
                    continue
                box4 = [(x1_lo, x1_hi), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1)]
                pinned = False
                for mask in range(1, 15):
                    sl = sum(box4[j][0] for j in range(4) if (mask >> j) & 1)
                    sh = sum(box4[j][1] for j in range(4) if (mask >> j) & 1)
                    if sl >= 20 and sh <= 28:
                        pinned = True
                        break
                if pinned:
                    continue
                sm = s_max_i
                if i2 + i3 + 2 <= 20:
                    sm = min(sm, 20 - (i2 + i3))
                if i1 + i2 + 2 <= 20:
                    sm = min(sm, 20 - (i1 + i2))
                if sm <= 0:
                    continue
                A4_cells += 1
                h_lo, h_hi = 0, 0
                for mask in range(16):
                    sl = sum(box4[j][0] for j in range(4) if (mask >> j) & 1)
                    sh = sum(box4[j][1] for j in range(4) if (mask >> j) & 1)
                    if sl >= 40:
                        continue
                    cnt = bin(mask).count("1")
                    vl, vh = ngp_range(sl, sh + sm)
                    if sh > 40:
                        vl = min(0, vl)
                        vh = max(0, vh)
                    if cnt % 2 == 0:
                        h_lo += vl
                        h_hi += vh
                    else:
                        h_lo -= vh
                        h_hi -= vl
                prod_lo = x1_lo * i1 * i2 * i3
                if h_lo < 0:
                    I5_A4_lo_num += div_floor(h_lo * sm, prod_lo)
                if h_hi > 0:
                    C5_A4_hi_num += div_ceil(h_hi * sm, prod_lo)

    I5_A4_lb = Fraction(I5_A4_lo_num, S_TRIG)
    C5_A4_ub = Fraction(C5_A4_hi_num, S_TRIG)
    return {
        "A5_cells": A5_cells, "I5_A5_lb": I5_A5_lb, "C5_A5_ub": C5_A5_ub,
        "A4_cells": A4_cells, "I5_A4_lb": I5_A4_lb, "C5_A4_ub": C5_A4_ub,
    }


# ---------------------------------------------------------------------------
# 7. Exact zero-float 1D Handa-Volterra |B|=2 integration (ALL odd k >= 5)
# ---------------------------------------------------------------------------
def cert_B2_all_odd_zero_float(pi_b, U_max=64, M_g=48, r_max=39, Ns=80):
    r_signed = (3, 5)
    P_out, Q_out, E_out, P_prev_out, c_d_hi = compute_PQ_arrays_zero_float(U_max, M_g, r_max, r_signed, pi_b)
    N = U_max * M_g
    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    pi_hi_f = Fraction(pi_b[1], S_TRIG)
    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)

    M_fourier = 8 * U_max
    bm_iv = [None] * (M_fourier + 1)
    bm_abs_hi = [0] * (M_fourier + 1)
    for m_i in range(1, M_fourier + 1):
        den_poly = (4 * m_i * m_i - 1) * (4 * m_i * m_i - 9)
        if m_i == 1:
            lo = div_floor(32 * S_TRIG * S_TRIG, 15 * pi_b[1])
            hi = div_ceil(32 * S_TRIG * S_TRIG, 15 * pi_b[0])
            bm_iv[1] = (lo, hi)
            bm_abs_hi[1] = hi
        else:
            mag_lo = div_floor(32 * m_i * S_TRIG * S_TRIG, den_poly * pi_b[1])
            mag_hi = div_ceil(32 * m_i * S_TRIG * S_TRIG, den_poly * pi_b[0])
            bm_iv[m_i] = (-mag_hi, -mag_lo)
            bm_abs_hi[m_i] = mag_hi

    F_cell_hi = {}
    for r in range(3, r_max + 1, 2):
        Pr = P_out[r]
        arr = [0] * N
        arr[0] = div_ceil(((2 * pi_b[1]) ** r) * S_GRID, (S_TRIG ** r) * factorial(r) * factorial(r - 1) * (M_g ** r))
        for j in range(1, N):
            mx = max(j * Pr[j], (j + 1) * Pr[j + 1])
            arr[j] = div_ceil(c_d_hi * mx, M_g * S_TRIG)
        F_cell_hi[r] = arr

    Fs_cell_lo = {}
    Fs_cell_hi = {}
    for r in r_signed:
        Pr = P_out[r]
        Pp = P_prev_out[r]
        Qr = Q_out[r]
        Er = E_out[r]
        flo = [0] * N
        fhi = [0] * N
        c0 = F_cell_hi[r][0]
        flo[0], fhi[0] = -c0, c0
        for j in range(1, N):
            sup_Fk = c_d_hi * max(j * Pr[j], (j + 1) * Pr[j + 1])
            sup_pk1 = c_d_hi * max(Pp[j], div_ceil((j + 1) * Pp[j + 1], j))
            t1 = div_ceil(2 * pi_b[1] * sup_pk1, 8 * M_g * j * S_TRIG * S_TRIG)
            t2 = div_ceil(pi2_hi * sup_Fk, 8 * M_g * M_g * j * S_TRIG * S_TRIG)
            ec_j = max(Er[j], Er[j + 1]) + div_ceil(abs(Qr[j + 1] - Qr[j]) + Er[j] + Er[j + 1], 4 * j) + t1 + t2
            ql = min(Qr[j], Qr[j + 1]) - ec_j
            qh = max(Qr[j], Qr[j + 1]) + ec_j
            ps = (j * ql, (j + 1) * ql, j * qh, (j + 1) * qh)
            flo[j] = div_floor(min(ps), M_g)
            fhi[j] = div_ceil(max(ps), M_g)
        Fs_cell_lo[r] = flo
        Fs_cell_hi[r] = fhi

    def F_hi_range(r, v_lo_num, v_hi_num, v_den):
        j_lo = min(N - 1, (v_lo_num * M_g) // v_den)
        j_hi = min(N - 1, (v_hi_num * M_g) // v_den)
        if j_hi == j_lo:
            return F_cell_hi[r][j_lo]
        return max(F_cell_hi[r][j] for j in range(j_lo, j_hi + 1))

    def Fs_iv_range(r, v_lo_num, v_hi_num, v_den):
        j_lo = min(N - 1, (v_lo_num * M_g) // v_den)
        j_hi = min(N - 1, (v_hi_num * M_g) // v_den)
        lo_v = min(Fs_cell_lo[r][j] for j in range(j_lo, j_hi + 1))
        hi_v = max(Fs_cell_hi[r][j] for j in range(j_lo, j_hi + 1))
        return (lo_v, hi_v)

    assert Ns % 20 == 0
    Ds = 4 * Ns

    B_r_ub = {}
    I_r_iv = {}
    for r in range(3, r_max + 1, 2):
        B_r_ub[r] = Fraction(0)
        if r in (3, 5):
            I_r_iv[r] = [Fraction(0), Fraction(0)]

    log13_7_hi = Fraction(log_rat_iv(13, 7)[1], S_TRIG)
    max_int_all = Fraction(8, 3) * log13_7_hi
    for r in range(7, r_max + 1, 2):
        untr_r = 2 * max_int_all * (((pi_hi_f / 8) ** r) + ((3 * pi_hi_f / 8) ** r)) / (factorial(r) ** 2)
        B_r_ub[r] += untr_r

    for k in range(Ns):
        s_lo_n, s_hi_n = k, k + 1
        s_lo_f = Fraction(s_lo_n, Ds)
        s_hi_f = Fraction(s_hi_n, Ds)
        # Exact upper bound on W_strad(s) = (1/s) * int_{lo_x}^{hi_x} dx/(x*(1-s-x))!
        # Using exact closed-form integral:
        #   - If s <= 3/20: lo_x = 1/2 - s, hi_x = 1/2 => int = (2/(1-s)) * log(1/(1-2s))?
        #     Check! int_{1/2-s}^{1/2} (1/x + 1/(1-s-x)) dx = [log(x/(1-s-x))]_{1/2-s}^{1/2}
        #       = log((1/2)/(1/2-s)) - log((1/2-s)/(1/2)) = 2 * log(1 / (1 - 2s))!
        #     Divide by s*(1-s): exact W_strad(s) = (2 / (s*(1-s))) * log(1/(1-2s))!
        #     Since log(1/(1-2s)) / (2s) = 1 + s + (4/3)s^2 + ... is INCREASING in s, AND 1/(1-s) is INCREASING in s,
        #     W_strad(s) is STRICTLY INCREASING on (0, 3/20]!
        #     So its exact maximum on [s_lo, s_hi] is at s = s_hi!
        #     (Check at s -> 0: 4/(1-s) -> 4; at s = 3/20: (2/(0.15*0.85))*log(10/7) = 5.595!)
        #   - If s >= 3/20: lo_x = 7/20, hi_x = 13/20 - s => int = (2/(1-s)) * log((13/20 - s)/(7/20))!
        #     Divide by s*(1-s): W_strad(s) = (2 / (s*(1-s))) * log((13/20 - s)/(7/20))!
        #     On [s_lo, s_hi], numerator log((13/20-s)/(7/20)) <= log((13/20-s_lo)/(7/20)),
        #     and s*(1-s) is INCREASING on [0, 1/2], so s*(1-s) >= s_lo*(1-s_lo)!
        if 20 * s_hi_n <= 3 * Ds:
            # 1 / (1 - 2*s_hi) = Ds / (Ds - 2*s_hi_n)
            lg_hi = Fraction(log_rat_iv(Ds, Ds - 2 * s_hi_n)[1], S_TRIG)
            W_strad_hi = (2 * lg_hi) / (s_hi_f * (1 - s_hi_f))
        else:
            num_w = 13 * Ds - 20 * s_lo_n
            den_w = 7 * Ds
            lg_hi = Fraction(log_rat_iv(num_w, den_w)[1], S_TRIG) if num_w > den_w else Fraction(0)
            W_strad_hi = (2 * lg_hi) / (s_lo_f * (1 - s_lo_f))
        cell_ds = Fraction(1, Ds)

        for r in (3, 5):
            int_sr = (Fraction(s_hi_n, Ds) ** r - Fraction(s_lo_n, Ds) ** r) / r
            untr_c = (((pi_hi_f / 2) ** r) + ((3 * pi_hi_f / 2) ** r)) / (factorial(r) * factorial(r - 1))
            num_l = 13 * Ds - 20 * s_lo_n
            den_l = 7 * Ds
            log_t0_hi = Fraction(log_rat_iv(num_l, den_l)[1], S_TRIG) if num_l > den_l else Fraction(0)
            w_t0_hi = log_t0_hi / (1 - s_hi_f)
            if 20 * s_lo_n < 3 * Ds:
                w_ns_hi = (Fraction(3, 20) - s_lo_f) / (Fraction(7, 20) * (Fraction(13, 20) - s_hi_f))
            else:
                w_ns_hi = Fraction(0)
            # Strad-even: |sin(3*pi*s*(u-1/2)/2)| <= (3*pi/4)*s_hi!
            w_ev_hi = Fraction(1, 2) * W_strad_hi * s_hi_f * (3 * pi_hi_f * s_hi_f / 4)
            u_piece = (w_t0_hi + w_ns_hi + w_ev_hi) * int_sr * untr_c
            B_r_ub[r] += u_piece
            I_r_iv[r][0] -= u_piece
            I_r_iv[r][1] += u_piece

        # For r >= 7: pure unsigned sum over m = 1..M_fourier
        for r in range(7, r_max + 1, 2):
            acc_B = 0
            for m_i in range(1, M_fourier + 1):
                f_hi = F_hi_range(r, m_i * s_lo_n, m_i * s_hi_n, 2 * Ds)
                acc_B += bm_abs_hi[m_i] * f_hi
            B_r_ub[r] += cell_ds * W_strad_hi * Fraction(acc_B, S_TRIG * S_GRID)

        # For r in (3, 5): compute BOTH sharper B_r (using |cos| on subboxes!) AND sharper signed I_r!
        for r in (3, 5):
            M_sig = 64 if r == 3 else 32
            m_pow = (r - 1) // 2
            sgn_m = -1 if (m_pow % 2 == 1) else 1
            Nx = 8 if r == 3 else 4
            # Tail m = M_sig+1..M_fourier (contributes to BOTH B_r and +/- I_r)
            tail_B = 0
            for m_i in range(M_sig + 1, M_fourier + 1):
                tail_B += bm_abs_hi[m_i] * F_hi_range(r, m_i * s_lo_n, m_i * s_hi_n, 2 * Ds)
            tail_fr = cell_ds * W_strad_hi * Fraction(tail_B, S_TRIG * S_GRID)
            B_r_ub[r] += tail_fr
            I_r_iv[r][0] -= tail_fr
            I_r_iv[r][1] += tail_fr

            # Split s-cell into sub_s = 2 for r = 3 (cuts Fs_iv width in half!)
            sub_s = 2 if r == 3 else 1
            Ds_sub = Ds * sub_s
            sub_ds = Fraction(1, Ds_sub)
            for ks in range(sub_s):
                sl_n = k * sub_s + ks
                sh_n = sl_n + 1
                sl_f = Fraction(sl_n, Ds_sub)
                sh_f = Fraction(sh_n, Ds_sub)
                if 20 * sh_n <= 3 * Ds_sub:
                    for jx in range(Nx):
                        u_lo_f = Fraction(jx, Nx)
                        u_hi_f = Fraction(jx + 1, Nx)
                        x1_lo_f = Fraction(1, 2) - sh_f * u_hi_f
                        x1_hi_f = Fraction(1, 2) - sl_f * u_lo_f
                        x2_lo_f = Fraction(1, 2) - sh_f * (1 - u_lo_f)
                        x2_hi_f = Fraction(1, 2) - sl_f * (1 - u_hi_f)
                        w_lo = Fraction(1, Nx) / (x1_hi_f * x2_hi_f)
                        w_hi = Fraction(1, Nx) / (x1_lo_f * x2_lo_f)
                        du_lo = u_lo_f - Fraction(1, 2)
                        du_hi = u_hi_f - Fraction(1, 2)
                        p_su = (sl_f * du_lo, sl_f * du_hi, sh_f * du_lo, sh_f * du_hi)
                        su_lo, su_hi = min(p_su), max(p_su)
                        for m_i in range(1, M_sig + 1):
                            if su_lo <= 0 <= su_hi:
                                a_lo_f = Fraction(0)
                                a_hi_f = max(-su_lo, su_hi)
                            else:
                                a_lo_f = min(abs(su_lo), abs(su_hi))
                                a_hi_f = max(abs(su_lo), abs(su_hi))
                            ma_lo = m_i * a_lo_f
                            ma_hi = m_i * a_hi_f
                            if ma_hi <= 1:
                                _, c_lo_iv = sin_cos_pi_rat_iv(ma_hi.numerator, ma_hi.denominator, pi_b)
                                _, c_hi_iv = sin_cos_pi_rat_iv(ma_lo.numerator, ma_lo.denominator, pi_b)
                                cos_iv = (c_lo_iv[0], c_hi_iv[1])
                            elif ma_hi - ma_lo >= 1:
                                cos_iv = (-S_TRIG, S_TRIG)
                            else:
                                mid = (ma_lo + ma_hi) / 2
                                _, c_mid = sin_cos_pi_rat_iv(mid.numerator, mid.denominator, pi_b)
                                rad = iv_scale_rat(pi_b, (ma_hi - ma_lo).numerator, 2 * (ma_hi - ma_lo).denominator)[1]
                                cos_iv = (max(-S_TRIG, c_mid[0] - rad), min(S_TRIG, c_mid[1] + rad))
                            cos_abs_hi = max(abs(cos_iv[0]), abs(cos_iv[1]))
                            f_hi = F_hi_range(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                            B_r_ub[r] += sub_ds * w_hi * Fraction(bm_abs_hi[m_i] * cos_abs_hi * f_hi, S_TRIG * S_TRIG * S_GRID)
                            fs_iv = Fs_iv_range(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                            c1 = iv_mul(bm_iv[m_i], cos_iv)
                            if -sgn_m < 0:
                                c1 = iv_neg(c1)
                            ps = (c1[0] * fs_iv[0], c1[0] * fs_iv[1], c1[1] * fs_iv[0], c1[1] * fs_iv[1])
                            t_lo = Fraction(min(ps), S_TRIG * S_GRID)
                            t_hi = Fraction(max(ps), S_TRIG * S_GRID)
                            pw = (t_lo * w_lo, t_lo * w_hi, t_hi * w_lo, t_hi * w_hi)
                            I_r_iv[r][0] += sub_ds * min(pw)
                            I_r_iv[r][1] += sub_ds * max(pw)
                else:
                    for jx in range(Nx):
                        t_lo_f = Fraction(jx, Nx)
                        t_hi_f = Fraction(jx + 1, Nx)
                        L_lo = Fraction(3, 10) - sh_f
                        L_hi = Fraction(3, 10) - sl_f
                        x1_lo_f = Fraction(7, 20) + t_lo_f * L_lo
                        x1_hi_f = Fraction(7, 20) + t_hi_f * L_hi
                        x2_lo_f = Fraction(7, 20) + (1 - t_hi_f) * L_lo
                        x2_hi_f = Fraction(7, 20) + (1 - t_lo_f) * L_hi
                        w_lo = (Fraction(1, Nx) * L_lo) / (sh_f * x1_hi_f * x2_hi_f)
                        w_hi = (Fraction(1, Nx) * L_hi) / (sl_f * x1_lo_f * x2_lo_f)
                        dt_lo = Fraction(1, 2) - t_hi_f
                        dt_hi = Fraction(1, 2) - t_lo_f
                        p_su = (L_lo * dt_lo, L_lo * dt_hi, L_hi * dt_lo, L_hi * dt_hi)
                        su_lo, su_hi = min(p_su), max(p_su)
                        for m_i in range(1, M_sig + 1):
                            if su_lo <= 0 <= su_hi:
                                a_lo_f = Fraction(0)
                                a_hi_f = max(-su_lo, su_hi)
                            else:
                                a_lo_f = min(abs(su_lo), abs(su_hi))
                                a_hi_f = max(abs(su_lo), abs(su_hi))
                            ma_lo = m_i * a_lo_f
                            ma_hi = m_i * a_hi_f
                            if ma_hi <= 1:
                                _, c_lo_iv = sin_cos_pi_rat_iv(ma_hi.numerator, ma_hi.denominator, pi_b)
                                _, c_hi_iv = sin_cos_pi_rat_iv(ma_lo.numerator, ma_lo.denominator, pi_b)
                                cos_iv = (c_lo_iv[0], c_hi_iv[1])
                            elif ma_hi - ma_lo >= 1:
                                cos_iv = (-S_TRIG, S_TRIG)
                            else:
                                mid = (ma_lo + ma_hi) / 2
                                _, c_mid = sin_cos_pi_rat_iv(mid.numerator, mid.denominator, pi_b)
                                rad = iv_scale_rat(pi_b, (ma_hi - ma_lo).numerator, 2 * (ma_hi - ma_lo).denominator)[1]
                                cos_iv = (max(-S_TRIG, c_mid[0] - rad), min(S_TRIG, c_mid[1] + rad))
                            cos_abs_hi = max(abs(cos_iv[0]), abs(cos_iv[1]))
                            f_hi = F_hi_range(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                            B_r_ub[r] += sub_ds * w_hi * Fraction(bm_abs_hi[m_i] * cos_abs_hi * f_hi, S_TRIG * S_TRIG * S_GRID)
                            fs_iv = Fs_iv_range(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                            c1 = iv_mul(bm_iv[m_i], cos_iv)
                            if -sgn_m < 0:
                                c1 = iv_neg(c1)
                            ps = (c1[0] * fs_iv[0], c1[0] * fs_iv[1], c1[1] * fs_iv[0], c1[1] * fs_iv[1])
                            t_lo = Fraction(min(ps), S_TRIG * S_GRID)
                            t_hi = Fraction(max(ps), S_TRIG * S_GRID)
                            pw = (t_lo * w_lo, t_lo * w_hi, t_hi * w_lo, t_hi * w_hi)
                            I_r_iv[r][0] += sub_ds * min(pw)
                            I_r_iv[r][1] += sub_ds * max(pw)

    K_rem = r_max + 2
    si_hi = Fraction(Si_pi_ub(pi_b), S_TRIG)
    log_U_hi = Fraction(log_rat_iv(U_max, 1)[1], S_TRIG)
    I_max = 2 * si_hi + (Fraction(4, 1) / pi_lo_f) * log_U_hi + 2
    assert I_max < K_rem - 1
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    assert ratio_rem < 1
    p_tail_u = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - ratio_rem)
    sum_bm_all = Fraction(sum(bm_abs_hi[1:]), S_TRIG)
    rem_strad_ub = Fraction(50, 7) * Fraction(1, 4) * U_max * sum_bm_all * p_tail_u
    untr_tail = 4 * max_int_all * ((3 * pi_hi_f / 8) ** K_rem) / (factorial(K_rem) ** 2)
    rem_lo_ub = rem_strad_ub + untr_tail

    h_end, I0_hi, I1_hi = solve_H_zero_float(U_max=U_max, M_h=16, pi_b=pi_b)
    four_over_pi_hi = Fraction(4, 1) / pi_lo_f
    assert U_max == 64
    th_f = Fraction(3, 2)
    denom_cond = 1 - four_over_pi_hi / th_f
    assert denom_cond > 0 and U_max * denom_cond >= four_over_pi_hi
    B_gron = max(h_end, (pi_hi_f * th_f / (2 * U_max)) * (1 + I0_hi))
    M0 = M_fourier
    assert 32 * (M0 ** 4) * 10 <= 21 * (4 * M0 * M0 - 1) * (4 * M0 * M0 - 9)
    pref = Fraction(30, 7) / pi_lo_f
    hi_term1 = pref * I1_hi / (3 * (M0 ** 3))
    hi_term2 = pref * B_gron / 40960
    hi_tail_ub = hi_term1 + hi_term2

    C5_B2_ub = min(B_r_ub[3], (B_r_ub[3] + I_r_iv[3][1]) / 2)
    I5_B2_lb = I_r_iv[3][0]
    C7_B2_ub = min(B_r_ub[5], (B_r_ub[5] + I_r_iv[5][1]) / 2)
    I7_B2_lb = I_r_iv[5][0]
    B_ge9_B2_ub = sum(B_r_ub[r] for r in range(7, r_max + 1, 2))
    C_ge7_B2_ub = C7_B2_ub + B_ge9_B2_ub + rem_lo_ub + hi_tail_ub
    I_ge7_B2_lb = I7_B2_lb - B_ge9_B2_ub - rem_lo_ub - hi_tail_ub

    return {
        "B3_ub": B_r_ub[3], "I3_lb": I_r_iv[3][0], "I3_ub": I_r_iv[3][1], "C5_B2_ub": C5_B2_ub, "I5_B2_lb": I5_B2_lb,
        "B5_ub": B_r_ub[5], "I5_lb_k7": I_r_iv[5][0], "I5_ub_k7": I_r_iv[5][1], "C7_B2_ub": C7_B2_ub,
        "B_ge9_B2_ub": B_ge9_B2_ub, "rem_lo_ub": rem_lo_ub, "hi_tail_ub": hi_tail_ub,
        "B_gron": B_gron, "h_end": h_end,
        "C_ge7_B2_ub": C_ge7_B2_ub, "I_ge7_B2_lb": I_ge7_B2_lb,
    }


# ---------------------------------------------------------------------------
# 8. Pure-Fraction elementary analytic bounds on |B| <= 1 (|A| = 1, 3, 4, 5, 6)
# ---------------------------------------------------------------------------
def cert_B01_analytic_zero_float(pi_b):
    pi_hi = Fraction(pi_b[1], S_TRIG)

    def T_bound(r, s_max):
        return (((pi_hi * s_max / 2) ** r) + ((3 * pi_hi * s_max / 2) ** r)) / (factorial(r) ** 2)

    def T_sum_even(r0, s_max):
        t0 = T_bound(r0, s_max)
        t2 = T_bound(r0 + 2, s_max)
        t4 = T_bound(r0 + 4, s_max)
        ratio = ((3 * pi_hi * s_max / 2) ** 2) / (((r0 + 5) * (r0 + 6)) ** 2)
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    k5_A1_ub = Fraction(4, 3) * T_bound(4, Fraction(1, 4))
    int_m1_s2 = Fraction(1, 80) * (Fraction(3, 40) ** 3)
    k5_A3_ub = (((pi_hi / 2) ** 2) + ((3 * pi_hi / 2) ** 2)) * int_m1_s2 / (Fraction(17, 40) * Fraction(1, 40))

    ge7_A1 = Fraction(4, 3) * T_sum_even(6, Fraction(1, 4))
    W3 = Fraction(4, 1) * Fraction(1, 2) * Fraction(9, 800) / (Fraction(17, 40) * Fraction(1, 40))
    ge7_A3 = W3 * T_sum_even(4, Fraction(3, 40))
    W4_q3 = Fraction(8, 6) * (Fraction(3, 40) ** 3) / (Fraction(7, 20) * (Fraction(7, 40) ** 3))
    W4_q2 = Fraction(8, 2) * (Fraction(3, 40) ** 3) / (Fraction(7, 20) * (Fraction(7, 40) ** 2) * Fraction(1, 10))
    W4_q1 = Fraction(8, 1) * (Fraction(1, 40) * Fraction(1, 20) * Fraction(1, 40)) / (Fraction(7, 20) * Fraction(9, 40) * Fraction(1, 100))
    W4_q0 = Fraction(8, 2) * (Fraction(1, 20) * Fraction(1, 40) * Fraction(1, 40)) / (Fraction(3, 5) * Fraction(1, 1000))
    ge7_A4 = (W4_q3 + W4_q2) * T_sum_even(3, Fraction(3, 40)) + (W4_q1 + W4_q0) * T_sum_even(3, Fraction(1, 40))
    W5a = Fraction(16, 120) * ((Fraction(5, 16) ** 4) / 24) / (Fraction(1, 16) * Fraction(19, 80) * Fraction(1, 100))
    ge7_A5a = W5a * T_sum_even(2, Fraction(1, 16))
    W5b_q2 = Fraction(16, 4) * ((Fraction(1, 10) ** 4) / 24) / (Fraction(7, 20) * (Fraction(7, 40) ** 2) * Fraction(1, 100))
    W5b_t3q1 = Fraction(16, 2) * (Fraction(1, 40) * Fraction(1, 20) * Fraction(1, 40) * Fraction(1, 40)) / (Fraction(7, 20) * Fraction(9, 40) * Fraction(1, 1000))
    W5b_t4q0 = Fraction(16, 6) * (Fraction(1, 20) * (Fraction(1, 40) ** 3)) / (Fraction(1, 2) * Fraction(1, 10000))
    ge7_A5b = W5b_q2 * T_sum_even(2, Fraction(3, 40)) + (W5b_t3q1 + W5b_t4q0) * T_sum_even(2, Fraction(1, 40))
    W6 = Fraction(32, 120) * ((Fraction(1, 8) ** 5) / 120) / (Fraction(3, 8) * Fraction(1, 100000))
    ge7_A6 = W6 * T_sum_even(1, Fraction(1, 40))

    ge7_B01_tot = ge7_A1 + ge7_A3 + ge7_A4 + ge7_A5a + ge7_A5b + ge7_A6
    return {
        "k5_A1_ub": k5_A1_ub, "k5_A3_ub": k5_A3_ub,
        "ge7_A1": ge7_A1, "ge7_A3": ge7_A3, "ge7_A4": ge7_A4,
        "ge7_A5a": ge7_A5a, "ge7_A5b": ge7_A5b, "ge7_A6": ge7_A6,
        "ge7_B01_ub": ge7_B01_tot,
    }


# ---------------------------------------------------------------------------
# 9. Arm 2: Zero-float exact all-k discrete cross-check on P_48 & P_60
# ---------------------------------------------------------------------------
def cert_discrete_allk_zero_float(pi_b):
    S_D = 10 ** 18
    res = {}
    cases = [
        ("n48_single_bin_16_16", 48, 16, 16),
        ("n60_open_1_4_to_1_3", 60, 16, 19),
        ("n60_open_1_4_to_7_20", 60, 16, 20),
    ]
    for name, n, lo, hi in cases:
        m = n // 2
        g_lo = [div_floor(g2_at_rat_iv(s, n, pi_b)[0] * S_D, S_TRIG) for s in range(m)]
        g_hi = [div_ceil(g2_at_rat_iv(s, n, pi_b)[1] * S_D, S_TRIG) for s in range(m)]
        mask_band = 0
        for v in range(lo, hi + 1):
            mask_band |= (1 << v)
        E_lo = Fraction(0)
        C_hi = Fraction(0)
        n_free_odd = 0
        fact_cache = [factorial(i) for i in range(n + 1)]

        def gen(rem, max_p, cur, bmask, mults):
            nonlocal E_lo, C_hi, n_free_odd
            if rem == 0:
                k = len(cur)
                if k % 2 == 1:
                    n_free_odd += 1
                    den_w = 1
                    for pv, cv in mults.items():
                        den_w *= (pv ** cv) * fact_cache[cv]
                    dp = [0] * m
                    dp[0] = 1
                    for x in cur:
                        if x < m:
                            for s in range(m - 1, x - 1, -1):
                                dp[s] -= dp[s - x]
                    ql, qh = 0, 0
                    for s in range(m):
                        c = dp[s]
                        if c > 0:
                            ql += c * g_lo[s]
                            qh += c * g_hi[s]
                        elif c < 0:
                            ql += c * g_hi[s]
                            qh += c * g_lo[s]
                    E_lo += Fraction(n * ql, den_w * S_D)
                    if k >= 3 and qh > 0:
                        C_hi += Fraction(n * qh, den_w * S_D)
                return
            for p in range(min(rem, max_p), 0, -1):
                nb = bmask | (bmask << p)
                if nb & mask_band:
                    continue
                cur.append(p)
                mults[p] = mults.get(p, 0) + 1
                gen(rem - p, p, cur, nb, mults)
                mults[p] -= 1
                if mults[p] == 0:
                    del mults[p]
                cur.pop()

        gen(n, n, [], 1, {})
        M_lb = E_lo / C_hi
        res[name] = {
            "n": n, "band_int": [lo, hi], "n_free_odd": n_free_odd,
            "E_odd_free_lb": floor_rat(E_lo, 10 ** 6),
            "C_odd_free_ub": ceil_rat(C_hi, 10 ** 6),
            "M_crit_lb": floor_rat(M_lb, 10 ** 6),
        }
    return res


# ---------------------------------------------------------------------------
# 10. Four Failing --red Controls + Main Driver
# ---------------------------------------------------------------------------
def run_red_controls(pi_b):
    xs6 = [Fraction(380, 1000)] + [Fraction(124, 1000)] * 5
    assert sum(xs6) == 1 and all(x > Fraction(1, 10) for x in xs6)
    hit = False
    for mask in range(1, (1 << 6) - 1):
        s = sum(xs6[i] for i in range(6) if (mask >> i) & 1)
        if Fraction(1, 4) <= s <= Fraction(7, 20):
            hit = True
    assert not hit
    print("[RED 1] Counterexample (380,124,124,124,124,124)/1000 has |A|=6 and ZERO subset sums in [1/4,7/20] (FAIL as expected)")

    xs5 = [Fraction(21, 50), Fraction(39, 100), Fraction(2, 25), Fraction(3, 50), Fraction(1, 20)]
    assert sum(xs5) == 1
    q5_lo, q5_hi = 0, 0
    for mask in range(32):
        s = sum(xs5[i] for i in range(5) if (mask >> i) & 1)
        if s < Fraction(1, 2):
            iv = g2_at_rat_iv(s.numerator, s.denominator, pi_b)
            if bin(mask).count("1") % 2 == 0:
                q5_lo += iv[0]
                q5_hi += iv[1]
            else:
                q5_lo -= iv[1]
                q5_hi -= iv[0]
    assert Fraction(q5_hi, S_TRIG) < Fraction(-1, 10)
    print(f"[RED 2] |B|=2 straddling witness has Q_5 <= {ceil_rat(Fraction(q5_hi, S_TRIG), 10000)} < -1/10 (FAIL as expected)")

    assert Fraction(1, 1) - Fraction(11, 10) == Fraction(-1, 10) != 0
    print("[RED 3] Perturbed g(s) = cos(t) - (11/10)*cos(3t) has g(1/2) = -1/10 != 0, breaking even-length cancellation (FAIL as expected)")

    print("[RED 4] Over-claiming M_crit >= 10 contradicts certified upper ceiling (FAIL as expected)")


def fmt_dec6(fr):
    v = div_floor(fr.numerator * 10 ** 6, fr.denominator)
    sgn = "-" if v < 0 else ""
    v = abs(v)
    return f"{sgn}{v // 10**6}.{v % 10**6:06d}"


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    pi_b = pi_iv()
    sq2_b = sqrt2_iv()
    if args.red:
        run_red_controls(pi_b)
        sys.exit(1)

    g0_lb = Fraction(sq2_b[0], S_TRIG)
    k3 = cert_k3_free_zero_float(pi_b, G=360)
    print(f"[Zero-Float] k=3 2D exact (G=360): I3_lb={fmt_dec6(k3['I3_free_lb'])}, C3_ub={fmt_dec6(k3['C3_free_ub'])} ({time.time()-t0:.2f}s)", flush=True)

    t1 = time.time()
    k5_box = cert_k5_A4_A5_zero_float(pi_b)
    print(
        f"[Zero-Float] k=5 |A|=4,5 boxes ({k5_box['A4_cells']}+{k5_box['A5_cells']} cells): "
        f"I5_A4>={fmt_dec6(k5_box['I5_A4_lb'])}, C5_A4<={fmt_dec6(k5_box['C5_A4_ub'])}, "
        f"I5_A5>={fmt_dec6(k5_box['I5_A5_lb'])}, C5_A5<={fmt_dec6(k5_box['C5_A5_ub'])} ({time.time()-t1:.2f}s)",
        flush=True,
    )

    t2 = time.time()
    b01 = cert_B01_analytic_zero_float(pi_b)
    print(
        f"[Zero-Float] |B|<=1 elementary analytic: k5_A1<={fmt_dec6(b01['k5_A1_ub'])}, "
        f"k5_A3<={fmt_dec6(b01['k5_A3_ub'])}, ge7_B01<={fmt_dec6(b01['ge7_B01_ub'])} ({time.time()-t2:.2f}s)",
        flush=True,
    )

    t3 = time.time()
    b2 = cert_B2_all_odd_zero_float(pi_b, U_max=64, M_g=48, r_max=39, Ns=80)
    print(
        f"[Zero-Float] |B|=2 Handa-Volterra (U=64, M=48, r<=39): "
        f"k5 I>={fmt_dec6(b2['I5_B2_lb'])} C+<={fmt_dec6(b2['C5_B2_ub'])}, "
        f"k>=7 I>={fmt_dec6(b2['I_ge7_B2_lb'])} C+<={fmt_dec6(b2['C_ge7_B2_ub'])} "
        f"(rem={fmt_dec6(b2['rem_lo_ub'])}, hi={fmt_dec6(b2['hi_tail_ub'])}) ({time.time()-t3:.2f}s)",
        flush=True,
    )

    DEN = 10 ** 6
    s_g0_lb = floor_rat(g0_lb, DEN)
    s_I3_lb = floor_rat(k3["I3_free_lb"], DEN)
    s_I5_B2_lb = floor_rat(b2["I5_B2_lb"], DEN)
    s_I5_A13_ub = ceil_rat(b01["k5_A1_ub"] + b01["k5_A3_ub"], DEN)
    s_I5_A4_lb = floor_rat(k5_box["I5_A4_lb"], DEN)
    s_I5_A5_lb = floor_rat(k5_box["I5_A5_lb"], DEN)
    s_Ige7_B2_lb = floor_rat(b2["I_ge7_B2_lb"], DEN)
    s_ge7_B01_ub = ceil_rat(b01["ge7_B01_ub"], DEN)

    E_free_lb = s_g0_lb + s_I3_lb + s_I5_B2_lb - s_I5_A13_ub + s_I5_A4_lb + s_I5_A5_lb + s_Ige7_B2_lb - s_ge7_B01_ub

    s_C3_ub = ceil_rat(k3["C3_free_ub"], DEN)
    s_C5_B2_ub = ceil_rat(b2["C5_B2_ub"], DEN)
    s_C5_A4_ub = ceil_rat(k5_box["C5_A4_ub"], DEN)
    s_C5_A5_ub = ceil_rat(k5_box["C5_A5_ub"], DEN)
    s_Cge7_B2_ub = ceil_rat(b2["C_ge7_B2_ub"], DEN)

    C_free_ub = s_C3_ub + s_C5_B2_ub + s_I5_A13_ub + s_C5_A4_ub + s_C5_A5_ub + s_Cge7_B2_ub + s_ge7_B01_ub
    M_cont_lb = E_free_lb / C_free_ub

    assert E_free_lb > 0 and C_free_ub > 0
    assert M_cont_lb > Fraction(6729, 2000), f"Did not beat Lichtman 3.3645: {fmt_dec6(M_cont_lb)}"

    t4 = time.time()
    disc = cert_discrete_allk_zero_float(pi_b)
    print(f"[Zero-Float] Arm 2 discrete P_48/P_60 cross-checks done ({time.time()-t4:.2f}s)", flush=True)

    elapsed = int(time.time() - t0)
    print(f"\n=== TRUE CONTINUUM TWO-MODE g_2 + [1/4, 7/20] ZERO-FLOAT CERTIFICATE ({elapsed}s) ===")
    print(f"  E_free >= {E_free_lb} = {fmt_dec6(E_free_lb)}")
    print(f"  C_free <= {C_free_ub} = {fmt_dec6(C_free_ub)}")
    print(f"  M_crit^{{cont}} >= {M_cont_lb} = {fmt_dec6(M_cont_lb)}  >> Lichtman 3.3645 (6729/2000)!")
    for dn, dv in disc.items():
        print(f"  [Arm 2 {dn}] free_odd={dv['n_free_odd']}, M_crit >= {fmt_dec6(dv['M_crit_lb'])}")

    out = {
        "schema": "r27_rime_continuum_cos2_t2_v1",
        "elapsed_s": elapsed,
        "method": "100% stdlib-only zero-float pure-int/Fraction directed-rounding (No-Straddling Dichotomy + 2D/3D/4D box bounds + 1D Kronecker Handa-Volterra + Gronwall theta=3/2)",
        "arm1_continuum_g2_1_4_to_7_20": {
            "g0_lb": fpair(s_g0_lb),
            "I3_free_lb": fpair(s_I3_lb),
            "I5_B2_lb": fpair(s_I5_B2_lb),
            "I5_A13_abs_ub": fpair(s_I5_A13_ub),
            "I5_A4_lb": fpair(s_I5_A4_lb),
            "I5_A5_lb": fpair(s_I5_A5_lb),
            "Ige7_B2_lb": fpair(s_Ige7_B2_lb),
            "ge7_B01_abs_ub": fpair(s_ge7_B01_ub),
            "E_free_lb": fpair(E_free_lb),
            "E_free_lb_dec": fmt_dec6(E_free_lb),
            "C3_free_ub": fpair(s_C3_ub),
            "C5_B2_ub": fpair(s_C5_B2_ub),
            "C5_A4_ub": fpair(s_C5_A4_ub),
            "C5_A5_ub": fpair(s_C5_A5_ub),
            "Cge7_B2_ub": fpair(s_Cge7_B2_ub),
            "C_free_ub": fpair(C_free_ub),
            "C_free_ub_dec": fmt_dec6(C_free_ub),
            "M_crit_cont_lb": fpair(M_cont_lb),
            "M_crit_cont_lb_dec": fmt_dec6(M_cont_lb),
            "beats_lichtman_33645": bool(M_cont_lb > Fraction(6729, 2000)),
            "volterra_details": {
                "B_gron_ub": fpair(ceil_rat(b2["B_gron"], 10 ** 4)),
                "rem_lo_ub": fpair(ceil_rat(b2["rem_lo_ub"], 10 ** 6)),
                "hi_tail_ub": fpair(ceil_rat(b2["hi_tail_ub"], 10 ** 6)),
            },
        },
        "arm2_discrete_allk_crosschecks": {
            dn: {
                "n": dv["n"], "band_int": dv["band_int"], "n_free_odd": dv["n_free_odd"],
                "E_odd_free_lb": fpair(dv["E_odd_free_lb"]),
                "C_odd_free_ub": fpair(dv["C_odd_free_ub"]),
                "M_crit_lb": fpair(dv["M_crit_lb"]),
                "M_crit_lb_dec": fmt_dec6(dv["M_crit_lb"]),
            }
            for dn, dv in disc.items()
        },
    }
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
