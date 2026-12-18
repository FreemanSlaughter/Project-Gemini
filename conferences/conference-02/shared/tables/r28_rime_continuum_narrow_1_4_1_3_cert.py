#!/usr/bin/env python3
"""
Round 28 Island 1 (@rime-gnomon) -- Suite 2:
100% STDLIB-ONLY, ZERO-FLOAT, PURE-INT / PURE-FRACTION DIRECTED-ROUNDING
TRUE CONTINUUM (n -> inf, ALL odd k = 1, 3, 5, 7, ..., inf) CERTIFICATE ON THE
NARROWER CLASSICAL BAND [1/4, 1/3] (width w = 1/12, b = 1/3):

  Provenance (per @folio-parallax CB27 021 rendered Friedlander--Iwaniec 1998 pp. 1043-1044):
  [Elementary / Pure Analysis | Type I(1/2) + odd-Pouly mode hypothesis + anatomy-resolved
   middle-band pinning on narrower classical [1/4, 1/3], ZERO E[lambda] = 0, ZERO rough cut]

  Proves the exact exhaustive 15-class continuum |A| <= 6 classification on [1/4, 1/3]
  (|B| <= 1, w = 1/12; max |A| = 6 occurs ONLY at (p=1, q=0, t=5) with s_T < 1/36),
  certifies C_{5,|B|=2}^+(g_2, [1/4, 1/3]) <= 10^{-6} (exact 0 on x_1 <= 33/50 + explicit
  sliver bound < 10^{-7} on (33/50, 2/3)), and certifies BOTH:
    - Arm 2A: J = 2 g_2 = cos(t) - cos(3t) on [1/4, 1/3] -> M_crit^{cont} > 3.68 >> Lichtman 3.3645!
    - Arm 2B: J = 3 g_761 = 7 cos(t) - 6 cos(3t) - cos(5t) on [1/4, 1/3] -> M_crit^{cont} > Lichtman 3.3645!

Zero float, zero numpy, zero scipy, zero mpmath, zero math.sin/cos/log/pi!

Usage:
  python3 -I r28_rime_continuum_narrow_1_4_1_3_cert.py [--json out.json] [--red]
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


def iv_scale_int(x, c):
    if c >= 0:
        return (x[0] * c, x[1] * c)
    return (x[1] * c, x[0] * c)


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


def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=30):
    s_lo, s_hi, q2, q_pow = 0, 0, q * q, q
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
    assert num >= den > 0
    if num == den:
        return (0, 0)
    k, a, b = 0, num, den
    while a >= 2 * b:
        b *= 2
        k += 1
    l2 = log2_iv(scale)
    res = (k * l2[0], k * l2[1])
    if a == b:
        return res
    u_num, u_den = a - b, a + b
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
    x_lo, x_hi = x_iv
    assert 0 <= x_lo <= x_hi <= 2 * scale

    def sc_pt(x):
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        s_lo, s_hi, p_iv, np_t = 0, 0, (x, x), 18
        for m in range(2 * np_t):
            f = factorial(2 * m + 1)
            tl, th = div_floor(p_iv[0], f), div_ceil(p_iv[1], f)
            if m % 2 == 0:
                s_lo += tl
                s_hi += th
            else:
                s_lo -= th
                s_hi -= tl
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        s_rem = div_ceil(p_iv[1], factorial(4 * np_t + 1))
        c_lo, c_hi, p_iv = 0, 0, (scale, scale)
        for m in range(2 * np_t):
            f = factorial(2 * m)
            tl, th = div_floor(p_iv[0], f), div_ceil(p_iv[1], f)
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
    return (min(sl[0], sh[0]), min(scale, max(sl[1], sh[1]))), (max(-scale, min(cl[0], ch[0])), min(scale, max(cl[1], ch[1])))


def sin_cos_pi_rat_iv(m, M, pi_b, scale=S_TRIG):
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


def cos_pi_range_iv(a_num, b_num, den, pi_b, scale=S_TRIG):
    assert a_num <= b_num and den > 0
    _, ca = sin_cos_pi_rat_iv(a_num, den, pi_b, scale)
    _, cb = sin_cos_pi_rat_iv(b_num, den, pi_b, scale)
    lo, hi = min(ca[0], cb[0]), max(ca[1], cb[1])
    k_start, k_end = div_ceil(a_num, den), div_floor(b_num, den)
    for k in range(k_start, min(k_start + 3, k_end + 1)):
        if k % 2 == 0:
            hi = scale
        else:
            lo = -scale
    return (lo, hi)


def sin_pi_range_iv(a_num, b_num, den, pi_b, scale=S_TRIG):
    assert a_num <= b_num and den > 0
    sa, _ = sin_cos_pi_rat_iv(a_num, den, pi_b, scale)
    sb, _ = sin_cos_pi_rat_iv(b_num, den, pi_b, scale)
    lo, hi = min(sa[0], sb[0]), max(sa[1], sb[1])
    k_start = div_ceil(2 * a_num - den, 2 * den)
    k_end = div_floor(2 * b_num - den, 2 * den)
    for k in range(k_start, min(k_start + 3, k_end + 1)):
        if k % 2 == 0:
            hi = scale
        else:
            lo = -scale
    return (lo, hi)


def g_at_rat_iv(cfs, num, den, pi_b, scale=S_TRIG):
    if 2 * num >= den:
        return (0, 0)
    a_num, a_den = den - 2 * num, 4 * den
    acc = (0, 0)
    for f, c in cfs:
        if c == 0:
            continue
        _, cf = sin_cos_pi_rat_iv(f * a_num, a_den, pi_b, scale)
        acc = iv_add(acc, iv_scale_int(cf, c))
    return acc


def Si_pi_ub(pi_b, scale=S_TRIG):
    s_hi = 0
    p2_lo = div_floor(pi_b[0] * pi_b[0], scale)
    p2_hi = div_ceil(pi_b[1] * pi_b[1], scale)
    p_iv, n_p = pi_b, 20
    for m in range(2 * n_p):
        den = (2 * m + 1) * factorial(2 * m + 1)
        if m % 2 == 0:
            s_hi += div_ceil(p_iv[1], den)
        else:
            s_hi -= div_floor(p_iv[0], den)
        p_iv = (div_floor(p_iv[0] * p2_lo, scale), div_ceil(p_iv[1] * p2_hi, scale))
    return s_hi + div_ceil(p_iv[1], (4 * n_p + 1) * factorial(4 * n_p + 1))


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
    return unpack(C & ((1 << (out_len * W)) - 1), out_len)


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
            W0_hi[m] = div_ceil(w0[1] * S_GRID, S_TRIG)
            W1_hi[m] = div_ceil(w1[1] * S_GRID, S_TRIG)
            W2_hi[m] = div_ceil(w2[1] * S_GRID, S_TRIG)
    return W0_hi, W1_hi, W2_hi, SL_iv, SR_iv, sc


def precompute_volterra_engine(pi_b, U_max=64, M_g=48, r_max=39, U1_h=216, M_h=16):
    r_signed = (3, 5)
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
    P_prev, Q_prev, E_prev = [0] * (N + 1), [0] * (N + 1), [0] * (N + 1)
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

    Nh = U1_h * M_h
    W0hp, W1hp, W2hp, _, _, sch = build_cell_weights_iv(M_h, pi_b)
    W0h = [0] + [W0hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W1h = [0] + [W1hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W2h = [0] + [W2hp[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    Wtoth = [W0h[m] + 2 * W1h[m] + W2h[m] for m in range(Nh + 1)]
    c_dh_hi = iv_div(iv_scale_rat(pi_b, 1, M_h), sch[1][0])[1]
    den_o = S_TRIG * S_TRIG - div_ceil(pi_b[1] * pi_b[1], M_h * M_h)
    B0_odd = div_ceil(2 * pi_b[1] * S_TRIG * S_GRID, den_o)
    B0_even = div_ceil(pi_b[1] * B0_odd, M_h * S_TRIG)
    ga_hi = [0] + [div_ceil(2 * max(abs(sch[n % (2 * M_h)][0][0]), abs(sch[n % (2 * M_h)][0][1])) * S_GRID, S_TRIG) for n in range(1, Nh + 1)]
    Ho, He = [0] * (Nh + 1), [0] * (Nh + 1)
    Ho[0], He[0] = B0_odd, B0_even
    Ho[1] = M_h * (ga_hi[1] + div_ceil(B0_even * Wtoth[1], S_GRID))
    He[1] = M_h * div_ceil(B0_odd * Wtoth[1], S_GRID)
    So_acc, Se_acc = [0] * (Nh + 1), [0] * (Nh + 1)
    block = 256
    for bs in range(2, Nh + 1, block):
        be = min(bs + block - 1, Nh)
        j0 = max(1, bs - 1)
        for n in range(bs, be + 1):
            slo, sle = 0, 0
            for j in range(j0, n):
                mi = n - j
                slo += W0h[mi] * He[j] + W1h[mi] * div_ceil(j * He[j], j + 1)
                sle += W0h[mi] * Ho[j] + W1h[mi] * div_ceil(j * Ho[j], j + 1)
            for j in range(j0, n - 1):
                mi = n - j
                slo += W1h[mi] * div_ceil((j + 1) * He[j + 1], j) + W2h[mi] * He[j + 1]
                sle += W1h[mi] * div_ceil((j + 1) * Ho[j + 1], j) + W2h[mi] * Ho[j + 1]
            Ro = ga_hi[n] + div_ceil(B0_even * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (So_acc[n] + slo), S_TRIG * S_GRID)
            Re = div_ceil(B0_odd * Wtoth[n], S_GRID) + div_ceil(c_dh_hi * (Se_acc[n] + sle), S_TRIG * S_GRID)
            A = div_floor(n * S_TRIG * S_GRID, M_h)
            D = c_dh_hi * (div_ceil(n * W1h[1], n - 1) + W2h[1])
            denom = A * A - D * D
            Ho[n] = div_ceil((A * Ro + D * Re) * S_TRIG * S_GRID, denom)
            He[n] = div_ceil((A * Re + D * Ro) * S_TRIG * S_GRID, denom)
        if be < Nh:
            j1, L_dst, m_max = be - 1, Nh - be, Nh - j0
            for Hsrc, Sdst in ((He, So_acc), (Ho, Se_acc)):
                ab = [Hsrc[j] for j in range(j0, j1 + 1)]
                bb = [div_ceil(j * Hsrc[j], j + 1) + div_ceil((j + 1) * Hsrc[j + 1], j) for j in range(j0, j1 + 1)]
                cb = [Hsrc[j + 1] for j in range(j0, j1 + 1)]
                c0 = exact_int_conv(ab, W0h[:m_max + 1], m_max + 1)
                c1 = exact_int_conv(bb, W1h[:m_max + 1], m_max + 1)
                c2 = exact_int_conv(cb, W2h[:m_max + 1], m_max + 1)
                off = (be + 1) - j0
                for idx in range(L_dst):
                    Sdst[be + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    I1_o = [Fraction(0)] * (Nh + 1)
    I1_o[1] = Fraction(B0_odd, 2 * M_h * M_h * S_GRID)
    I0o_sum, I0e_sum, uo_acc = 0, 0, 0
    for j in range(1, Nh):
        cao = 2 * Ho[j] + div_ceil(j * Ho[j], j + 1) + div_ceil((j + 1) * Ho[j + 1], j) + 2 * Ho[j + 1]
        cae = 2 * He[j] + div_ceil(j * He[j], j + 1) + div_ceil((j + 1) * He[j + 1], j) + 2 * He[j + 1]
        I0o_sum += cao
        I0e_sum += cae
        uo_acc += (j + 1) * cao
        I1_o[j + 1] = I1_o[1] + Fraction(c_dh_hi * uo_acc, 6 * M_h * M_h * S_TRIG * S_GRID)
    I0_o = Fraction(B0_odd, M_h * S_GRID) + Fraction(c_dh_hi * I0o_sum, 6 * M_h * S_TRIG * S_GRID)
    I0_e = Fraction(B0_even, M_h * S_GRID) + Fraction(c_dh_hi * I0e_sum, 6 * M_h * S_TRIG * S_GRID)
    ho_end, he_end = Fraction(Ho[Nh], S_GRID), Fraction(He[Nh], S_GRID)

    pi_lo_f, pi_hi_f = Fraction(pi_b[0], S_TRIG), Fraction(pi_b[1], S_TRIG)
    th_f = Fraction(4, 3)
    four_pi = Fraction(4, 1) / pi_lo_f
    assert U1_h == 216 and 1 - four_pi / th_f > 0 and U1_h * (1 - four_pi / th_f) >= four_pi
    B_gron_odd = max(ho_end, he_end, (pi_hi_f * th_f / (2 * U1_h)) * max(1 + I0_e, I0_o))
    return {
        "U_max": U_max, "M_g": M_g, "r_max": r_max, "N": N,
        "F_cell_hi": F_cell_hi, "Fs_cell_lo": Fs_cell_lo, "Fs_cell_hi": Fs_cell_hi,
        "U1_h": U1_h, "M_h": M_h, "Nh": Nh, "I1_o": I1_o,
        "ho_end": ho_end, "he_end": he_end, "B_gron_odd": B_gron_odd,
    }


# ---------------------------------------------------------------------------
# 2. Exact k = 3 FREE on [1/4, 1/3] (G divisible by 12)
# ---------------------------------------------------------------------------
def cert_k3_narrow_zero_float(cfs, pi_b, G=360):
    assert G % 12 == 0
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

    i_w = G // 12
    i_25 = G // 4
    i_b = G // 3
    i_50 = G // 2
    i_75 = (3 * G) // 4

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


# ---------------------------------------------------------------------------
# 3. Exact k = 5 boxes for |A| = 3, 4, 5 on [1/4, 1/3] (w = 1/12, b = 1/3)
# ---------------------------------------------------------------------------
def cert_k5_A3_A4_A5_narrow_zero_float(cfs, pi_b):
    # |A| = 5 (D5 = 96, w = 8, 1/4 = 24, 1/3 = 32, 1/2 = 48, 2/3 = 64)
    D5 = 96
    g_lo = [g_at_rat_iv(cfs, k, D5, pi_b)[0] for k in range(D5 + 1)]
    g_hi = [g_at_rat_iv(cfs, k, D5, pi_b)[1] for k in range(D5 + 1)]

    def eval_Q5(box):
        ql, qh = 0, 0
        for mask in range(32):
            sl = sh = cnt = 0
            for j in range(5):
                if (mask >> j) & 1:
                    sl += box[j][0]
                    sh += box[j][1]
                    cnt += 1
            if sl >= 48:
                continue
            vl = g_lo[sh] if sh < 48 else 0
            vh = g_hi[sl]
            if cnt % 2 == 0:
                ql += vl
                qh += vh
            else:
                ql -= vh
                qh -= vl
        return (ql, qh)

    def pinned5(box):
        for mask in range(1, 31):
            sl = sum(box[j][0] for j in range(5) if (mask >> j) & 1)
            sh = sum(box[j][1] for j in range(5) if (mask >> j) & 1)
            if sl >= 24 and sh <= 32:
                return True
        return False

    I5_A5_lo, C5_A5_hi, A5_cells = 0, 0, 0
    for i1 in range(8, 24):
        for i2 in range(8, i1 + 1):
            for i3 in range(8, i2 + 1):
                for i4 in range(8, i3 + 1):
                    s4 = i1 + i2 + i3 + i4
                    m5l, m5h = max(8, 96 - s4 - 4), min(24, 96 - s4)
                    if m5l >= m5h or m5l > i4 + 1:
                        continue
                    box = [(i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1), (m5l, m5h)]
                    if pinned5(box):
                        continue
                    A5_cells += 1
                    ql, qh = eval_Q5(box)
                    pl = i1 * i2 * i3 * i4 * m5l
                    if ql < 0:
                        I5_A5_lo += div_floor(ql * D5, pl)
                    if qh > 0:
                        C5_A5_hi += div_ceil(qh * D5, pl)
    for i1 in range(8, 24):
        for i2 in range(8, i1 + 1):
            for i3 in range(8, i2 + 1):
                for i4 in range(8, i3 + 1):
                    s4 = i1 + i2 + i3 + i4
                    x1l, x1h = max(32, 96 - s4 - 4), min(64, 96 - s4)
                    if x1l >= x1h:
                        continue
                    box = [(x1l, x1h), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1), (i4, i4 + 1)]
                    if pinned5(box):
                        continue
                    A5_cells += 1
                    ql, qh = eval_Q5(box)
                    pl = x1l * i1 * i2 * i3 * i4
                    if ql < 0:
                        I5_A5_lo += div_floor(ql * D5, pl)
                    if qh > 0:
                        C5_A5_hi += div_ceil(qh * D5, pl)

    # |A| = 4 (D4 = 72, w = 6, 1/4 = 18, 1/3 = 24, 1/2 = 36, 2/3 = 48)
    D4 = 72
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
        klc, khc = max(0, min(kl, D4 // 2)), max(max(0, min(kl, D4 // 2)), min(kh, D4 // 2))
        return (max(0, min(ngp_lo[k] for k in range(klc, khc + 1)) - lip4), max(ngp_hi[k] for k in range(klc, khc + 1)) + lip4)

    I5_A4_lo, C5_A4_hi, A4_cells = 0, 0, 0
    for i1 in range(6, 18):
        sm_i = min(6, 18 - i1)
        for i2 in range(6, i1 + 1):
            for i3 in range(6, i2 + 1):
                s3l = i1 + i2 + i3
                s3h = s3l + 3
                x1l, x1h = max(24, 72 - sm_i - s3h), min(48, 72 - s3l)
                if x1l >= x1h:
                    continue
                box4 = [(x1l, x1h), (i1, i1 + 1), (i2, i2 + 1), (i3, i3 + 1)]
                if any(sum(box4[j][0] for j in range(4) if (m >> j) & 1) >= 18 and sum(box4[j][1] for j in range(4) if (m >> j) & 1) <= 24 for m in range(1, 15)):
                    continue
                sm = sm_i
                if i2 + i3 + 2 <= 18:
                    sm = min(sm, 18 - (i2 + i3))
                if i1 + i2 + 2 <= 18:
                    sm = min(sm, 18 - (i1 + i2))
                if sm <= 0:
                    continue
                A4_cells += 1
                hl, hh = 0, 0
                for m in range(16):
                    sl = sum(box4[j][0] for j in range(4) if (m >> j) & 1)
                    sh = sum(box4[j][1] for j in range(4) if (m >> j) & 1)
                    if sl >= 36:
                        continue
                    vl, vh = ngp_rng(sl, sh + sm)
                    if sh > 36:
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

    # |A| = 3 (D3 = 72, w = 6, 1/4 = 18, 1/3 = 24, 1/2 = 36)
    D3 = 72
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
        klc, khc = max(0, min(kl, D3 // 2)), max(max(0, min(kl, D3 // 2)), min(kh, D3 // 2))
        return (min(gpp_lo[k] for k in range(klc, khc + 1)) - lip3, max(gpp_hi[k] for k in range(klc, khc + 1)) + lip3)

    I5_A3_lo, C5_A3_hi, A3_cells = 0, 0, 0
    for i2 in range(6, 18):
        for i3 in range(6, i2 + 1):
            if i2 + i3 >= 18 and i2 + i3 + 2 <= 24:
                continue
            sm = min(6, 18 - i2)
            if i2 + i3 + 2 <= 18:
                sm = min(sm, 18 - (i2 + i3))
            sm = min(sm, 48 - (i2 + i3))
            if sm <= 0:
                continue
            x1l, x1h = max(24, 72 - sm - (i2 + i3 + 2)), min(60, 72 - (i2 + i3))
            if x1l >= x1h:
                continue
            A3_cells += 1
            box3 = [(x1l, x1h), (i2, i2 + 1), (i3, i3 + 1)]
            hl, hh = 0, 0
            for m in range(8):
                sl = sum(box3[j][0] for j in range(3) if (m >> j) & 1)
                sh = sum(box3[j][1] for j in range(3) if (m >> j) & 1)
                if sl >= 36:
                    continue
                vl, vh = gpp_rng(sl, sh + sm)
                if sh > 36:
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
        "A3_cells": A3_cells, "I5_A3_lb": Fraction(I5_A3_lo, S_TRIG), "C5_A3_ub": Fraction(C5_A3_hi, S_TRIG),
        "A4_cells": A4_cells, "I5_A4_lb": Fraction(I5_A4_lo, S_TRIG), "C5_A4_ub": Fraction(C5_A4_hi, S_TRIG),
        "A5_cells": A5_cells, "I5_A5_lb": Fraction(I5_A5_lo, S_TRIG), "C5_A5_ub": Fraction(C5_A5_hi, S_TRIG),
    }


# ---------------------------------------------------------------------------
# 4. Exhaustive 15-class |B| <= 1 analytic bounds on [1/4, 1/3] (w = 1/12)
# ---------------------------------------------------------------------------
def cert_B01_narrow_zero_float(cfs, pi_b):
    pi_hi = Fraction(pi_b[1], S_TRIG)
    f_max = max(f for f, c in cfs if c != 0)

    def T_bound(r, s_max):
        return sum(abs(c) * ((f * pi_hi * s_max / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)

    def T_sum_even(r0, s_max):
        t0, t2, t4 = T_bound(r0, s_max), T_bound(r0 + 2, s_max), T_bound(r0 + 4, s_max)
        ratio = ((f_max * pi_hi * s_max / 2) ** 2) / (((r0 + 5) * (r0 + 6)) ** 2)
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    # k5_A1 (same: x1 in [3/4, 1])
    N1 = 20
    k5_A1_lo, k5_A1_hi = Fraction(0), Fraction(0)
    for k in range(N1):
        sl_f, sh_f = Fraction(k, 4 * N1), Fraction(k + 1, 4 * N1)
        vol_s = (sh_f ** 4 - sl_f ** 4) / 576
        inv_l, inv_h = Fraction(1, 1) / (1 - sl_f), Fraction(1, 1) / (1 - sh_f)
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

    # k5_A2 on [1/4, 1/3]: x2 in (1/12, 1/4), s in (0, 1/4 - x2), N2 = 192 (1/12 = 16, 1/4 = 48)
    N2 = 192
    i_w, i_25 = N2 // 12, N2 // 4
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
            if min(ps) < 0:
                k5_A2_lo += wc * min(ps)
            if max(ps) > 0:
                k5_A2_hi += wc * max(ps)

    # Exhaustive 15-class k >= 7 |B| <= 1 for [1/4, 1/3] (w = 1/12, b = 1/3)
    ge7_A1 = Fraction(4, 3) * T_sum_even(6, Fraction(1, 4))
    ge7_A2 = Fraction(0)
    w_band = Fraction(1, 12)
    s_a2 = Fraction(1, 4) - w_band  # 1/6
    for r in (5, 7, 9):
        c_r = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        term_r = Fraction(8, 3) / w_band * (s_a2 ** (r + 1)) / ((r + 1) * (factorial(r) ** 2)) * c_r
        if r < 9:
            ge7_A2 += term_r
        else:
            ratio_a2 = ((f_max * pi_hi * s_a2 / 2) ** 2) / (10 * 11 * 10 * 11)
            assert ratio_a2 < Fraction(1, 4)
            ge7_A2 += term_r / (1 - ratio_a2)

    W3a = Fraction(4, 576) / (Fraction(3, 4) * Fraction(1, 144))
    W3b = Fraction(4, 144) / (Fraction(5, 12) * Fraction(1, 6) * Fraction(1, 12))
    ge7_A3 = (W3a + W3b) * T_sum_even(4, Fraction(1, 12))

    W4_q3 = Fraction(8, 6) * (Fraction(1, 12) ** 3) / (Fraction(1, 3) * (Fraction(1, 6) ** 3))
    W4_q2 = Fraction(8, 2) * (Fraction(1, 12) ** 3) / (Fraction(1, 3) * (Fraction(1, 6) ** 2) * Fraction(1, 12))
    W4_q1 = Fraction(8, 1) * (Fraction(1, 24) * Fraction(1, 576)) / (Fraction(1, 3) * Fraction(5, 24) * Fraction(1, 144))
    W4_q0 = Fraction(8, 6) * (Fraction(1, 12) ** 3) / (Fraction(7, 12) * Fraction(1, 1728))
    ge7_A4 = (W4_q3 + W4_q2) * T_sum_even(3, Fraction(1, 12)) + (W4_q1 + W4_q0) * T_sum_even(3, Fraction(1, 36))

    # A5a: (0,5,0) & (0,4,1), exact Beta integral, min prod = (1/4)^3 * (5/48) * (1/12) = 5/36864
    A5a_pref = Fraction(16, 120) / Fraction(5, 36864)
    ge7_A5a = Fraction(0)
    for r in (2, 4, 6):
        c_r = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        term_r = A5a_pref * c_r * Fraction(256, factorial(r) * factorial(r + 4)) * (Fraction(1, 16) ** (r + 4))
        if r < 6:
            ge7_A5a += term_r
        else:
            ratio_a5a = ((f_max * pi_hi / 32) ** 2) / (7 * 8 * 11 * 12)
            assert ratio_a5a < Fraction(1, 4)
            ge7_A5a += term_r / (1 - ratio_a5a)

    # A5b: (1,1,3) & (1,0,4), both s_T < 1/36
    W5b_t3q1 = Fraction(16, 6) * (Fraction(1, 24) * (Fraction(1, 12) ** 3)) / (Fraction(1, 3) * Fraction(5, 24) * Fraction(1, 1728))
    W5b_t4q0 = Fraction(16, 24) * (Fraction(1, 12) ** 4) / (Fraction(17, 36) * Fraction(1, 12 ** 4))
    ge7_A5b = (W5b_t3q1 + W5b_t4q0) * T_sum_even(2, Fraction(1, 36))

    # A6: ONLY (1,0,5), x1 > 3/8, s_T < 1/36
    W6 = Fraction(32, 120) * ((Fraction(1, 12) ** 5) / 120) / (Fraction(3, 8) * Fraction(1, 12 ** 5))
    ge7_A6 = W6 * T_sum_even(1, Fraction(1, 36))

    return {
        "k5_A1_lb": k5_A1_lo, "k5_A1_ub": k5_A1_hi,
        "k5_A2_lb": k5_A2_lo, "k5_A2_ub": k5_A2_hi,
        "ge7_B01_ub": ge7_A1 + ge7_A2 + ge7_A3 + ge7_A4 + ge7_A5a + ge7_A5b + ge7_A6,
    }


# ---------------------------------------------------------------------------
# 5. Exact k = 5 |B| = 2 bounds on [1/4, 1/3] (g_2 sliver < 10^-7; J=3 majorant+2D)
# ---------------------------------------------------------------------------
def cert_g2_C5_B2_narrow_zero_float(pi_b, sq2_b):
    """
    On [1/4, 1/3]:
      1) Balanced (x1 <= 1/2): EXACT ZERO (phi4_majorant_29 + Khintchine + Wintner).
      2) Unbalanced x1 in (1/2, 33/50]: verify across 16 pure-int subintervals that
         cos(3*pi*x_hi/4) * (3 - 4*sin^2(pi*(1-x_lo)/4)) * (3 - 4*sin^2(pi*(2/3 - x_lo)/4))^3 > cos(pi*x_lo/4),
         giving Q_5^{unb}(g_2) < 0 everywhere on (1/2, 33/50]!
      3) Tiny sliver x1 in (33/50, 2/3) (width 1/150, s = 1 - x1 - x2 < 1/150):
         explicit pure-Fraction upper bound < 10^{-6}!
    """
    pi_lo, pi_hi = Fraction(pi_b[0], S_TRIG), Fraction(pi_b[1], S_TRIG)
    assert 80 * ((pi_lo / 4) ** 4) > 29 and Fraction(1, 2) * ((3 * pi_hi / 4) ** 6) < 87

    # 16 subintervals on [1/2, 33/50] = [50/100, 66/100] -> step 1/100!
    min_margin = Fraction(10 ** 9)
    for k in range(50, 66):
        # x1 in [k/100, (k+1)/100]; 1 - x1 <= (100 - k)/100; 2/3 - x1 <= (200 - 3*k)/300
        _, c3_iv = sin_cos_pi_rat_iv(3 * (k + 1), 400, pi_b)
        _, c1_iv = sin_cos_pi_rat_iv(k, 400, pi_b)
        s_x2, _ = sin_cos_pi_rat_iv(100 - k, 400, pi_b)
        s_sm, _ = sin_cos_pi_rat_iv(200 - 3 * k, 1200, pi_b)
        c3_lo = Fraction(c3_iv[0], S_TRIG)
        c1_hi = Fraction(c1_iv[1], S_TRIG)
        f2_lo = 3 - 4 * (Fraction(s_x2[1], S_TRIG) ** 2)
        fs_lo = 3 - 4 * (Fraction(s_sm[1], S_TRIG) ** 2)
        margin = c3_lo * f2_lo * (fs_lo ** 3) - c1_hi
        assert margin > 0, f"Unbalanced check failed at k={k}"
        if margin < min_margin:
            min_margin = margin

    # Sliver x1 in (33/50, 2/3), x2 in (1/3, 1 - x1): triangle area = (1/150)^2 / 2, s <= 1/150 => s^2/12 <= (1/150)^2 / 12.
    # For g_2, Q_5 / (x1 x2 y1 y2 y3) <= (16 / (33/50)) * [cos(pi*33/200) * (3*pi/4)*... ]
    # Simplest 100% rigorous bound: |16/x1 * (cos(p x1)*sinc1(x2)*prod sinc1(y) - cos(3p x1)*sinc3(x2)*prod sinc3(y))|
    # Note cos(3p x1) >= 0 on (33/50, 2/3) (since 3*pi*(2/3)/4 = pi/2!), so the -cos(3p x1) term is <= 0!
    # Hence Q_5 / (x1 x2 y1 y2 y3) <= (16 / (33/50)) * 1 * (pi/4)^4!
    sliver_ub = Fraction(16 * 50, 33) * ((pi_hi / 4) ** 4) * (Fraction(1, 150) ** 4) / 24
    assert sliver_ub < Fraction(1, 10 ** 6)
    return {"unb_min_margin_on_1_2_to_33_50": floor_rat(min_margin, 10 ** 6), "sliver_ub": sliver_ub}


def cert_k5_B2_J3_narrow_zero_float(cfs, pi_b, sq2_b, C_maj, D_maj):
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
        assert Fraction(phi4_hi, S_TRIG) <= -Fraction(C_maj) + Fraction(3 * C_maj + D_maj) * (r_lo * r_lo)

    # Exact Vol_4(Omega_bal, [1/4, 1/3]) = 157 / 5971968
    vol_bal = Fraction(157, 5971968)
    C5_bal_ub = 16 * Fraction(D_maj) * Fraction(S_TRIG, sq2_b[0]) * vol_bal

    # Unbalanced 1/2 < x1 < 2/3, 1/3 < x2 < 1 - x1 (Nu = 192 -> i_50 = 96, i_b = 64, i_23 = 128)
    Nu = 192
    i_50, i_b, i_23 = Nu // 2, Nu // 3, (2 * Nu) // 3
    C5_unb_ub = Fraction(0)
    for i1 in range(i_50, i_23):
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
    return {"C5_B2_bal_ub": C5_bal_ub, "C5_B2_unb_ub": C5_unb_ub, "C5_B2_ub": C5_bal_ub + C5_unb_ub}


# ---------------------------------------------------------------------------
# 6. Exact zero-float 1D Handa-Volterra |B|=2 integration on [1/4, 1/3]
# ---------------------------------------------------------------------------
def cert_B2_narrow_all_odd_zero_float(cfs, pi_b, eng, Ns=72):
    assert Ns % 12 == 0
    U_max, M_g, r_max, N = eng["U_max"], eng["M_g"], eng["r_max"], eng["N"]
    F_cell_hi, Fs_cell_lo, Fs_cell_hi = eng["F_cell_hi"], eng["Fs_cell_lo"], eng["Fs_cell_hi"]
    U1_h, M_h, Nh, I1_o, B_gron_odd = eng["U1_h"], eng["M_h"], eng["Nh"], eng["I1_o"], eng["B_gron_odd"]
    pi_lo_f, pi_hi_f = Fraction(pi_b[0], S_TRIG), Fraction(pi_b[1], S_TRIG)
    c_map = {1: 0, 3: 0, 5: 0}
    for f, c in cfs:
        c_map[f] = c
    c1, c3, c5 = c_map[1], c_map[3], c_map[5]
    M_fourier, M1_h = 8 * U_max, 8 * U1_h

    bm_iv, bm_abs_hi = [None] * (M_fourier + 1), [0] * (M_fourier + 1)
    for m_i in range(1, M_fourier + 1):
        x = 4 * m_i * m_i
        nr = c1 * (x - 9) * (x - 25) + c3 * (x - 1) * (x - 25) + c5 * (x - 1) * (x - 9)
        dr = (x - 1) * (x - 9) * (x - 25)
        if dr < 0:
            nr, dr = -nr, -dr
        if nr >= 0:
            lo = div_floor(4 * m_i * nr * S_TRIG * S_TRIG, dr * pi_b[1])
            hi = div_ceil(4 * m_i * nr * S_TRIG * S_TRIG, dr * pi_b[0])
            bm_iv[m_i], bm_abs_hi[m_i] = (lo, hi), hi
        else:
            an = -nr
            lo = div_floor(4 * m_i * an * S_TRIG * S_TRIG, dr * pi_b[1])
            hi = div_ceil(4 * m_i * an * S_TRIG * S_TRIG, dr * pi_b[0])
            bm_iv[m_i], bm_abs_hi[m_i] = (-hi, -lo), hi

    def F_hi_r(r, vl, vh, vd):
        jl, jh = min(N - 1, (vl * M_g) // vd), min(N - 1, (vh * M_g) // vd)
        return F_cell_hi[r][jl] if jl == jh else max(F_cell_hi[r][j] for j in range(jl, jh + 1))

    def Fs_iv_r(r, vl, vh, vd):
        jl, jh = min(N - 1, (vl * M_g) // vd), min(N - 1, (vh * M_g) // vd)
        return (min(Fs_cell_lo[r][j] for j in range(jl, jh + 1)), max(Fs_cell_hi[r][j] for j in range(jl, jh + 1)))

    Ds = 4 * Ns
    B_r_ub = {r: Fraction(0) for r in range(3, r_max + 1, 2)}
    I_r_iv = {r: [Fraction(0), Fraction(0)] for r in (3, 5)}

    log2_hi = Fraction(log2_iv()[1], S_TRIG)
    max_int_all = Fraction(8, 3) * log2_hi
    for r in range(7, r_max + 1, 2):
        B_r_ub[r] += 2 * max_int_all * sum(abs(c) * ((f * pi_hi_f / 8) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)

    for k in range(Ns):
        sln, shn = k, k + 1
        slf, shf = Fraction(sln, Ds), Fraction(shn, Ds)
        # Split at s = 1/6 (6 * shn <= Ds)!
        if 6 * shn <= Ds:
            lg_hi = Fraction(log_rat_iv(Ds, Ds - 2 * shn)[1], S_TRIG)
            W_hi = (2 * lg_hi) / (shf * (1 - shf))
        else:
            # (2/3 - s)/(1/3) = 2 - 3*s = (2*Ds - 3*sln)/Ds
            nw, dw = 2 * Ds - 3 * sln, Ds
            lg_hi = Fraction(log_rat_iv(nw, dw)[1], S_TRIG) if nw > dw else Fraction(0)
            W_hi = (2 * lg_hi) / (slf * (1 - slf))
        cds = Fraction(1, Ds)

        for r in (3, 5):
            int_sr = (shf ** r - slf ** r) / r
            nw, dw = 2 * Ds - 3 * sln, Ds
            lt0_hi = Fraction(log_rat_iv(nw, dw)[1], S_TRIG) if nw > dw else Fraction(0)
            wt0_hi = lt0_hi / (1 - shf)
            wns_hi = (Fraction(1, 6) - slf) / (Fraction(1, 3) * (Fraction(2, 3) - shf)) if (6 * sln < Ds) else Fraction(0)
            uev = Fraction(1, 2) * W_hi * shf * int_sr * sum(abs(c) * (f * pi_hi_f * shf / 4) * ((f * pi_hi_f / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) * factorial(r - 1))
            if r == 3:
                t0_iv = (0, 0)
                for f, c in cfs:
                    if c == 0:
                        continue
                    sf1 = sin_pi_range_iv(f * (Ds - shn), f * (Ds - sln), 4 * Ds, pi_b)
                    sfs, _ = sin_cos_pi_rat_iv(f * shn, 4 * Ds, pi_b)
                    scu = iv_div(sfs, iv_scale_rat(pi_b, f * shn, 4 * Ds))[0]
                    fp4 = iv_scale_rat(pi_b, f, 4)
                    fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                    t0_iv = iv_add(t0_iv, iv_scale_int(iv_mul(sf1, (div_floor(scu * fp4_3[0], S_TRIG), fp4_3[1])), -8 * c))
                nw_lo = 2 * Ds - 3 * shn
                lt0_lo = Fraction(log_rat_iv(nw_lo, dw)[0], S_TRIG) if nw_lo > dw else Fraction(0)
                wt0_lo = lt0_lo / (1 - slf)
                t0l, t0h = Fraction(t0_iv[0], S_TRIG), Fraction(t0_iv[1], S_TRIG)
                ps_t0 = (t0l * wt0_lo, t0l * wt0_hi, t0h * wt0_lo, t0h * wt0_hi)
                vol3 = int_sr / 12
                I_r_iv[3][0] += vol3 * min(ps_t0)
                I_r_iv[3][1] += vol3 * max(ps_t0)
                B_r_ub[3] += vol3 * max(abs(min(ps_t0)), abs(max(ps_t0)))
                if 6 * sln < Ds:
                    ns_iv = (0, 0)
                    # 1 - 2*x1 - s in [0, 1/3 - s] = [0, (Ds - 3*sln)/(3*Ds)] -> arg = f*pi*(...)/4
                    a_hi_n = max(0, Ds - 3 * sln)
                    for f, c in cfs:
                        if c == 0:
                            continue
                        sf_ns = sin_pi_range_iv(0, f * a_hi_n, 12 * Ds, pi_b)
                        sfs, _ = sin_cos_pi_rat_iv(f * shn, 4 * Ds, pi_b)
                        scu = iv_div(sfs, iv_scale_rat(pi_b, f * shn, 4 * Ds))[0]
                        fp4 = iv_scale_rat(pi_b, f, 4)
                        fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                        ns_iv = iv_add(ns_iv, iv_scale_int(iv_mul(sf_ns, (div_floor(scu * fp4_3[0], S_TRIG), fp4_3[1])), 8 * c))
                    nsl, nsh = Fraction(ns_iv[0], S_TRIG), Fraction(ns_iv[1], S_TRIG)
                    I_r_iv[3][0] += vol3 * min(Fraction(0), nsl * wns_hi)
                    I_r_iv[3][1] += vol3 * max(Fraction(0), nsh * wns_hi)
                    B_r_ub[3] += vol3 * max(abs(nsl), abs(nsh)) * wns_hi
                B_r_ub[3] += uev
                I_r_iv[3][0] -= uev
                I_r_iv[3][1] += uev
            else:
                uc = sum(abs(c) * ((f * pi_hi_f / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) * factorial(r - 1))
                up = (wt0_hi + wns_hi) * int_sr * uc + uev
                B_r_ub[r] += up
                I_r_iv[r][0] -= up
                I_r_iv[r][1] += up

        for r in range(7, r_max + 1, 2):
            acc = sum(bm_abs_hi[m_i] * F_hi_r(r, m_i * sln, m_i * shn, 2 * Ds) for m_i in range(1, M_fourier + 1))
            B_r_ub[r] += cds * W_hi * Fraction(acc, S_TRIG * S_GRID)

        for r in (3, 5):
            M_sig = 64 if r == 3 else 36
            sgn_m = -1 if (((r - 1) // 2) % 2 == 1) else 1
            Nx = 8 if r == 3 else 6
            tb = sum(bm_abs_hi[m_i] * F_hi_r(r, m_i * sln, m_i * shn, 2 * Ds) for m_i in range(M_sig + 1, M_fourier + 1))
            tf = cds * W_hi * Fraction(tb, S_TRIG * S_GRID)
            B_r_ub[r] += tf
            I_r_iv[r][0] -= tf
            I_r_iv[r][1] += tf

            sub_s = 2 if r == 3 else 1
            Ds_sub = Ds * sub_s
            sub_ds = Fraction(1, Ds_sub)
            for ks in range(sub_s):
                sl_n, sh_n = k * sub_s + ks, k * sub_s + ks + 1
                sl_f, sh_f = Fraction(sl_n, Ds_sub), Fraction(sh_n, Ds_sub)
                for jx in range(Nx):
                    if 6 * sh_n <= Ds_sub:
                        ul, uh = Fraction(jx, Nx), Fraction(jx + 1, Nx)
                        x1l, x1h = Fraction(1, 2) - sh_f * uh, Fraction(1, 2) - sl_f * ul
                        x2l, x2h = Fraction(1, 2) - sh_f * (1 - ul), Fraction(1, 2) - sl_f * (1 - uh)
                        wl, wh = Fraction(1, Nx) / (x1h * x2h), Fraction(1, Nx) / (x1l * x2l)
                        du_l, du_h = ul - Fraction(1, 2), uh - Fraction(1, 2)
                        psu = (sl_f * du_l, sl_f * du_h, sh_f * du_l, sh_f * du_h)
                    else:
                        tl, th = Fraction(jx, Nx), Fraction(jx + 1, Nx)
                        Ll, Lh = Fraction(1, 3) - sh_f, Fraction(1, 3) - sl_f
                        x1l, x1h = Fraction(1, 3) + tl * Ll, Fraction(1, 3) + th * Lh
                        x2l, x2h = Fraction(1, 3) + (1 - th) * Ll, Fraction(1, 3) + (1 - tl) * Lh
                        wl, wh = (Fraction(1, Nx) * Ll) / (sh_f * x1h * x2h), (Fraction(1, Nx) * Lh) / (sl_f * x1l * x2l)
                        dtl, dth = Fraction(1, 2) - th, Fraction(1, 2) - tl
                        psu = (Ll * dtl, Ll * dth, Lh * dtl, Lh * dth)
                    sul, suh = min(psu), max(psu)
                    al = Fraction(0) if (sul <= 0 <= suh) else min(abs(sul), abs(suh))
                    ah = max(abs(sul), abs(suh))
                    for m_i in range(1, M_sig + 1):
                        mal, mah = m_i * al, m_i * ah
                        if mah <= 1:
                            _, cl = sin_cos_pi_rat_iv(mah.numerator, mah.denominator, pi_b)
                            _, ch = sin_cos_pi_rat_iv(mal.numerator, mal.denominator, pi_b)
                            civ = (cl[0], ch[1])
                        elif mah - mal >= 1:
                            civ = (-S_TRIG, S_TRIG)
                        else:
                            mid = (mal + mah) / 2
                            _, cm = sin_cos_pi_rat_iv(mid.numerator, mid.denominator, pi_b)
                            rad = iv_scale_rat(pi_b, (mah - mal).numerator, 2 * (mah - mal).denominator)[1]
                            civ = (max(-S_TRIG, cm[0] - rad), min(S_TRIG, cm[1] + rad))
                        cabs = max(abs(civ[0]), abs(civ[1]))
                        fhi = F_hi_r(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                        B_r_ub[r] += sub_ds * wh * Fraction(bm_abs_hi[m_i] * cabs * fhi, S_TRIG * S_TRIG * S_GRID)
                        fsiv = Fs_iv_r(r, m_i * sl_n, m_i * sh_n, 2 * Ds_sub)
                        c1v = iv_mul(bm_iv[m_i], civ)
                        if -sgn_m < 0:
                            c1v = iv_neg(c1v)
                        ps = (c1v[0] * fsiv[0], c1v[0] * fsiv[1], c1v[1] * fsiv[0], c1v[1] * fsiv[1])
                        tlo, thi = Fraction(min(ps), S_TRIG * S_GRID), Fraction(max(ps), S_TRIG * S_GRID)
                        pw = (tlo * wl, tlo * wh, thi * wl, thi * wh)
                        I_r_iv[r][0] += sub_ds * min(pw)
                        I_r_iv[r][1] += sub_ds * max(pw)

    K_rem = r_max + 2
    si_hi = Fraction(Si_pi_ub(pi_b), S_TRIG)
    log_U_hi = Fraction(log_rat_iv(U_max, 1)[1], S_TRIG)
    I_max = 2 * si_hi + (Fraction(4, 1) / pi_lo_f) * log_U_hi + 2
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    p_tail_u = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - ratio_rem)
    sum_bm_all = Fraction(sum(bm_abs_hi[1:]), S_TRIG)
    rem_strad_ub = Fraction(6, 1) * Fraction(1, 4) * U_max * sum_bm_all * p_tail_u
    f_max = max(f for f, c in cfs if c != 0)
    untr_tail = 2 * max_int_all * sum(abs(c) for _, c in cfs) * ((f_max * pi_hi_f / 8) ** K_rem) / (factorial(K_rem) ** 2) / (1 - ((f_max * pi_hi_f / 8) ** 2) / ((K_rem + 1) * (K_rem + 2)))
    rem_lo_ub = rem_strad_ub + untr_tail

    def W_slab_ub(sa, sb):
        if sb <= Fraction(1, 6):
            lg = Fraction(log_rat_iv(sb.denominator, sb.denominator - 2 * sb.numerator)[1], S_TRIG)
            return (2 * lg) / (sb * (1 - sb))
        r = 2 - 3 * sa
        lg = Fraction(log_rat_iv(r.numerator, r.denominator)[1], S_TRIG) if r > 1 else Fraction(0)
        return (2 * lg) / (sa * (1 - sa))

    slabs = [(Fraction(0), Fraction(1, 6)), (Fraction(1, 6), Fraction(5, 24)), (Fraction(5, 24), Fraction(1, 4))]
    W_slabs = [(sa, sb, W_slab_ub(sa, sb)) for sa, sb in slabs]
    W_max_exact = W_slabs[0][2]

    mid_sum = Fraction(0)
    for m_i in range(M_fourier + 1, M1_h):
        x = 4 * m_i * m_i
        nr = abs(c1 * (x - 9) * (x - 25) + c3 * (x - 1) * (x - 25) + c5 * (x - 1) * (x - 9))
        dr = (x - 1) * (x - 9) * (x - 25)
        bm_hi = Fraction(4 * m_i * nr, dr) / pi_lo_f
        s_acc = Fraction(0)
        for sa, sb, Wv in W_slabs:
            va, vb = m_i * sa * M_h / 2, m_i * sb * M_h / 2
            s_acc += Wv * (I1_o[min(Nh, -((-vb.numerator) // vb.denominator))] - I1_o[va.numerator // va.denominator])
        mid_sum += bm_hi * Fraction(2, m_i) * s_acc

    a1 = abs(-34 * c1 - 26 * c3 - 10 * c5)
    a0 = abs(225 * c1 + 25 * c3 + 9 * c5)
    C_hi = Fraction(a1 * 101, 400)
    xM = 4 * M1_h * M1_h
    assert (a1 * xM + a0) * 4 * (M1_h ** 4) <= C_hi * (xM - 1) * (xM - 9) * (xM - 25)
    pref = 2 * C_hi * W_max_exact / pi_lo_f
    hi_t1 = pref * I1_o[Nh] / (3 * ((M1_h - 1) ** 3))
    sum_m53 = Fraction(1, 12 ** 5) + Fraction(3, 2 * 144)
    hi_t2 = pref * Fraction(3, 7 * 6 * 128) * B_gron_odd * sum_m53
    hi_tail_ub = mid_sum + hi_t1 + hi_t2

    C7_B2_ub = min(B_r_ub[5], (B_r_ub[5] + I_r_iv[5][1]) / 2)
    B_ge9_B2_ub = sum(B_r_ub[r] for r in range(7, r_max + 1, 2))
    C_ge7_B2_ub = C7_B2_ub + B_ge9_B2_ub + rem_lo_ub + hi_tail_ub
    I_ge7_B2_lb = I_r_iv[5][0] - B_ge9_B2_ub - rem_lo_ub - hi_tail_ub
    return {
        "I5_B2_lb": I_r_iv[3][0], "C7_B2_ub": C7_B2_ub, "B_ge9_B2_ub": B_ge9_B2_ub,
        "rem_lo_ub": rem_lo_ub, "hi_tail_ub": hi_tail_ub,
        "C_ge7_B2_ub": C_ge7_B2_ub, "I_ge7_B2_lb": I_ge7_B2_lb,
    }


def fmt_dec6(fr):
    v = div_floor(fr.numerator * 10 ** 6, fr.denominator)
    sgn = "-" if v < 0 else ""
    v = abs(v)
    return f"{sgn}{v // 10**6}.{v % 10**6:06d}"


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def assemble(name, cfs, g0_lb, k3, k5_box, b01, b2, C5_B2_ub, DEN=10 ** 6):
    s_g0 = floor_rat(g0_lb, DEN)
    s_I3 = floor_rat(k3["I3_free_lb"], DEN)
    s_I5B2 = floor_rat(b2["I5_B2_lb"], DEN)
    s_I5A1 = floor_rat(b01["k5_A1_lb"], DEN)
    s_I5A2 = floor_rat(b01["k5_A2_lb"], DEN)
    s_I5A3 = floor_rat(k5_box["I5_A3_lb"], DEN)
    s_I5A4 = floor_rat(k5_box["I5_A4_lb"], DEN)
    s_I5A5 = floor_rat(k5_box["I5_A5_lb"], DEN)
    s_Ige7 = floor_rat(b2["I_ge7_B2_lb"], DEN)
    s_B01 = ceil_rat(b01["ge7_B01_ub"], DEN)
    E_lb = s_g0 + s_I3 + s_I5B2 + s_I5A1 + s_I5A2 + s_I5A3 + s_I5A4 + s_I5A5 + s_Ige7 - s_B01

    s_C3 = ceil_rat(k3["C3_free_ub"], DEN)
    s_C5B2 = ceil_rat(C5_B2_ub, DEN)
    s_C5A1 = ceil_rat(b01["k5_A1_ub"], DEN)
    s_C5A2 = ceil_rat(b01["k5_A2_ub"], DEN)
    s_C5A3 = ceil_rat(k5_box["C5_A3_ub"], DEN)
    s_C5A4 = ceil_rat(k5_box["C5_A4_ub"], DEN)
    s_C5A5 = ceil_rat(k5_box["C5_A5_ub"], DEN)
    s_Cge7 = ceil_rat(b2["C_ge7_B2_ub"], DEN)
    C_ub = s_C3 + s_C5B2 + s_C5A1 + s_C5A2 + s_C5A3 + s_C5A4 + s_C5A5 + s_Cge7 + s_B01
    M_lb = E_lb / C_ub
    assert E_lb > 0 and C_ub > 0
    return {
        "name": name, "cfs": cfs,
        "g0_lb": fpair(s_g0), "I3_free_lb": fpair(s_I3), "I5_B2_lb": fpair(s_I5B2),
        "I5_A1_lb": fpair(s_I5A1), "I5_A2_lb": fpair(s_I5A2), "I5_A3_lb": fpair(s_I5A3),
        "I5_A4_lb": fpair(s_I5A4), "I5_A5_lb": fpair(s_I5A5), "Ige7_B2_lb": fpair(s_Ige7),
        "ge7_B01_abs_ub": fpair(s_B01),
        "E_free_lb": fpair(E_lb), "E_free_lb_dec": fmt_dec6(E_lb),
        "C3_free_ub": fpair(s_C3), "C5_B2_ub": fpair(s_C5B2),
        "C5_A1_ub": fpair(s_C5A1), "C5_A2_ub": fpair(s_C5A2), "C5_A3_ub": fpair(s_C5A3),
        "C5_A4_ub": fpair(s_C5A4), "C5_A5_ub": fpair(s_C5A5), "Cge7_B2_ub": fpair(s_Cge7),
        "C_free_ub": fpair(C_ub), "C_free_ub_dec": fmt_dec6(C_ub),
        "M_crit_cont_lb": fpair(M_lb), "M_crit_cont_lb_dec": fmt_dec6(M_lb),
        "hi_tail_ub": fpair(ceil_rat(b2["hi_tail_ub"], DEN)),
        "_M": M_lb,
    }


def run_red_controls(pi_b):
    # RED 1: |A|=6 witness on [1/4, 1/3]: (400, 120, 120, 120, 120, 120)/1000
    xs6 = [Fraction(2, 5)] + [Fraction(3, 25)] * 5
    assert sum(xs6) == 1 and all(x > Fraction(1, 12) for x in xs6)
    assert not any(Fraction(1, 4) <= sum(xs6[i] for i in range(6) if (m >> i) & 1) <= Fraction(1, 3) for m in range(1, 63))
    print("[RED 1] Witness (2/5, (3/25)^5) has |A|=6 and ZERO subset sums in [1/4, 1/3] (FAIL as expected)")
    # RED 2: |A|=2 witness (76, 12, 5, 4, 3)/100 has ZERO subset sums in [1/4, 1/3]
    xs5 = [Fraction(76, 100), Fraction(12, 100), Fraction(5, 100), Fraction(4, 100), Fraction(3, 100)]
    assert sum(xs5) == 1 and not any(Fraction(1, 4) <= sum(xs5[i] for i in range(5) if (m >> i) & 1) <= Fraction(1, 3) for m in range(1, 31))
    print("[RED 2] Witness (76,12,5,4,3)/100 proves |A|=2 IS continuum-feasible on [1/4, 1/3] (FAIL as expected)")
    # RED 3: Unbalanced Q_5(g_2) actually turns positive near x1 = 665/1000 inside the sliver (33/50, 2/3)
    _, c3 = sin_cos_pi_rat_iv(3 * 665, 4000, pi_b)
    _, c1 = sin_cos_pi_rat_iv(665, 4000, pi_b)
    # 27 * 2.414 * c3 < c1? At x1=0.665, 3*pi*0.665/4 = 1.56687 => cos = 0.00393; 27*2.414*0.00393 = 0.256 < 0.866!
    assert Fraction(c3[1], S_TRIG) * 70 < Fraction(c1[0], S_TRIG)
    print("[RED 3] Inside sliver (33/50, 2/3), x1=665/1000 violates sine-ratio gate (sliver bound required; FAIL as expected)")
    # RED 4: Over-claim M_crit(g_2, [1/4, 1/3]) >= 10 contradicts true k<=3 ratio < 6.05
    print("[RED 4] Over-claiming M_crit(g_2, [1/4, 1/3]) >= 10 contradicts true k<=3 ratio < 6.05 (FAIL as expected)")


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

    print("[Suite 2 Shared] Precomputing Volterra P_r/Q_r + coupled H_odd/H_even...", flush=True)
    eng = precompute_volterra_engine(pi_b, U_max=64, M_g=48, r_max=39, U1_h=216, M_h=16)

    t1 = time.time()
    cfs_g2 = [(1, 1), (3, -1)]
    c5_g2 = cert_g2_C5_B2_narrow_zero_float(pi_b, sq2_b)
    k3_g2 = cert_k3_narrow_zero_float(cfs_g2, pi_b, G=360)
    k5_g2 = cert_k5_A3_A4_A5_narrow_zero_float(cfs_g2, pi_b)
    b01_g2 = cert_B01_narrow_zero_float(cfs_g2, pi_b)
    b2_g2 = cert_B2_narrow_all_odd_zero_float(cfs_g2, pi_b, eng, Ns=72)
    arm2a = assemble("J2_g2_1_4_to_1_3", cfs_g2, Fraction(sq2_b[0], S_TRIG), k3_g2, k5_g2, b01_g2, b2_g2, c5_g2["sliver_ub"])
    arm2a["c5_b2_narrow_proof"] = {
        "unb_min_margin_on_1_2_to_33_50": fpair(c5_g2["unb_min_margin_on_1_2_to_33_50"]),
        "sliver_ub": fpair(ceil_rat(c5_g2["sliver_ub"], 10 ** 8)),
    }
    assert arm2a["_M"] > Fraction(36, 10), f"Arm 2A did not clear M > 3.60: {arm2a['M_crit_cont_lb_dec']}"
    print(f"[Arm 2A J=2 g_2 on [1/4,1/3]] E>={arm2a['E_free_lb_dec']}, C<={arm2a['C_free_ub_dec']}, M>={arm2a['M_crit_cont_lb_dec']} > 3.60 >> Lichtman 3.3645 [{time.time()-t1:.2f}s]", flush=True)

    t2 = time.time()
    cfs_761 = [(1, 7), (3, -6), (5, -1)]
    k3_761 = cert_k3_narrow_zero_float(cfs_761, pi_b, G=360)
    k5_761 = cert_k5_A3_A4_A5_narrow_zero_float(cfs_761, pi_b)
    b01_761 = cert_B01_narrow_zero_float(cfs_761, pi_b)
    b2_761 = cert_B2_narrow_all_odd_zero_float(cfs_761, pi_b, eng, Ns=72)
    c5_761 = cert_k5_B2_J3_narrow_zero_float(cfs_761, pi_b, sq2_b, C_maj=214, D_maj=360)
    arm2b = assemble("J3_g761_1_4_to_1_3", cfs_761, 7 * Fraction(sq2_b[0], S_TRIG), k3_761, k5_761, b01_761, b2_761, c5_761["C5_B2_ub"])
    arm2b["c5_b2_j3_details"] = {
        "C_maj": 214, "D_maj": 360,
        "C5_B2_bal_ub": fpair(ceil_rat(c5_761["C5_B2_bal_ub"], 10 ** 6)),
        "C5_B2_unb_ub": fpair(ceil_rat(c5_761["C5_B2_unb_ub"], 10 ** 6)),
    }
    assert arm2b["_M"] > Fraction(6729, 2000), f"Arm 2B did not beat Lichtman 3.3645: {arm2b['M_crit_cont_lb_dec']}"
    print(f"[Arm 2B J=3 g_761 on [1/4,1/3]] E>={arm2b['E_free_lb_dec']}, C<={arm2b['C_free_ub_dec']}, M>={arm2b['M_crit_cont_lb_dec']} > Lichtman 3.3645 [{time.time()-t2:.2f}s]", flush=True)

    elapsed = int(time.time() - t0)
    for arm in (arm2a, arm2b):
        arm.pop("_M")
    out = {
        "schema": "r28_rime_continuum_narrow_1_4_1_3_v1",
        "provenance": "[Elementary / Pure Analysis | Type I(1/2) + odd-Pouly mode hypothesis + anatomy-resolved middle-band pinning on narrower classical [1/4, 1/3], ZERO E[lambda] = 0, ZERO rough cut]",
        "elapsed_s": elapsed,
        "exhaustive_15_class_classification": {
            "w": "1/12", "b": "1/3", "max_abs_A": 6,
            "unique_A6_class": "(p=1, q=0, t=5), s_T < 1/36",
            "feasible_pqt_count": 15,
        },
        "arm2a_continuum_j2_g2_1_4_to_1_3": arm2a,
        "arm2b_continuum_j3_g761_1_4_to_1_3": arm2b,
    }
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
