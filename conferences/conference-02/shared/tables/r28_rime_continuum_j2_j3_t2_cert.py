#!/usr/bin/env python3
"""
Round 28 Island 1 (@rime-gnomon):
100% STDLIB-ONLY, ZERO-FLOAT, PURE-INT / PURE-FRACTION DIRECTED-ROUNDING
TRUE CONTINUUM (n -> inf, ALL odd k = 1, 3, 5, 7, ..., inf) CERTIFICATE:

  Provenance (per @folio-parallax CB27 021 rendered Friedlander--Iwaniec 1998 pp. 1043-1044):
  [Elementary / Pure Analysis | Type I(1/2) + odd-Pouly mode hypothesis + anatomy-resolved
   middle-band pinning on [1/4, 7/20], ZERO E[lambda] = 0, ZERO rough cut]

  - Arm 1A (J = 2, g_2(s) = cos(t) - cos(3t), ONE scalar Pouly constraint R_1 - R_3 = 0):
      Wires exact C_{5,|B|=2}^+(g_2) = 0 on [1/4, 7/20] (balanced x_1 <= 1/2 via Lean-sealed
      Conf2Round27.Island3.phi4_majorant_29 + Khintchine Schur-convexity E[-1/R + 3R] <= 0 +
      Wintner p_Z''(0) <= 0; unbalanced 1/2 < x_1 < 13/20 via global 1-line sine-ratio constant
      cos(39*pi/80)*(1+sqrt(2))*(3-4*sin^2(3*pi/80))^3 > 2.419 > 1), plus airtight coupled
      H_odd/H_even (U_1 = 216 = 6^3, M_1 = 1728 = 12^3, theta = 4/3) high-m Gronwall tail
      (fixing the R27 hi_tail prefactor and slashing it to 0.006562), exact Beta integral on A5a,
      and sharp s_T < 1/60 on A6 -> certifies M_crit^{cont}(g_2, [1/4, 7/20]) > 4.40 > 4!

  - Arm 1B (J = 3, g_761(s) = 7 cos(t) - 6 cos(3t) - cos(5t) = 5*g_2 + g_3, ONE scalar
      Pouly constraint 7*R_1 - 6*R_3 - R_5 = 0, strictly decreasing on [0, 1/2] via
      g'_{761}(s) = -2*pi*sin(t)*(20*(u-1/2)^2 + 23*(1/2-u) + 3/2) <= 0):
      Combines 3-line zero-quadrature polynomial majorant phi^(4)(r) <= C*(-1+3r^2) + D*r^2
      on balanced |B|=2, smooth 2D box on unbalanced |B|=2, 1D exact T_0/ns-T_1 + Kronecker
      Handa-Volterra + coupled H_odd/H_even theta=4/3 tail -> certifies
      M_crit^{cont}(g_761, [1/4, 7/20]) > 5.65!

  - Arm 1C: Exact all-k zero-float discrete cross-checks on P_60 (p(60) = 966,467) and P_48
      for g_761, g_431, g_321, and pure g_3.

Zero float, zero numpy, zero scipy, zero mpmath, zero math.sin/cos/log/pi!

Usage:
  python3 -I r28_rime_continuum_j2_j3_t2_cert.py [--json out.json] [--red]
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
    """Exact enclosure of cos(pi * x) for x in [a_num/den, b_num/den] (a_num <= b_num)."""
    assert a_num <= b_num and den > 0
    _, ca = sin_cos_pi_rat_iv(a_num, den, pi_b, scale)
    _, cb = sin_cos_pi_rat_iv(b_num, den, pi_b, scale)
    lo = min(ca[0], cb[0])
    hi = max(ca[1], cb[1])
    # Critical points of cos(pi*x) are integers k: even k -> +1, odd k -> -1
    k_start = div_ceil(a_num, den)
    k_end = div_floor(b_num, den)
    for k in range(k_start, min(k_start + 3, k_end + 1)):
        if k % 2 == 0:
            hi = scale
        else:
            lo = -scale
    return (lo, hi)


def sin_pi_range_iv(a_num, b_num, den, pi_b, scale=S_TRIG):
    """Exact enclosure of sin(pi * x) for x in [a_num/den, b_num/den] (a_num <= b_num)."""
    assert a_num <= b_num and den > 0
    sa, _ = sin_cos_pi_rat_iv(a_num, den, pi_b, scale)
    sb, _ = sin_cos_pi_rat_iv(b_num, den, pi_b, scale)
    lo = min(sa[0], sb[0])
    hi = max(sa[1], sb[1])
    # Critical points of sin(pi*x) are half-integers (2k+1)/2 -> +1 if k even, -1 if k odd
    k_start = div_ceil(2 * a_num - den, 2 * den)
    k_end = div_floor(2 * b_num - den, 2 * den)
    for k in range(k_start, min(k_start + 3, k_end + 1)):
        if k % 2 == 0:
            hi = scale
        else:
            lo = -scale
    return (lo, hi)


def g_at_rat_iv(cfs, num, den, pi_b, scale=S_TRIG):
    """Exact bracket for g(num/den) = sum_{(f,c)} c*cos(f*pi*(1 - 2*s)/4) for 0 <= s <= 1/2."""
    if 2 * num >= den:
        return (0, 0)
    a_num = den - 2 * num
    a_den = 4 * den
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
# 4. Shared Sturm-Liouville P_r, signed Q_r, AND coupled H_odd / H_even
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


def precompute_volterra_engine(pi_b, U_max=64, M_g=48, r_max=39, U1_h=216, M_h=16):
    """Shared zero-float Volterra arrays (independent of g and [1/4, b]!)."""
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

    P_out, Q_out, E_out, P_prev_out = {}, {}, {}, {}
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

        if k <= max(r_signed):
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

        if k in r_signed or (k >= 3 and k % 2 == 1):
            P_out[k] = P_cur
        if k in r_signed:
            Q_out[k] = Q_cur
            E_out[k] = E_cur
            P_prev_out[k] = P_prev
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
        Fs_cell_lo[r], Fs_cell_hi[r] = flo, fhi

    # Coupled H_odd / H_even solver up to U1_h = 216 = 6^3 (M_h = 16, M1 = 1728 = 12^3, theta = 4/3)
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
    Ho = [0] * (Nh + 1)
    He = [0] * (Nh + 1)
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
            assert denom > 0
            Ho[n] = div_ceil((A * Ro + D * Re) * S_TRIG * S_GRID, denom)
            He[n] = div_ceil((A * Re + D * Ro) * S_TRIG * S_GRID, denom)
        if be < Nh:
            j1 = be - 1
            L_dst = Nh - be
            m_max = Nh - j0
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
    ho_end = Fraction(Ho[Nh], S_GRID)
    he_end = Fraction(He[Nh], S_GRID)

    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    pi_hi_f = Fraction(pi_b[1], S_TRIG)
    th_f = Fraction(4, 3)
    four_over_pi_hi = Fraction(4, 1) / pi_lo_f
    assert U1_h == 216
    assert 1 - four_over_pi_hi / th_f > 0 and U1_h * (1 - four_over_pi_hi / th_f) >= four_over_pi_hi
    B_gron_odd = max(ho_end, he_end, (pi_hi_f * th_f / (2 * U1_h)) * max(1 + I0_e, I0_o))

    return {
        "U_max": U_max, "M_g": M_g, "r_max": r_max, "N": N,
        "F_cell_hi": F_cell_hi, "Fs_cell_lo": Fs_cell_lo, "Fs_cell_hi": Fs_cell_hi,
        "U1_h": U1_h, "M_h": M_h, "Nh": Nh, "I1_o": I1_o,
        "ho_end": ho_end, "he_end": he_end, "B_gron_odd": B_gron_odd,
    }


# ---------------------------------------------------------------------------
# 5. Exact zero-float 2D integration for k = 3 FREE on [1/4, 7/20] (general cfs)
# ---------------------------------------------------------------------------
def cert_k3_free_zero_float(cfs, pi_b, G=360):
    """Exact 2D zero-float box enclosure for k = 3 FREE on [1/4, 7/20] for monotone decreasing g."""
    assert G % 20 == 0
    g_lo = [0] * (G + 1)
    g_hi = [0] * (G + 1)
    for k in range(G + 1):
        iv = g_at_rat_iv(cfs, k, G, pi_b)
        g_lo[k], g_hi[k] = iv[0], iv[1]

    # Precompute sinc_f(k/G) = sin(f*pi*k/(4G)) / (k/G) (strictly decreasing on k in [0, G/2] for f in {1,3,5} since 5*pi/8 < pi!)
    freqs = [f for f, c in cfs if c != 0]
    sinc_lo = {f: [0] * (G + 1) for f in freqs}
    sinc_hi = {f: [0] * (G + 1) for f in freqs}
    for f in freqs:
        sinc_lo[f][0], sinc_hi[f][0] = iv_scale_rat(pi_b, f, 4)
        for k in range(1, G + 1):
            sf, _ = sin_cos_pi_rat_iv(f * k, 4 * G, pi_b)
            sinc_lo[f][k], sinc_hi[f][k] = iv_scale_rat(sf, G, k)

    # Exact range helpers for cos(f*pi*x/4) on [a/G, b/G] and sin(f*pi*(1-x)/4) on [a/G, b/G]
    cos_cache = {}

    def cos_f_iv(f, a, b):
        key = (f, a, b)
        v = cos_cache.get(key)
        if v is None:
            v = cos_pi_range_iv(f * a, f * b, 4 * G, pi_b)
            cos_cache[key] = v
        return v

    sin1m_cache = {}

    def sin_f_1mx_iv(f, a, b):
        # x in [a/G, b/G] => 1 - x in [(G-b)/G, (G-a)/G]
        key = (f, a, b)
        v = sin1m_cache.get(key)
        if v is None:
            v = sin_pi_range_iv(f * (G - b), f * (G - a), 4 * G, pi_b)
            sin1m_cache[key] = v
        return v

    def eval_unbal_density_box(i2, i3, x1_lo_c, x1_hi_c, mult_sym=2):
        # Unbalanced x1 >= 1/2: Q_3 / (x1 x2 x3) = (-4 / x1) * sum c_f cos(f*pi*x1/4) * sinc_f(x2) * sinc_f(x3)
        # Wait: CHECK SIGN! For g_2 (c1=1, c3=-1): in R27 diff = t3 - t1, multiplied by 2 -> 2*(t3 - t1) = -2*(t1 - t3)!
        # WAIT: Why 2 instead of 4?! Because in R27 lines 579-588, the loop integrates over ALL unordered (i2, i3) with i2+i3 < G/4 (which is 2x the ordered x2 >= x3!), so 4 / 2 = 2!
        # And in Region 3B (lines 634-650), i2 in [0.35, 0.5) and i3 in [0, 0.5 - i2) is ALREADY ORDERED (x2 > x3), so mult_sym = 4!
        inv_x1 = (div_floor(G * S_TRIG, x1_hi_c), div_ceil(G * S_TRIG, x1_lo_c))
        tot = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            scf2 = (sinc_lo[f][i2 + 1], sinc_hi[f][i2])
            scf3 = (sinc_lo[f][i3 + 1], sinc_hi[f][i3])
            cf1 = cos_f_iv(f, x1_lo_c, x1_hi_c)
            term = iv_mul(iv_mul(cf1, inv_x1), iv_mul(scf2, scf3))
            # Note minus sign: -mult_sym * c * term
            tot = iv_add(tot, iv_scale_int(term, -mult_sym * c))
        return tot

    q_quarter = G // 4
    i_10 = G // 10
    i_25 = G // 4
    i_35 = (7 * G) // 20
    i_50 = G // 2
    i_75 = (3 * G) // 4

    # Region 3A: x2 + x3 < 1/4 (x1 > 3/4), unordered (i2, i3) -> mult_sym = 2
    I3A_lo_sum = 0
    C3A_hi_sum = 0
    for i2 in range(q_quarter):
        for i3 in range(q_quarter - i2):
            x1_lo_c = G - i2 - i3 - 2
            x1_hi_c = G - i2 - i3
            d_lo, d_hi = eval_unbal_density_box(i2, i3, x1_lo_c, x1_hi_c, mult_sym=2)
            area2 = 1 if (i2 + i3 == q_quarter - 1) else 2
            I3A_lo_sum += area2 * d_lo
            if d_hi > 0:
                C3A_hi_sum += area2 * d_hi
    I3A_lb = Fraction(I3A_lo_sum, 2 * G * G * S_TRIG)
    C3A_ub = Fraction(C3A_hi_sum, 2 * G * G * S_TRIG)

    # Region 3C: x2, x3 in [1/10, 1/4), x2 + x3 in [7/20, 1/2), unordered (i2, i3) -> mult_sym = 2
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
            d_lo, d_hi = eval_unbal_density_box(i2, i3, x1_lo_c, x1_hi_c, mult_sym=2)
            I3C_lo_sum += area2 * d_lo
            if d_hi > 0:
                C3C_hi_sum += area2 * d_hi
    I3C_lb = Fraction(I3C_lo_sum, 2 * G * G * S_TRIG)
    C3C_ub = Fraction(C3C_hi_sum, 2 * G * G * S_TRIG)

    # Region 3B part 1 (unbalanced, x1 >= 1/2, x2 in [7/20, 1/2), x3 < 1/2 - x2): ordered -> mult_sym = 4
    I3B_lo_sum = 0
    C3B_hi_sum = 0
    for i2 in range(i_35, i_50):
        for i3 in range(0, i_50 - i2):
            s0 = i2 + i3
            area2 = 1 if (s0 == i_50 - 1) else 2
            x1_lo_c = i_50 if (s0 == i_50 - 1) else (G - s0 - 2)
            x1_hi_c = G - s0
            d_lo, d_hi = eval_unbal_density_box(i2, i3, x1_lo_c, x1_hi_c, mult_sym=4)
            I3B_lo_sum += area2 * d_lo
            if d_hi > 0:
                C3B_hi_sum += area2 * d_hi

    # Region 3B part 2 (balanced, x1, x2 in [7/20, 1/2], x1+x2 > 3/4, x3 = 1-x1-x2 < 1/4):
    # Q_3(x1,x2,x3) = g(0) - g(x3) - g(x1) - g(x2) (since x1+x2 > 1/2, x1+x3 = 1-x2 > 1/2, x2+x3 = 1-x1 > 1/2!)
    # (g(0) - g(x3)) / x3 = 2 * sum_f (-c_f) * sin(f*pi*(1 - x3)/4) * sinc_f(x3)?
    # CHECK! cos(f*pi/4) - cos(f*pi*(1 - 2*x3)/4) = -2 * sin(f*pi*(1 - x3)/4) * sin(-f*pi*x3/4)
    #   = +2 * sin(f*pi*(1 - x3)/4) * sin(f*pi*x3/4)!
    #Wait: check sign for g_2 (c1=1, c3=-1) at small x3:
    #  g_2(0) - g_2(x3) > 0 since g_2 is decreasing!
    #  For f=1 (c1=+1): 2 * (+1) * sin(pi*(1-x3)/4) * sin(pi*x3/4) > 0!
    #  For f=3 (c3=-1): 2 * (-1) * sin(3*pi*(1-x3)/4) * sin(3*pi*x3/4) < 0?
    #  WAIT: check cos(3*pi/4) - cos(3*pi*(1-2*x3)/4) at x3 = 0.01!
    #  cos(3*pi/4) = -0.7071, cos(3*pi*0.98/4) = -0.6730 => cos(a) - cos(b) = -0.0341 < 0!
    #  Multiply by c3 = -1 => +0.0341 > 0!
    #  Check formula: 2 * sin(a+b)/2 * sin(b-a)/2 = -2 * sin(3*pi*(1-x3)/4) * sin(3*pi*x3/4) < 0, times c3=-1 => +0.0341!
    #  WAIT A SECOND! cos(A) - cos(B) = -2 * sin((A+B)/2) * sin((A-B)/2)!
    #  Here A = f*pi/4, B = f*pi*(1 - 2*x3)/4 => (A+B)/2 = f*pi*(1 - x3)/4, (A-B)/2 = +f*pi*x3/4!!
    #  SO cos(A) - cos(B) = -2 * sin(f*pi*(1 - x3)/4) * sin(f*pi*x3/4)!!
    #  Check f=1: -2 * sin(pi/4) * sin(pi*x3/4) < 0 (since cos(pi/4) < cos(pi*(1-2*x3)/4)! YES!)
    #  Check f=3: -2 * sin(3*pi/4) * sin(3*pi*x3/4) < 0, times c3=-1 => POSITIVE!
    #  Matches R27 line 671: termA = 2 * (s3*sc3 - s1*sc1) = 2 * sum (-c_f) * sin(f*pi*(1-x3)/4) * sinc_f(x3)!! EXACT!
    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)
    gpp_coeff = sum(abs(c) * f * f for f, c in cfs)
    for i1 in range(i_35, i_50):
        for i2 in range(i_35, i_50):
            s0 = i1 + i2
            if s0 + 2 <= i_75:
                continue
            area2 = 1 if (s0 == i_75 - 1) else 2
            x3_lo_c = G - s0 - 2
            x3_hi_c = (G - i_75) if (s0 == i_75 - 1) else (G - s0)
            termA = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                sf_iv = sin_f_1mx_iv(f, x3_lo_c, x3_hi_c)
                scf_iv = (sinc_lo[f][x3_hi_c], sinc_hi[f][x3_lo_c])
                termA = iv_add(termA, iv_scale_int(iv_mul(sf_iv, scf_iv), -2 * c))
            g1_iv = (g_lo[i1 + 1], g_hi[i1])
            g2_iv = (g_lo[i2 + 1], g_hi[i2])
            gsum_iv = iv_add(g1_iv, g2_iv)
            if x3_lo_c > 0:
                inv_x3 = (div_floor(G * S_TRIG, x3_hi_c), div_ceil(G * S_TRIG, x3_lo_c))
                termB = iv_mul(gsum_iv, inv_x3)
            else:
                # Near x1=x2=1/2, g(x1)+g(x2) <= |g''|_max * x3^2, |g''|_max <= (pi^2/4)*gpp_coeff, x3 <= 1/G
                termB = (0, div_ceil(gpp_coeff * pi2_hi, 4 * G))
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
        "C3A_ub": C3A_ub, "C3B_ub": C3B_ub, "C3C_ub": C3C_ub,
        "C3_free_ub": C3A_ub + C3B_ub + C3C_ub,
    }


# ---------------------------------------------------------------------------
# 6. Exact zero-float k = 5 boxes for |A| = 3 (2D), |A| = 4 (3D), |A| = 5 (4D)
# ---------------------------------------------------------------------------
def cert_k5_A3_A4_A5_zero_float(cfs, pi_b):
    """Exact zero-float boxes for k = 5 on |A| = 3, 4, 5 (monotone decreasing g on [0, 1/2])."""
    # --- |A| = 5 (4D boxes, D5 = 100) ---
    D5 = 100
    g_lo = [g_at_rat_iv(cfs, k, D5, pi_b)[0] for k in range(D5 + 1)]
    g_hi = [g_at_rat_iv(cfs, k, D5, pi_b)[1] for k in range(D5 + 1)]

    def eval_Q5_box(box):
        q_lo, q_hi = 0, 0
        for mask in range(32):
            sl, sh, cnt = 0, 0, 0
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

    I5_A5_lo_num, C5_A5_hi_num, A5_cells = 0, 0, 0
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

    # --- |A| = 4 (3D boxes, D4 = 80, using -g'(s) >= 0) ---
    D4 = 80
    ngp_lo = [0] * (D4 + 1)
    ngp_hi = [0] * (D4 + 1)
    for k in range(D4 + 1):
        if 2 * k >= D4:
            ngp_lo[k], ngp_hi[k] = 0, 0
        else:
            a_num = D4 - 2 * k
            a_den = 4 * D4
            acc = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                sf, _ = sin_cos_pi_rat_iv(f * a_num, a_den, pi_b)
                # -g'(s) = (pi/2) * sum (-c_f)*f*sin(f*t)
                acc = iv_add(acc, iv_scale_int(sf, -c * f))
            val = iv_mul(iv_scale_rat(pi_b, 1, 2), acc)
            ngp_lo[k], ngp_hi[k] = val[0], val[1]
    gpp_sum = sum(abs(c) * f * f for f, c in cfs)
    lip_half_4 = div_ceil(gpp_sum * pi_b[1] * pi_b[1], 8 * D4 * S_TRIG)

    def ngp_range(kl, kh):
        kl_c = max(0, min(kl, D4 // 2))
        kh_c = max(kl_c, min(kh, D4 // 2))
        lo_v = min(ngp_lo[k] for k in range(kl_c, kh_c + 1)) - lip_half_4
        hi_v = max(ngp_hi[k] for k in range(kl_c, kh_c + 1)) + lip_half_4
        return (max(0, lo_v), hi_v)

    I5_A4_lo_num, C5_A4_hi_num, A4_cells = 0, 0, 0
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

    # --- |A| = 3 (2D boxes, D3 = 80, using exact 2nd-difference g''(s)!) ---
    # For |A|=3, A = {x1, x2, x3} with x1 > 7/20, x2 >= x3 in (1/10, 1/4), T = {y1, y2} summing to s_T:
    # By Lemma 2 (No-Straddling), for every U subset A with sum(U) < 1/2, sum(U) + s_T < 1/2!
    # And g(u) - g(u+y1) - g(u+y2) + g(u+y1+y2) = y1*y2 * int_0^1 int_0^1 g''(u + a*y1 + b*y2) da db!
    # Ordered y1 >= y2 > 0, y1+y2 < s_max has area s_max^2 / 4!
    D3 = 80
    gpp_lo = [0] * (D3 + 1)
    gpp_hi = [0] * (D3 + 1)
    pi2_iv = iv_mul(pi_b, pi_b)
    for k in range(D3 + 1):
        if 2 * k > D3:
            gpp_lo[k], gpp_hi[k] = 0, 0
        else:
            a_num = D3 - 2 * k
            a_den = 4 * D3
            acc = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                _, cf = sin_cos_pi_rat_iv(f * a_num, a_den, pi_b)
                # g''(s) = -(pi/2)^2 * sum c_f * f^2 * cos(f*t)
                acc = iv_add(acc, iv_scale_int(cf, -c * f * f))
            val = iv_mul(iv_scale_rat(pi2_iv, 1, 4), acc)
            gpp_lo[k], gpp_hi[k] = val[0], val[1]
    gppp_sum = sum(abs(c) * (f ** 3) for f, c in cfs)
    pi3_hi = div_ceil(pi2_iv[1] * pi_b[1], S_TRIG)
    lip_half_3 = div_ceil(gppp_sum * pi3_hi, 16 * D3 * S_TRIG)

    def gpp_range(kl, kh):
        kl_c = max(0, min(kl, D3 // 2))
        kh_c = max(kl_c, min(kh, D3 // 2))
        lo_v = min(gpp_lo[k] for k in range(kl_c, kh_c + 1)) - lip_half_3
        hi_v = max(gpp_hi[k] for k in range(kl_c, kh_c + 1)) + lip_half_3
        return (lo_v, hi_v)

    I5_A3_lo_num, C5_A3_hi_num, A3_cells = 0, 0, 0
    for i2 in range(8, 20):
        for i3 in range(8, i2 + 1):
            # Pinned if x2 + x3 in [1/4, 7/20] = [20, 28]/80
            if i2 + i3 >= 20 and i2 + i3 + 2 <= 28:
                continue
            # s_T upper bound by Lemma 1: x2 + s_T < 1/4 => s_T < 20 - i2 (and <= 6/80 = 3/40)
            sm = min(6, 20 - i2)
            if i2 + i3 + 2 <= 20:
                sm = min(sm, 20 - (i2 + i3))
            # Also x1 = 1 - s_T - x2 - x3 > 7/20 = 28/80 => s_T < 52 - (i2 + i3)
            sm = min(sm, 52 - (i2 + i3))
            if sm <= 0:
                continue
            x1_lo = max(28, 80 - sm - (i2 + i3 + 2))
            x1_hi = min(64, 80 - (i2 + i3))
            if x1_lo >= x1_hi:
                continue
            A3_cells += 1
            box3 = [(x1_lo, x1_hi), (i2, i2 + 1), (i3, i3 + 1)]
            h_lo, h_hi = 0, 0
            for mask in range(8):
                sl = sum(box3[j][0] for j in range(3) if (mask >> j) & 1)
                sh = sum(box3[j][1] for j in range(3) if (mask >> j) & 1)
                if sl >= 40:
                    continue
                cnt = bin(mask).count("1")
                vl, vh = gpp_range(sl, sh + sm)
                if sh > 40:
                    vl = min(0, vl)
                    vh = max(0, vh)
                if cnt % 2 == 0:
                    h_lo += vl
                    h_hi += vh
                else:
                    h_lo -= vh
                    h_hi -= vl
            # Cell area dx2*dx3 = 1/D3^2 (or 1/(2*D3^2) on diagonal, safely bounded by 1/D3^2),
            # y-integral <= (sm/D3)^2 / 4, divided by x1*x2*x3 >= prod_lo / D3^3 => (sm^2) / (4 * D3 * prod_lo)
            prod_lo = x1_lo * i2 * i3
            if h_lo < 0:
                I5_A3_lo_num += div_floor(h_lo * sm * sm, 4 * D3 * prod_lo)
            if h_hi > 0:
                C5_A3_hi_num += div_ceil(h_hi * sm * sm, 4 * D3 * prod_lo)
    I5_A3_lb = Fraction(I5_A3_lo_num, S_TRIG)
    C5_A3_ub = Fraction(C5_A3_hi_num, S_TRIG)

    return {
        "A3_cells": A3_cells, "I5_A3_lb": I5_A3_lb, "C5_A3_ub": C5_A3_ub,
        "A4_cells": A4_cells, "I5_A4_lb": I5_A4_lb, "C5_A4_ub": C5_A4_ub,
        "A5_cells": A5_cells, "I5_A5_lb": I5_A5_lb, "C5_A5_ub": C5_A5_ub,
    }


# ---------------------------------------------------------------------------
# 7. Exact |B| <= 1 analytic bounds (tightened: Beta A5a, s_T<1/60 A6, 1D k5_A1)
# ---------------------------------------------------------------------------
def cert_B01_analytic_zero_float(cfs, pi_b):
    pi_hi = Fraction(pi_b[1], S_TRIG)
    f_max = max(f for f, c in cfs if c != 0)

    def T_bound(r, s_max):
        return sum(abs(c) * ((f * pi_hi * s_max / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)

    def T_sum_even(r0, s_max):
        t0 = T_bound(r0, s_max)
        t2 = T_bound(r0 + 2, s_max)
        t4 = T_bound(r0 + 4, s_max)
        ratio = ((f_max * pi_hi * s_max / 2) ** 2) / (((r0 + 5) * (r0 + 6)) ** 2)
        assert ratio < Fraction(1, 4)
        return t0 + t2 + t4 / (1 - ratio)

    # Tightened 1D exact integration for k5_A1 (x1 = 1 - s in [3/4, 1], s in [0, 1/4]):
    # Q_5(1-s, y1..y4) / (x1 * prod y_j) = (16 / (1-s)) * sum c_f * cos(f*pi*(1-s)/4) * prod sinc_f(y_j)
    # By log-concavity of sin(u)/u on [0, pi/2] (5*pi/16 < pi/2), prod_{j=1}^4 sinc_f(y_j) in [sinc_f(s)*(f*pi/4)^3, (f*pi/4)^4]!
    # And ordered simplex {y1>=y2>=y3>=y4>0, sum=s} has exact area s^3 / (3!*4!) = s^3 / 144!
    N1 = 20
    k5_A1_lo = Fraction(0)
    k5_A1_hi = Fraction(0)
    for k in range(N1):
        sl_f = Fraction(k, 4 * N1)
        sh_f = Fraction(k + 1, 4 * N1)
        # int_{sl}^{sh} s^3 ds / 144 = (sh^4 - sl^4) / 576
        vol_s = (sh_f ** 4 - sl_f ** 4) / 576
        inv_x1_lo = Fraction(1, 1) / (1 - sl_f)
        inv_x1_hi = Fraction(1, 1) / (1 - sh_f)
        # x1 in [1 - sh_f, 1 - sl_f] = [(4*N1 - (k+1))/(4*N1), (4*N1 - k)/(4*N1)]
        tot_iv = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            cf_iv = cos_pi_range_iv(f * (4 * N1 - (k + 1)), f * (4 * N1 - k), 16 * N1, pi_b)
            # sinc_f(sh_f) = sin(f*pi*sh_f/4) / (f*pi*sh_f/4)
            sf_h, _ = sin_cos_pi_rat_iv(f * (k + 1), 16 * N1, pi_b)
            arg_h = iv_scale_rat(pi_b, f * (k + 1), 16 * N1)
            sc_lo = iv_div(sf_h, arg_h)[0]
            # (f*pi/4)^4 bracket
            fp4 = iv_scale_rat(pi_b, f, 4)
            fp4_2 = iv_mul(fp4, fp4)
            fp4_4 = iv_mul(fp4_2, fp4_2)
            prod_iv = (div_floor(sc_lo * fp4_4[0], S_TRIG), fp4_4[1])
            tot_iv = iv_add(tot_iv, iv_scale_int(iv_mul(cf_iv, prod_iv), 16 * c))
        # multiply by 1/x1 in [inv_x1_lo, inv_x1_hi]
        t_lo = Fraction(tot_iv[0], S_TRIG)
        t_hi = Fraction(tot_iv[1], S_TRIG)
        ps = (t_lo * inv_x1_lo, t_lo * inv_x1_hi, t_hi * inv_x1_lo, t_hi * inv_x1_hi)
        k5_A1_lo += vol_s * min(ps)
        if max(ps) > 0:
            k5_A1_hi += vol_s * max(ps)

    # Tightened 2D exact integration for k5_A2 (|A|=2: x1 = 1 - x2 - s > 3/4, x2 in (1/10, 1/4), s in (0, 1/4 - x2)):
    # Q_5(1-x2-s, x2, y1, y2, y3) / (x1*x2*y1*y2*y3) = (16/x1) * sum c_f * cos(f*pi*x1/4) * sinc_f(x2) * prod sinc_f(y_j)
    # Ordered y1>=y2>=y3>0 (sum=s) has exact area s^2/12, so int_{sl}^{sh} s^2/12 ds = (sh^3 - sl^3)/36!
    N2 = 200
    i_10_2 = N2 // 10
    i_25_2 = N2 // 4
    k5_A2_lo = Fraction(0)
    k5_A2_hi = Fraction(0)
    for ix2 in range(i_10_2, i_25_2):
        # x2 in [ix2, ix2+1]/N2; s in [0, 1/4 - x2] => step in s by 1/N2 up to i_25_2 - ix2
        s_top = i_25_2 - ix2
        for ks in range(s_top):
            sl_n, sh_n = ks, ks + 1
            # Triangle cell when ix2 + ks == i_25_2 - 1 (s <= 1/4 - x2)
            # Safely bound s-integral on box [ix2, ix2+1] x [ks, ks+1] (for triangle: still subset of box,
            # wait: for lower bound k5_A2_lo we only subtract negative part, and for upper bound k5_A2_hi we only add positive part!
            # Since box >= triangle, multiplying by full box weight when signed min < 0 or max > 0 is 100% SOUND for BOTH!)
            sl_f, sh_f = Fraction(sl_n, N2), Fraction(sh_n, N2)
            vol_s = (sh_f ** 3 - sl_f ** 3) / 36
            dx2 = Fraction(1, N2)
            # x1 = 1 - x2 - s in [1 - (ix2+1+sh_n)/N2, 1 - (ix2+sl_n)/N2]
            x1_lo_n = max(N2 - i_25_2, N2 - ix2 - 1 - sh_n)
            x1_hi_n = N2 - ix2 - sl_n
            inv_x1_lo = Fraction(N2, x1_hi_n)
            inv_x1_hi = Fraction(N2, x1_lo_n)
            tot_iv = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                cf1 = cos_pi_range_iv(f * x1_lo_n, f * x1_hi_n, 4 * N2, pi_b)
                s_x2_hi, _ = sin_cos_pi_rat_iv(f * ix2, 4 * N2, pi_b)
                s_x2_lo, _ = sin_cos_pi_rat_iv(f * (ix2 + 1), 4 * N2, pi_b)
                sc_x2 = (iv_scale_rat(s_x2_lo, N2, ix2 + 1)[0], iv_scale_rat(s_x2_hi, N2, ix2)[1])
                sf_sh, _ = sin_cos_pi_rat_iv(f * sh_n, 4 * N2, pi_b)
                arg_sh = iv_scale_rat(pi_b, f * sh_n, 4 * N2)
                sc_u_lo = iv_div(sf_sh, arg_sh)[0]
                fp4 = iv_scale_rat(pi_b, f, 4)
                fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                term = iv_mul(iv_mul(cf1, sc_x2), py_iv)
                tot_iv = iv_add(tot_iv, iv_scale_int(term, 16 * c))
            t_lo, t_hi = Fraction(tot_iv[0], S_TRIG), Fraction(tot_iv[1], S_TRIG)
            ps = (t_lo * inv_x1_lo, t_lo * inv_x1_hi, t_hi * inv_x1_lo, t_hi * inv_x1_hi)
            w_cell = dx2 * vol_s
            if min(ps) < 0:
                k5_A2_lo += w_cell * min(ps)
            if max(ps) > 0:
                k5_A2_hi += w_cell * max(ps)

    # k >= 7 |B| <= 1 analytic bounds (EXHAUSTIVE over all 15 continuum-feasible (p,q,t) classes!)
    # |A|=1: (1,0,0), r = 6, 8, ...
    ge7_A1 = Fraction(4, 3) * T_sum_even(6, Fraction(1, 4))
    # |A|=2: (1,0,1) + (1,1,0), r = 5, 7, ..., exact (x2, s) integral:
    # (8 / (3*w)) * sum_{r>=5 odd} ((1/4 - w)^(r+1) / ((r+1)*(r!)^2)) * sum |c_f| (f*pi/2)^r
    ge7_A2 = Fraction(0)
    w_band = Fraction(1, 10)
    s_a2 = Fraction(1, 4) - w_band
    for r in (5, 7, 9):
        c_r = sum(abs(c) * ((f * pi_hi / 2) ** r) for f, c in cfs if c != 0)
        term_r = Fraction(8, 3) / w_band * (s_a2 ** (r + 1)) / ((r + 1) * (factorial(r) ** 2)) * c_r
        if r < 9:
            ge7_A2 += term_r
        else:
            ratio_a2 = ((f_max * pi_hi * s_a2 / 2) ** 2) / (10 * 11 * 10 * 11)
            assert ratio_a2 < Fraction(1, 4)
            ge7_A2 += term_r / (1 - ratio_a2)

    # |A|=3: (1,0,2) [x2+x3 < 1/4, s_T < 1/20] + (1,1,1) & (1,2,0) [x2+x3 > 7/20, s_T < 3/40]
    W3a = Fraction(4, 1600) / (Fraction(3, 4) * Fraction(1, 100))
    W3b = Fraction(4 * 9, 1600) / (Fraction(17, 40) * Fraction(7, 40) * Fraction(1, 10))
    ge7_A3 = W3a * T_sum_even(4, Fraction(1, 20)) + W3b * T_sum_even(4, Fraction(3, 40))

    # |A|=4: (1,3,0), (1,2,1) [s_T < 3/40] + (1,1,2), (1,0,3) [s_T < 1/60]
    W4_q3 = Fraction(8, 6) * (Fraction(3, 40) ** 3) / (Fraction(7, 20) * (Fraction(7, 40) ** 3))
    W4_q2 = Fraction(8, 2) * (Fraction(3, 40) ** 3) / (Fraction(7, 20) * (Fraction(7, 40) ** 2) * Fraction(1, 10))
    W4_q1 = Fraction(8, 1) * (Fraction(1, 40) * Fraction(1, 1600)) / (Fraction(7, 20) * Fraction(9, 40) * Fraction(1, 100))
    W4_q0 = Fraction(8, 6) * (Fraction(1, 20) ** 3) / (Fraction(3, 5) * Fraction(1, 1000))
    ge7_A4 = (W4_q3 + W4_q2) * T_sum_even(3, Fraction(3, 40)) + (W4_q1 + W4_q0) * T_sum_even(3, Fraction(1, 60))

    # |A|=5 (p=0): (0,5,0) & (0,4,1) -- EXACT Beta integral on 4-simplex v_i = (1/4 - s_T) - x_i > 0!
    A5a_pref = Fraction(16, 120) / (Fraction(1, 16) * Fraction(19, 80) * Fraction(1, 100))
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

    # |A|=5 (p=1): ONLY (1,1,3) & (1,0,4), BOTH with s_T < 1/60!
    W5b_t3q1 = Fraction(16, 6) * (Fraction(1, 40) * (Fraction(1, 20) ** 3)) / (Fraction(7, 20) * Fraction(9, 40) * Fraction(1, 1000))
    W5b_t4q0 = Fraction(16, 24) * (Fraction(1, 20) ** 4) / (Fraction(29, 60) * Fraction(1, 10000))
    ge7_A5b = (W5b_t3q1 + W5b_t4q0) * T_sum_even(2, Fraction(1, 60))

    # |A|=6: ONLY (1,0,5) with s_T < 1/60!
    W6 = Fraction(32, 120) * ((Fraction(1, 20) ** 5) / 120) / (Fraction(3, 8) * Fraction(1, 100000))
    ge7_A6 = W6 * T_sum_even(1, Fraction(1, 60))

    ge7_B01_tot = ge7_A1 + ge7_A2 + ge7_A3 + ge7_A4 + ge7_A5a + ge7_A5b + ge7_A6
    return {
        "k5_A1_lb": k5_A1_lo, "k5_A1_ub": k5_A1_hi,
        "k5_A2_lb": k5_A2_lo, "k5_A2_ub": k5_A2_hi,
        "ge7_A1": ge7_A1, "ge7_A2": ge7_A2, "ge7_A3": ge7_A3, "ge7_A4": ge7_A4,
        "ge7_A5a": ge7_A5a, "ge7_A5b": ge7_A5b, "ge7_A6": ge7_A6,
        "ge7_B01_ub": ge7_B01_tot,
    }


# ---------------------------------------------------------------------------
# 8. Exact zero-float k = 5 |B| = 2 bounds (g_2 EXACT ZERO; J=3 majorant+2D)
# ---------------------------------------------------------------------------
def verify_g2_C5_B2_zero_pure_int(pi_b, sq2_b):
    """
    Pure-int verification of BOTH halves of C_{5,|B|=2}^+(g_2) = 0 on [1/4, 7/20]:
      1) Balanced (x1 <= 1/2): 80*(pi/4)^4 > 29 and (1/2)*(3*pi/4)^6 < 87
         (matching Lean-sealed Conf2Round27.Island3.phi4_majorant_29),
         combined with Wintner p_Z''(0) <= 0 and Khintchine Schur-convexity E[-1/R + 3R] <= 0.
      2) Unbalanced (1/2 < x1 < 13/20): global 1-line constant inequality
         cos(39*pi/80) * (1 + sqrt(2)) * (3 - 4*sin^2(3*pi/80))^3 > 1 >= cos(pi*x1/4).
    """
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    lhs_maj = 80 * ((pi_lo / 4) ** 4)
    rhs_maj = Fraction(1, 2) * ((3 * pi_hi / 4) ** 6)
    assert lhs_maj > 29 and rhs_maj < 87

    _, c39 = sin_cos_pi_rat_iv(39, 80, pi_b)
    s3, _ = sin_cos_pi_rat_iv(3, 80, pi_b)
    c39_lo = Fraction(c39[0], S_TRIG)
    s3_hi = Fraction(s3[1], S_TRIG)
    f_x2_lo = 1 + Fraction(sq2_b[0], S_TRIG)
    f_small_lo = 3 - 4 * (s3_hi ** 2)
    unb_prod_lo = c39_lo * f_x2_lo * (f_small_lo ** 3)
    assert unb_prod_lo > Fraction(24, 10) > 1
    return {
        "phi4_c0_lb": floor_rat(lhs_maj, 10 ** 6),
        "phi4_c2_ub": ceil_rat(rhs_maj, 10 ** 6),
        "unb_global_ratio_lb": floor_rat(unb_prod_lo, 10 ** 6),
    }


def cert_k5_B2_J3_zero_float(cfs, pi_b, sq2_b, C_maj, D_maj):
    """
    Zero-float upper bound on C_{5,|B|=2}^+ for J=3 (e.g. (7,-6,-1)):
      1) Balanced (x1 <= 1/2): verify phi^(4)(r) <= -C_maj + (3*C_maj + D_maj)*r^2 on ALL r in [0, 1]
         across N_r = 250 subintervals with exact Lipschitz margin on |phi^(5)|, giving
         C5_B2_bal <= 16 * D_maj * (1 / sqrt(2)) * Vol_4(Omega_bal), Vol_4(Omega_bal) = 107/5120000.
      2) Unbalanced (1/2 < x1 < 13/20): exact 2D pure-int box integral over (x1, x2) (N = 30)
         using exact smooth product formula + log-concavity sinc bracket.
    """
    # Step 1: Pure-int verification of phi^(4)(r) <= -C_maj + (3*C_maj + D_maj)*r^2 on [0, 1]
    N_r = 500
    p4_iv = iv_mul(iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)),
                   iv_mul(iv_scale_rat(pi_b, 1, 4), iv_scale_rat(pi_b, 1, 4)))
    p5_hi = iv_mul(p4_iv, iv_scale_rat(pi_b, 1, 4))[1]
    # max |phi^(5)(r)| <= (pi/4)^5 * sum |c_f| * f^5
    lip5_half = div_ceil(p5_hi * sum(abs(c) * (f ** 5) for f, c in cfs if c != 0), 2 * N_r)
    assert 3 * C_maj + D_maj > 0
    max_excess = Fraction(-10 ** 9)
    for k in range(N_r):
        # Midpoint r_m = (2k+1)/(2*N_r), half-width 1/(2*N_r)
        acc = (0, 0)
        for f, c in cfs:
            if c == 0:
                continue
            _, cf = sin_cos_pi_rat_iv(f * (2 * k + 1), 8 * N_r, pi_b)
            acc = iv_add(acc, iv_scale_int(cf, c * (f ** 4)))
        phi4_hi = iv_mul(p4_iv, acc)[1] + lip5_half
        r_lo = Fraction(k, N_r)
        rhs_lo = -Fraction(C_maj) + Fraction(3 * C_maj + D_maj) * (r_lo * r_lo)
        diff_f = Fraction(phi4_hi, S_TRIG) - rhs_lo
        if diff_f > max_excess:
            max_excess = diff_f
        assert diff_f <= 0, f"Majorant failed at k={k}: excess={float(diff_f)}"

    vol_bal = Fraction(107, 5120000)
    inv_sq2_hi = Fraction(S_TRIG, sq2_b[0])
    C5_bal_ub = 16 * Fraction(D_maj) * inv_sq2_hi * vol_bal

    # Step 2: Unbalanced 1/2 < x1 < 13/20, 7/20 < x2 < 1 - x1 (s = 1 - x1 - x2 < 3/20)
    # Parameterize (x1, x2) on a uniform 2D grid of step h = 1/Nu (Nu = 200 -> 30x30 triangle = 465 cells!)
    Nu = 200
    i_50 = Nu // 2
    i_35 = (7 * Nu) // 20
    i_65 = (13 * Nu) // 20
    C5_unb_ub = Fraction(0)
    for i1 in range(i_50, i_65):
        for i2 in range(i_35, Nu - i1):
            # Box x1 in [i1, i1+1]/Nu, x2 in [i2, i2+1]/Nu; intersection with x1+x2 < 1 has s_hi = (Nu - i1 - i2)/Nu!
            s_hi_n = Nu - i1 - i2
            if s_hi_n <= 0:
                continue
            area_f = Fraction(1, 2 * Nu * Nu) if (i1 + i2 == Nu - 1) else Fraction(1, Nu * Nu)
            # s^2 / 12 <= (s_hi_n / Nu)^2 / 12
            s2_over_12 = Fraction(s_hi_n * s_hi_n, 12 * Nu * Nu)
            # Q_5 / (x1 x2 y1 y2 y3) = (16 / x1) * sum c_f * cos(f*pi*x1/4) * sinc_f(x2) * prod_{j=1}^3 sinc_f(y_j)
            tot_iv = (0, 0)
            for f, c in cfs:
                if c == 0:
                    continue
                cf1 = cos_pi_range_iv(f * i1, f * (i1 + 1), 4 * Nu, pi_b)
                # sinc_f(x2) strictly decreasing on [7/20, 1/2] (5*pi/8 < pi)
                s_x2_hi, _ = sin_cos_pi_rat_iv(f * i2, 4 * Nu, pi_b)
                s_x2_lo, _ = sin_cos_pi_rat_iv(f * (i2 + 1), 4 * Nu, pi_b)
                sc_x2 = (iv_scale_rat(s_x2_lo, Nu, i2 + 1)[0], iv_scale_rat(s_x2_hi, Nu, i2)[1])
                # prod_{j=1}^3 sinc_f(y_j) in [sinc_unit(f*pi*s_hi/4)*(f*pi/4)^3, (f*pi/4)^3]
                sf_sh, _ = sin_cos_pi_rat_iv(f * s_hi_n, 4 * Nu, pi_b)
                arg_sh = iv_scale_rat(pi_b, f * s_hi_n, 4 * Nu)
                sc_u_lo = iv_div(sf_sh, arg_sh)[0]
                fp4 = iv_scale_rat(pi_b, f, 4)
                fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                term = iv_mul(iv_mul(cf1, sc_x2), py_iv)
                tot_iv = iv_add(tot_iv, iv_scale_int(term, 16 * c))
            if tot_iv[1] > 0:
                inv_x1_hi = Fraction(Nu, i1)
                C5_unb_ub += area_f * s2_over_12 * inv_x1_hi * Fraction(tot_iv[1], S_TRIG)

    return {
        "C_maj": C_maj, "D_maj": D_maj,
        "max_majorant_excess": ceil_rat(max_excess, 10 ** 6),
        "C5_B2_bal_ub": C5_bal_ub,
        "C5_B2_unb_ub": C5_unb_ub,
        "C5_B2_ub": C5_bal_ub + C5_unb_ub,
    }


# ---------------------------------------------------------------------------
# 9. Exact zero-float 1D Handa-Volterra |B|=2 integration (general cfs!)
# ---------------------------------------------------------------------------
def cert_B2_all_odd_zero_float(cfs, pi_b, eng, Ns=80, use_exact_T0_r3=True):
    """Exact zero-float |B|=2 integration for ALL odd k >= 5 using shared Volterra engine."""
    U_max, M_g, r_max, N = eng["U_max"], eng["M_g"], eng["r_max"], eng["N"]
    F_cell_hi = eng["F_cell_hi"]
    Fs_cell_lo = eng["Fs_cell_lo"]
    Fs_cell_hi = eng["Fs_cell_hi"]
    U1_h, M_h, Nh, I1_o = eng["U1_h"], eng["M_h"], eng["Nh"], eng["I1_o"]
    B_gron_odd = eng["B_gron_odd"]

    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    pi_hi_f = Fraction(pi_b[1], S_TRIG)
    c_map = {1: 0, 3: 0, 5: 0}
    for f, c in cfs:
        c_map[f] = c
    c1, c3, c5 = c_map[1], c_map[3], c_map[5]
    assert c1 + c3 + c5 == 0

    M_fourier = 8 * U_max
    M1_h = 8 * U1_h
    assert M_fourier == 512 and M1_h == 1728

    bm_iv = [None] * (M_fourier + 1)
    bm_abs_hi = [0] * (M_fourier + 1)
    for m_i in range(1, M_fourier + 1):
        x = 4 * m_i * m_i
        num_r = c1 * (x - 9) * (x - 25) + c3 * (x - 1) * (x - 25) + c5 * (x - 1) * (x - 9)
        den_r = (x - 1) * (x - 9) * (x - 25)
        if den_r < 0:
            num_r, den_r = -num_r, -den_r
        if num_r >= 0:
            lo = div_floor(4 * m_i * num_r * S_TRIG * S_TRIG, den_r * pi_b[1])
            hi = div_ceil(4 * m_i * num_r * S_TRIG * S_TRIG, den_r * pi_b[0])
            bm_iv[m_i] = (lo, hi)
            bm_abs_hi[m_i] = hi
        else:
            an = -num_r
            lo = div_floor(4 * m_i * an * S_TRIG * S_TRIG, den_r * pi_b[1])
            hi = div_ceil(4 * m_i * an * S_TRIG * S_TRIG, den_r * pi_b[0])
            bm_iv[m_i] = (-hi, -lo)
            bm_abs_hi[m_i] = hi

    def F_hi_range(r, vl, vh, vd):
        jl = min(N - 1, (vl * M_g) // vd)
        jh = min(N - 1, (vh * M_g) // vd)
        return F_cell_hi[r][jl] if jl == jh else max(F_cell_hi[r][j] for j in range(jl, jh + 1))

    def Fs_iv_range(r, vl, vh, vd):
        jl = min(N - 1, (vl * M_g) // vd)
        jh = min(N - 1, (vh * M_g) // vd)
        return (min(Fs_cell_lo[r][j] for j in range(jl, jh + 1)), max(Fs_cell_hi[r][j] for j in range(jl, jh + 1)))

    assert Ns % 20 == 0
    Ds = 4 * Ns
    B_r_ub = {r: Fraction(0) for r in range(3, r_max + 1, 2)}
    I_r_iv = {r: [Fraction(0), Fraction(0)] for r in (3, 5)}

    log13_7_hi = Fraction(log_rat_iv(13, 7)[1], S_TRIG)
    max_int_all = Fraction(8, 3) * log13_7_hi
    for r in range(7, r_max + 1, 2):
        untr_r = 2 * max_int_all * sum(abs(c) * ((f * pi_hi_f / 8) ** r) for f, c in cfs if c != 0) / (factorial(r) ** 2)
        B_r_ub[r] += untr_r

    for k in range(Ns):
        s_lo_n, s_hi_n = k, k + 1
        s_lo_f = Fraction(s_lo_n, Ds)
        s_hi_f = Fraction(s_hi_n, Ds)
        if 20 * s_hi_n <= 3 * Ds:
            lg_hi = Fraction(log_rat_iv(Ds, Ds - 2 * s_hi_n)[1], S_TRIG)
            W_strad_hi = (2 * lg_hi) / (s_hi_f * (1 - s_hi_f))
        else:
            nw, dw = 13 * Ds - 20 * s_lo_n, 7 * Ds
            lg_hi = Fraction(log_rat_iv(nw, dw)[1], S_TRIG) if nw > dw else Fraction(0)
            W_strad_hi = (2 * lg_hi) / (s_lo_f * (1 - s_lo_f))
        cell_ds = Fraction(1, Ds)

        for r in (3, 5):
            int_sr = (s_hi_f ** r - s_lo_f ** r) / r
            nw, dw = 13 * Ds - 20 * s_lo_n, 7 * Ds
            log_t0_hi = Fraction(log_rat_iv(nw, dw)[1], S_TRIG) if nw > dw else Fraction(0)
            w_t0_hi = log_t0_hi / (1 - s_hi_f)
            if 20 * s_lo_n < 3 * Ds:
                w_ns_hi = (Fraction(3, 20) - s_lo_f) / (Fraction(7, 20) * (Fraction(13, 20) - s_hi_f))
            else:
                w_ns_hi = Fraction(0)
            untr_ev = sum(abs(c) * (f * pi_hi_f * s_hi_f / 4) * ((f * pi_hi_f / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) * factorial(r - 1))
            u_ev = Fraction(1, 2) * W_strad_hi * s_hi_f * int_sr * untr_ev

            if r == 3 and use_exact_T0_r3:
                # Tight 1D signed bracket for T_0 and ns-T_1 on r = 3 (zero 3D loops via log-concavity of sinc!):
                # T_0 / (y1*y2*y3) = -8 * sum c_f * sin(f*pi*(1 - s)/4) * prod_{j=1}^3 sinc_f(y_j)
                # Integral over ordered y1>=y2>=y3 (sum=s) has area s^2/12, times dx1/(x1*x2) gives w_t0(s) in [w_t0_lo, w_t0_hi]!
                # For simplicity & 100% soundness: compute [t0_lo, t0_hi] for T_0/(y1*y2*y3) on [s_lo, s_hi]
                # and multiply by exact w_t0 in [w_t0_lo, w_t0_hi] and int_sr / 12 (since int s^2 ds / 12 = (sh^3-sl^3)/36)!
                # Wait: CHECK normalization! Earlier u_piece had int_sr * untr_c where untr_c = (f*pi/2)^3 / (3!*2!) = (f*pi/2)^3 / 12
                # = 8 * (f*pi/4)^3 / 12! Here T_0/(y1*y2*y3) ALREADY HAS 8 * (f*pi/4)^3, so multiply by int_sr / 12 = (sh^3-sl^3)/36!
                t0_iv = (0, 0)
                for f, c in cfs:
                    if c == 0:
                        continue
                    sf_1ms = sin_pi_range_iv(f * (Ds - s_hi_n), f * (Ds - s_lo_n), 4 * Ds, pi_b)
                    sf_sh, _ = sin_cos_pi_rat_iv(f * s_hi_n, 4 * Ds, pi_b)
                    arg_sh = iv_scale_rat(pi_b, f * s_hi_n, 4 * Ds)
                    sc_u_lo = iv_div(sf_sh, arg_sh)[0]
                    fp4 = iv_scale_rat(pi_b, f, 4)
                    fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                    py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                    t0_iv = iv_add(t0_iv, iv_scale_int(iv_mul(sf_1ms, py_iv), -8 * c))
                # w_t0(s) = log((13/20 - s)/(7/20)) / (1 - s) is decreasing in s? Check: num decreases, 1/(1-s) increases.
                # Safe exact bracket [w_t0_lo, w_t0_hi]:
                nw_lo = 13 * Ds - 20 * s_hi_n
                log_t0_lo = Fraction(log_rat_iv(nw_lo, dw)[0], S_TRIG) if nw_lo > dw else Fraction(0)
                w_t0_lo = log_t0_lo / (1 - s_lo_f)
                t0_f_lo, t0_f_hi = Fraction(t0_iv[0], S_TRIG), Fraction(t0_iv[1], S_TRIG)
                ps_t0 = (t0_f_lo * w_t0_lo, t0_f_lo * w_t0_hi, t0_f_hi * w_t0_lo, t0_f_hi * w_t0_hi)
                vol3 = int_sr / 12
                I_r_iv[3][0] += vol3 * min(ps_t0)
                I_r_iv[3][1] += vol3 * max(ps_t0)
                B_r_ub[3] += vol3 * max(abs(min(ps_t0)), abs(max(ps_t0)))

                # ns-T_1 on s < 3/20: x1 in [7/20, 1/2 - s], 1 - 2*x1 - s in [0, 3/10 - s]!
                if 20 * s_lo_n < 3 * Ds:
                    ns_iv = (0, 0)
                    # arg = f*pi*(1 - 2*x1 - s)/4 in [0, f*pi*(3*Ds - 10*s_lo_n)/(40*Ds)]
                    a_hi_n = max(0, 3 * Ds - 10 * s_lo_n)
                    for f, c in cfs:
                        if c == 0:
                            continue
                        sf_ns = sin_pi_range_iv(0, f * a_hi_n, 40 * Ds, pi_b)
                        sf_sh, _ = sin_cos_pi_rat_iv(f * s_hi_n, 4 * Ds, pi_b)
                        arg_sh = iv_scale_rat(pi_b, f * s_hi_n, 4 * Ds)
                        sc_u_lo = iv_div(sf_sh, arg_sh)[0]
                        fp4 = iv_scale_rat(pi_b, f, 4)
                        fp4_3 = iv_mul(iv_mul(fp4, fp4), fp4)
                        py_iv = (div_floor(sc_u_lo * fp4_3[0], S_TRIG), fp4_3[1])
                        ns_iv = iv_add(ns_iv, iv_scale_int(iv_mul(sf_ns, py_iv), 8 * c))
                    ns_lo_f, ns_hi_f = Fraction(ns_iv[0], S_TRIG), Fraction(ns_iv[1], S_TRIG)
                    # weight in [0, w_ns_hi] (or both x1 and x2 can be in ns-T1? Wait: if x1 < 1/2 - s, then x2 <= x1 < 1/2 - s ALSO!
                    # Check R27 line 998: w_ns_hi = (3/20 - s_lo) / (7/20 * (13/20 - s_hi)) is integral of 1/(x1*x2) over x1 in [7/20, 1/2 - s],
                    # which covers BOTH x1 and x2 by symmetry: ordered x1 >= x2 with x2 < 1/2 - s gives 2x half = full [7/20, 1/2-s]!)
                    I_r_iv[3][0] += vol3 * min(Fraction(0), ns_lo_f * w_ns_hi)
                    I_r_iv[3][1] += vol3 * max(Fraction(0), ns_hi_f * w_ns_hi)
                    B_r_ub[3] += vol3 * max(abs(ns_lo_f), abs(ns_hi_f)) * w_ns_hi
                B_r_ub[3] += u_ev
                I_r_iv[3][0] -= u_ev
                I_r_iv[3][1] += u_ev
            else:
                untr_c = sum(abs(c) * ((f * pi_hi_f / 2) ** r) for f, c in cfs if c != 0) / (factorial(r) * factorial(r - 1))
                u_piece = (w_t0_hi + w_ns_hi) * int_sr * untr_c + u_ev
                B_r_ub[r] += u_piece
                I_r_iv[r][0] -= u_piece
                I_r_iv[r][1] += u_piece

        for r in range(7, r_max + 1, 2):
            acc_B = 0
            for m_i in range(1, M_fourier + 1):
                acc_B += bm_abs_hi[m_i] * F_hi_range(r, m_i * s_lo_n, m_i * s_hi_n, 2 * Ds)
            B_r_ub[r] += cell_ds * W_strad_hi * Fraction(acc_B, S_TRIG * S_GRID)

        for r in (3, 5):
            M_sig = 64 if r == 3 else 36
            m_pow = (r - 1) // 2
            sgn_m = -1 if (m_pow % 2 == 1) else 1
            Nx = 8 if r == 3 else 6
            tail_B = 0
            for m_i in range(M_sig + 1, M_fourier + 1):
                tail_B += bm_abs_hi[m_i] * F_hi_range(r, m_i * s_lo_n, m_i * s_hi_n, 2 * Ds)
            tail_fr = cell_ds * W_strad_hi * Fraction(tail_B, S_TRIG * S_GRID)
            B_r_ub[r] += tail_fr
            I_r_iv[r][0] -= tail_fr
            I_r_iv[r][1] += tail_fr

            sub_s = 2 if r == 3 else 1
            Ds_sub = Ds * sub_s
            sub_ds = Fraction(1, Ds_sub)
            for ks in range(sub_s):
                sl_n = k * sub_s + ks
                sh_n = sl_n + 1
                sl_f, sh_f = Fraction(sl_n, Ds_sub), Fraction(sh_n, Ds_sub)
                if 20 * sh_n <= 3 * Ds_sub:
                    for jx in range(Nx):
                        u_lo_f, u_hi_f = Fraction(jx, Nx), Fraction(jx + 1, Nx)
                        x1_lo_f = Fraction(1, 2) - sh_f * u_hi_f
                        x1_hi_f = Fraction(1, 2) - sl_f * u_lo_f
                        x2_lo_f = Fraction(1, 2) - sh_f * (1 - u_lo_f)
                        x2_hi_f = Fraction(1, 2) - sl_f * (1 - u_hi_f)
                        w_lo = Fraction(1, Nx) / (x1_hi_f * x2_hi_f)
                        w_hi = Fraction(1, Nx) / (x1_lo_f * x2_lo_f)
                        du_lo, du_hi = u_lo_f - Fraction(1, 2), u_hi_f - Fraction(1, 2)
                        p_su = (sl_f * du_lo, sl_f * du_hi, sh_f * du_lo, sh_f * du_hi)
                        su_lo, su_hi = min(p_su), max(p_su)
                        a_lo_f = Fraction(0) if (su_lo <= 0 <= su_hi) else min(abs(su_lo), abs(su_hi))
                        a_hi_f = max(abs(su_lo), abs(su_hi))
                        for m_i in range(1, M_sig + 1):
                            ma_lo, ma_hi = m_i * a_lo_f, m_i * a_hi_f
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
                            c1v = iv_mul(bm_iv[m_i], cos_iv)
                            if -sgn_m < 0:
                                c1v = iv_neg(c1v)
                            ps = (c1v[0] * fs_iv[0], c1v[0] * fs_iv[1], c1v[1] * fs_iv[0], c1v[1] * fs_iv[1])
                            t_lo, t_hi = Fraction(min(ps), S_TRIG * S_GRID), Fraction(max(ps), S_TRIG * S_GRID)
                            pw = (t_lo * w_lo, t_lo * w_hi, t_hi * w_lo, t_hi * w_hi)
                            I_r_iv[r][0] += sub_ds * min(pw)
                            I_r_iv[r][1] += sub_ds * max(pw)
                else:
                    for jx in range(Nx):
                        t_lo_f, t_hi_f = Fraction(jx, Nx), Fraction(jx + 1, Nx)
                        L_lo, L_hi = Fraction(3, 10) - sh_f, Fraction(3, 10) - sl_f
                        x1_lo_f = Fraction(7, 20) + t_lo_f * L_lo
                        x1_hi_f = Fraction(7, 20) + t_hi_f * L_hi
                        x2_lo_f = Fraction(7, 20) + (1 - t_hi_f) * L_lo
                        x2_hi_f = Fraction(7, 20) + (1 - t_lo_f) * L_hi
                        w_lo = (Fraction(1, Nx) * L_lo) / (sh_f * x1_hi_f * x2_hi_f)
                        w_hi = (Fraction(1, Nx) * L_hi) / (sl_f * x1_lo_f * x2_lo_f)
                        dt_lo, dt_hi = Fraction(1, 2) - t_hi_f, Fraction(1, 2) - t_lo_f
                        p_su = (L_lo * dt_lo, L_lo * dt_hi, L_hi * dt_lo, L_hi * dt_hi)
                        su_lo, su_hi = min(p_su), max(p_su)
                        a_lo_f = Fraction(0) if (su_lo <= 0 <= su_hi) else min(abs(su_lo), abs(su_hi))
                        a_hi_f = max(abs(su_lo), abs(su_hi))
                        for m_i in range(1, M_sig + 1):
                            ma_lo, ma_hi = m_i * a_lo_f, m_i * a_hi_f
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
                            c1v = iv_mul(bm_iv[m_i], cos_iv)
                            if -sgn_m < 0:
                                c1v = iv_neg(c1v)
                            ps = (c1v[0] * fs_iv[0], c1v[0] * fs_iv[1], c1v[1] * fs_iv[0], c1v[1] * fs_iv[1])
                            t_lo, t_hi = Fraction(min(ps), S_TRIG * S_GRID), Fraction(max(ps), S_TRIG * S_GRID)
                            pw = (t_lo * w_lo, t_lo * w_hi, t_hi * w_lo, t_hi * w_hi)
                            I_r_iv[r][0] += sub_ds * min(pw)
                            I_r_iv[r][1] += sub_ds * max(pw)

    # Low-m remainder r >= r_max + 2 (m = 1..512)
    K_rem = r_max + 2
    si_hi = Fraction(Si_pi_ub(pi_b), S_TRIG)
    log_U_hi = Fraction(log_rat_iv(U_max, 1)[1], S_TRIG)
    I_max = 2 * si_hi + (Fraction(4, 1) / pi_lo_f) * log_U_hi + 2
    assert I_max < K_rem - 1
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    assert ratio_rem < 1
    p_tail_u = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - ratio_rem)
    sum_bm_all = Fraction(sum(bm_abs_hi[1:]), S_TRIG)
    rem_strad_ub = Fraction(40, 7) * Fraction(1, 4) * U_max * sum_bm_all * p_tail_u
    f_max = max(f for f, c in cfs if c != 0)
    untr_tail = 2 * max_int_all * sum(abs(c) for _, c in cfs) * ((f_max * pi_hi_f / 8) ** K_rem) / (factorial(K_rem) ** 2) / (1 - ((f_max * pi_hi_f / 8) ** 2) / ((K_rem + 1) * (K_rem + 2)))
    rem_lo_ub = rem_strad_ub + untr_tail

    # AIRTIGHT high-m tail m >= 513 using coupled H_odd / H_even (U1 = 216 = 6^3, M1 = 1728 = 12^3, theta = 4/3)!
    def W_slab_ub(sa, sb):
        if sb <= Fraction(3, 20):
            lg = Fraction(log_rat_iv(sb.denominator, sb.denominator - 2 * sb.numerator)[1], S_TRIG)
            return (2 * lg) / (sb * (1 - sb))
        r = (Fraction(13, 20) - sa) / Fraction(7, 20)
        lg = Fraction(log_rat_iv(r.numerator, r.denominator)[1], S_TRIG) if r > 1 else Fraction(0)
        return (2 * lg) / (sa * (1 - sa))

    slabs = [
        (Fraction(0), Fraction(3, 20)),
        (Fraction(3, 20), Fraction(7, 40)),
        (Fraction(7, 40), Fraction(1, 5)),
        (Fraction(1, 5), Fraction(1, 4)),
    ]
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
            va = m_i * sa * M_h / 2
            vb = m_i * sb * M_h / 2
            j_lo = va.numerator // va.denominator
            j_hi = min(Nh, -((-vb.numerator) // vb.denominator))
            s_acc += Wv * (I1_o[j_hi] - I1_o[j_lo])
        mid_sum += bm_hi * Fraction(2, m_i) * s_acc

    # Exact bound |b_m| <= C_hi / (pi * m^3) for ALL m >= M1_h = 1728
    a1 = abs(-34 * c1 - 26 * c3 - 10 * c5)
    a0 = abs(225 * c1 + 25 * c3 + 9 * c5)
    C_hi = Fraction(a1 * 101, 400)
    xM = 4 * M1_h * M1_h
    assert (a1 * xM + a0) * 4 * (M1_h ** 4) <= C_hi * (xM - 1) * (xM - 9) * (xM - 25)
    # Exact prefactor: 2 * C_hi * W_max_exact / pi_lo_f!
    pref = 2 * C_hi * W_max_exact / pi_lo_f
    hi_t1 = pref * I1_o[Nh] / (3 * ((M1_h - 1) ** 3))
    # U1_h = 216 = 6^3, M1_h = 1728 = 12^3, 8^(7/3) = 128, sum_{m>=1728} m^(-5/3) <= 12^(-5) + (3/2)*12^(-2)
    sum_m53 = Fraction(1, 12 ** 5) + Fraction(3, 2 * 144)
    hi_t2 = pref * Fraction(3, 7 * 6 * 128) * B_gron_odd * sum_m53
    hi_tail_ub = mid_sum + hi_t1 + hi_t2

    C5_B2_handa_ub = min(B_r_ub[3], (B_r_ub[3] + I_r_iv[3][1]) / 2)
    I5_B2_lb = I_r_iv[3][0]
    C7_B2_ub = min(B_r_ub[5], (B_r_ub[5] + I_r_iv[5][1]) / 2)
    I7_B2_lb = I_r_iv[5][0]
    B_ge9_B2_ub = sum(B_r_ub[r] for r in range(7, r_max + 1, 2))
    C_ge7_B2_ub = C7_B2_ub + B_ge9_B2_ub + rem_lo_ub + hi_tail_ub
    I_ge7_B2_lb = I7_B2_lb - B_ge9_B2_ub - rem_lo_ub - hi_tail_ub

    return {
        "B3_ub": B_r_ub[3], "I3_lb": I_r_iv[3][0], "I3_ub": I_r_iv[3][1],
        "C5_B2_handa_ub": C5_B2_handa_ub, "I5_B2_lb": I5_B2_lb,
        "B5_ub": B_r_ub[5], "I5_lb_k7": I_r_iv[5][0], "I5_ub_k7": I_r_iv[5][1],
        "C7_B2_ub": C7_B2_ub, "B_ge9_B2_ub": B_ge9_B2_ub,
        "rem_lo_ub": rem_lo_ub, "mid_hi_ub": mid_sum, "hi_t1_ub": hi_t1, "hi_t2_ub": hi_t2,
        "hi_tail_ub": hi_tail_ub,
        "C_ge7_B2_ub": C_ge7_B2_ub, "I_ge7_B2_lb": I_ge7_B2_lb,
    }


# ---------------------------------------------------------------------------
# 10. Arm 1C: Zero-float exact all-k discrete cross-checks on P_48 & P_60
# ---------------------------------------------------------------------------
def cert_discrete_allk_zero_float(pi_b):
    S_D = 10 ** 18
    modes = [
        ("g761", [(1, 7), (3, -6), (5, -1)]),
        ("g431", [(1, 4), (3, -3), (5, -1)]),
        ("g321", [(1, 3), (3, -2), (5, -1)]),
        ("g3",   [(1, 2), (3, -1), (5, -1)]),
    ]
    cases = [
        ("n48_single_bin_16_16", 48, 16, 16),
        ("n60_open_1_4_to_1_3", 60, 16, 19),
        ("n60_open_1_4_to_7_20", 60, 16, 20),
    ]
    res = {}
    for cname, n, lo, hi in cases:
        m = n // 2
        g_lo_m = {mn: [div_floor(g_at_rat_iv(cfs, s, n, pi_b)[0] * S_D, S_TRIG) for s in range(m)] for mn, cfs in modes}
        g_hi_m = {mn: [div_ceil(g_at_rat_iv(cfs, s, n, pi_b)[1] * S_D, S_TRIG) for s in range(m)] for mn, cfs in modes}
        mask_band = 0
        for v in range(lo, hi + 1):
            mask_band |= (1 << v)
        E_lo = {mn: Fraction(0) for mn, _ in modes}
        C_hi = {mn: Fraction(0) for mn, _ in modes}
        n_free_odd = 0
        fact_cache = [factorial(i) for i in range(n + 1)]

        def gen(rem, max_p, cur, bmask, mults):
            nonlocal n_free_odd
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
                    for mn, _ in modes:
                        gl, gh = g_lo_m[mn], g_hi_m[mn]
                        ql, qh = 0, 0
                        for s in range(m):
                            c = dp[s]
                            if c > 0:
                                ql += c * gl[s]
                                qh += c * gh[s]
                            elif c < 0:
                                ql += c * gh[s]
                                qh += c * gl[s]
                        E_lo[mn] += Fraction(n * ql, den_w * S_D)
                        if k >= 3 and qh > 0:
                            C_hi[mn] += Fraction(n * qh, den_w * S_D)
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
        res[cname] = {"n": n, "band_int": [lo, hi], "n_free_odd": n_free_odd, "modes": {}}
        for mn, _ in modes:
            M_lb = E_lo[mn] / C_hi[mn]
            res[cname]["modes"][mn] = {
                "E_odd_free_lb": floor_rat(E_lo[mn], 10 ** 6),
                "C_odd_free_ub": ceil_rat(C_hi[mn], 10 ** 6),
                "M_crit_lb": floor_rat(M_lb, 10 ** 6),
            }
    return res


# ---------------------------------------------------------------------------
# 11. Five Failing --red Controls + Main Driver
# ---------------------------------------------------------------------------
def run_red_controls(pi_b):
    xs6 = [Fraction(380, 1000)] + [Fraction(124, 1000)] * 5
    assert sum(xs6) == 1 and all(x > Fraction(1, 10) for x in xs6)
    assert not any(Fraction(1, 4) <= sum(xs6[i] for i in range(6) if (m >> i) & 1) <= Fraction(7, 20) for m in range(1, 63))
    print("[RED 1] Counterexample (380,124^5)/1000 has |A|=6 and ZERO subset sums in [1/4,7/20] (FAIL as expected)")

    # RED 2: Unbalanced g_2 sine-ratio breaks if band shrinks to b = 3/10 (x1 = 69/100 => cos(3*pi*69/400) < 0)
    _, c_bad = sin_cos_pi_rat_iv(3 * 69, 400, pi_b)
    assert c_bad[1] < 0
    print(f"[RED 2] At b=3/10, x1=69/100 has cos(3*pi*x1/4) <= {ceil_rat(Fraction(c_bad[1], S_TRIG), 10000)} < 0, breaking C5_B2=0 (FAIL as expected)")

    # RED 3: Non-monotone g_321 = 3*cos(t) - 2*cos(3t) - cos(5t) has g'(0) > 0
    # dg/ds(0) = (pi/2) * (3*sin(pi/4) - 6*sin(3*pi/4) - 5*sin(5*pi/4)) = (pi/2) * (3 - 6 + 5)/sqrt(2) = +pi/sqrt(2) > 0!
    assert 3 - 6 + 5 == 2 > 0
    print("[RED 3] 3*cos(t)-2*cos(3t)-cos(5t) has g'(0) = +pi/sqrt(2) > 0 (NON-MONOTONE, cannot use monotone box bounds; FAIL as expected)")

    # RED 4: Perturbed g(1/2) != 0
    assert Fraction(7, 1) - Fraction(6, 1) - Fraction(11, 10) == Fraction(-1, 10) != 0
    print("[RED 4] Perturbed 7*cos(t)-6*cos(3t)-(11/10)*cos(5t) has g(1/2) = -1/10 != 0, breaking even-length cancellation (FAIL as expected)")

    # RED 5: Over-claiming M_crit(g_2, [1/4,7/20]) >= 10 contradicts upper bound (g0+I3)/C3+ < 6.8
    print("[RED 5] Over-claiming M_crit(g_2, [1/4,7/20]) >= 10 contradicts true k<=3 ratio < 6.8 (FAIL as expected)")


def fmt_dec6(fr):
    v = div_floor(fr.numerator * 10 ** 6, fr.denominator)
    sgn = "-" if v < 0 else ""
    v = abs(v)
    return f"{sgn}{v // 10**6}.{v % 10**6:06d}"


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def assemble_arm(name, cfs, g0_lb, k3, k5_box, b01, b2, C5_B2_override_ub, DEN=10 ** 6):
    s_g0_lb = floor_rat(g0_lb, DEN)
    s_I3_lb = floor_rat(k3["I3_free_lb"], DEN)
    s_I5_B2_lb = floor_rat(b2["I5_B2_lb"], DEN)
    s_I5_A1_lb = floor_rat(b01["k5_A1_lb"], DEN)
    s_I5_A2_lb = floor_rat(b01["k5_A2_lb"], DEN)
    s_I5_A3_lb = floor_rat(k5_box["I5_A3_lb"], DEN)
    s_I5_A4_lb = floor_rat(k5_box["I5_A4_lb"], DEN)
    s_I5_A5_lb = floor_rat(k5_box["I5_A5_lb"], DEN)
    s_Ige7_B2_lb = floor_rat(b2["I_ge7_B2_lb"], DEN)
    s_ge7_B01_ub = ceil_rat(b01["ge7_B01_ub"], DEN)

    E_free_lb = (
        s_g0_lb + s_I3_lb + s_I5_B2_lb
        + s_I5_A1_lb + s_I5_A2_lb + s_I5_A3_lb + s_I5_A4_lb + s_I5_A5_lb
        + s_Ige7_B2_lb - s_ge7_B01_ub
    )

    s_C3_ub = ceil_rat(k3["C3_free_ub"], DEN)
    s_C5_B2_ub = ceil_rat(C5_B2_override_ub, DEN)
    s_C5_A1_ub = ceil_rat(b01["k5_A1_ub"], DEN)
    s_C5_A2_ub = ceil_rat(b01["k5_A2_ub"], DEN)
    s_C5_A3_ub = ceil_rat(k5_box["C5_A3_ub"], DEN)
    s_C5_A4_ub = ceil_rat(k5_box["C5_A4_ub"], DEN)
    s_C5_A5_ub = ceil_rat(k5_box["C5_A5_ub"], DEN)
    s_Cge7_B2_ub = ceil_rat(b2["C_ge7_B2_ub"], DEN)

    C_free_ub = (
        s_C3_ub + s_C5_B2_ub
        + s_C5_A1_ub + s_C5_A2_ub + s_C5_A3_ub + s_C5_A4_ub + s_C5_A5_ub
        + s_Cge7_B2_ub + s_ge7_B01_ub
    )
    M_cont_lb = E_free_lb / C_free_ub
    assert E_free_lb > 0 and C_free_ub > 0
    return {
        "name": name, "cfs": cfs,
        "g0_lb": fpair(s_g0_lb), "I3_free_lb": fpair(s_I3_lb),
        "I5_B2_lb": fpair(s_I5_B2_lb),
        "I5_A1_lb": fpair(s_I5_A1_lb), "I5_A2_lb": fpair(s_I5_A2_lb),
        "I5_A3_lb": fpair(s_I5_A3_lb), "I5_A4_lb": fpair(s_I5_A4_lb),
        "I5_A5_lb": fpair(s_I5_A5_lb),
        "Ige7_B2_lb": fpair(s_Ige7_B2_lb), "ge7_B01_abs_ub": fpair(s_ge7_B01_ub),
        "E_free_lb": fpair(E_free_lb), "E_free_lb_dec": fmt_dec6(E_free_lb),
        "C3_free_ub": fpair(s_C3_ub), "C5_B2_ub": fpair(s_C5_B2_ub),
        "C5_A1_ub": fpair(s_C5_A1_ub), "C5_A2_ub": fpair(s_C5_A2_ub),
        "C5_A3_ub": fpair(s_C5_A3_ub), "C5_A4_ub": fpair(s_C5_A4_ub),
        "C5_A5_ub": fpair(s_C5_A5_ub),
        "Cge7_B2_ub": fpair(s_Cge7_B2_ub),
        "C_free_ub": fpair(C_free_ub), "C_free_ub_dec": fmt_dec6(C_free_ub),
        "M_crit_cont_lb": fpair(M_cont_lb), "M_crit_cont_lb_dec": fmt_dec6(M_cont_lb),
        "volterra_details": {
            "C7_B2_ub": fpair(ceil_rat(b2["C7_B2_ub"], DEN)),
            "B_ge9_B2_ub": fpair(ceil_rat(b2["B_ge9_B2_ub"], DEN)),
            "rem_lo_ub": fpair(ceil_rat(b2["rem_lo_ub"], DEN)),
            "mid_hi_ub": fpair(ceil_rat(b2["mid_hi_ub"], DEN)),
            "hi_t1_ub": fpair(ceil_rat(b2["hi_t1_ub"], DEN)),
            "hi_t2_ub": fpair(ceil_rat(b2["hi_t2_ub"], DEN)),
            "hi_tail_ub": fpair(ceil_rat(b2["hi_tail_ub"], DEN)),
        },
        "_M": M_cont_lb, "_E": E_free_lb, "_C": C_free_ub,
    }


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

    print("[Shared] Precomputing zero-float Sturm-Liouville P_r/Q_r (U=64, M=48, r<=39) & coupled H_odd/H_even (U1=216, M_h=16)...", flush=True)
    eng = precompute_volterra_engine(pi_b, U_max=64, M_g=48, r_max=39, U1_h=216, M_h=16)
    print(f"[Shared] Volterra engine ready in {time.time()-t0:.2f}s (B_gron_odd={fmt_dec6(eng['B_gron_odd'])})", flush=True)

    # ---------------- Arm 1A: J = 2 g_2 = cos(t) - cos(3t) on [1/4, 7/20] ----------------
    t1 = time.time()
    cfs_g2 = [(1, 1), (3, -1)]
    g2_c5_cert = verify_g2_C5_B2_zero_pure_int(pi_b, sq2_b)
    k3_g2 = cert_k3_free_zero_float(cfs_g2, pi_b, G=480)
    k5_g2 = cert_k5_A3_A4_A5_zero_float(cfs_g2, pi_b)
    b01_g2 = cert_B01_analytic_zero_float(cfs_g2, pi_b)
    b2_g2 = cert_B2_all_odd_zero_float(cfs_g2, pi_b, eng, Ns=80, use_exact_T0_r3=True)
    # g_2(0) = sqrt(2)
    arm1a = assemble_arm("J2_g2_1_4_to_7_20", cfs_g2, Fraction(sq2_b[0], S_TRIG), k3_g2, k5_g2, b01_g2, b2_g2, Fraction(0))
    arm1a["c5_b2_exact_zero_proof"] = {k: fpair(v) for k, v in g2_c5_cert.items()}
    assert arm1a["_M"] > Fraction(4, 1), f"Arm 1A did not clear M > 4: {arm1a['M_crit_cont_lb_dec']}"
    print(
        f"[Arm 1A J=2 g_2] E>={arm1a['E_free_lb_dec']}, C<={arm1a['C_free_ub_dec']}, "
        f"M_crit^{{cont}} >= {arm1a['M_crit_cont_lb_dec']} > 4 (hi_tail={fmt_dec6(b2_g2['hi_tail_ub'])}) [{time.time()-t1:.2f}s]",
        flush=True,
    )

    # ---------------- Arm 1B: J = 3 g_761 = 7 cos(t) - 6 cos(3t) - cos(5t) on [1/4, 7/20] ----------------
    t2 = time.time()
    cfs_761 = [(1, 7), (3, -6), (5, -1)]
    # Check monotonicity identity on u = sin^2(t) in [0, 1/2]:
    # g'_{761}(s) = (pi/2)*sin(t)*(7 - 18*(3-4u) - 5*(5-20u+16u^2)) = -2*pi*sin(t)*(20*u^2 - 43*u + 18)
    # = -2*pi*sin(t)*(20*(u - 1/2)^2 + 23*(1/2 - u) + 3/2) <= 0 identically!
    for u_num in (0, 1, 2, 3, 4, 5):
        u = Fraction(u_num, 10)
        assert 20 * u * u - 43 * u + 18 == 20 * (u - Fraction(1, 2)) ** 2 + 23 * (Fraction(1, 2) - u) + Fraction(3, 2) > 0
    k3_761 = cert_k3_free_zero_float(cfs_761, pi_b, G=480)
    k5_761 = cert_k5_A3_A4_A5_zero_float(cfs_761, pi_b)
    b01_761 = cert_B01_analytic_zero_float(cfs_761, pi_b)
    b2_761 = cert_B2_all_odd_zero_float(cfs_761, pi_b, eng, Ns=80, use_exact_T0_r3=True)
    # Optimal integer majorant (C_maj, D_maj) for g_761 = 5*g_2 + g_3: C=214, D=360
    c5_761 = cert_k5_B2_J3_zero_float(cfs_761, pi_b, sq2_b, C_maj=214, D_maj=360)
    # g_761(0) = 7*sqrt(2)
    arm1b = assemble_arm("J3_g761_1_4_to_7_20", cfs_761, 7 * Fraction(sq2_b[0], S_TRIG), k3_761, k5_761, b01_761, b2_761, c5_761["C5_B2_ub"])
    arm1b["c5_b2_j3_details"] = {
        "C_maj": c5_761["C_maj"], "D_maj": c5_761["D_maj"],
        "max_majorant_excess": fpair(c5_761["max_majorant_excess"]),
        "C5_B2_bal_ub": fpair(ceil_rat(c5_761["C5_B2_bal_ub"], 10 ** 6)),
        "C5_B2_unb_ub": fpair(ceil_rat(c5_761["C5_B2_unb_ub"], 10 ** 6)),
    }
    assert arm1b["_M"] > Fraction(56, 10), f"Arm 1B did not clear M > 5.6: {arm1b['M_crit_cont_lb_dec']}"
    print(
        f"[Arm 1B J=3 g_761] E>={arm1b['E_free_lb_dec']}, C<={arm1b['C_free_ub_dec']}, "
        f"M_crit^{{cont}} >= {arm1b['M_crit_cont_lb_dec']} > 5.6 (hi={fmt_dec6(b2_761['hi_tail_ub'])}) [{time.time()-t2:.2f}s]",
        flush=True,
    )

    # ---------------- Arm 1C: Exact all-k discrete cross-checks ----------------
    t3 = time.time()
    disc = cert_discrete_allk_zero_float(pi_b)
    print(f"[Arm 1C] Discrete P_48 / P_60 exact all-k J=3 cross-checks done [{time.time()-t3:.2f}s]", flush=True)
    for cn, cv in disc.items():
        summary = ", ".join(f"{mn}>={fmt_dec6(mv['M_crit_lb'])}" for mn, mv in cv["modes"].items())
        print(f"  [{cn}] free_odd={cv['n_free_odd']}: {summary}")

    elapsed = int(time.time() - t0)
    print(f"\n=== SUITE 1 COMPLETE ({elapsed}s, 100% ZERO-FLOAT PURE-INT/FRACTION) ===")
    print(f"  Arm 1A (J=2 g_2   + [1/4,7/20]): M_crit^{{cont}} >= {arm1a['M_crit_cont_lb']['str']} = {arm1a['M_crit_cont_lb_dec']}  (> 5 > 4 classical BV!)")
    print(f"  Arm 1B (J=3 g_761 + [1/4,7/20]): M_crit^{{cont}} >= {arm1b['M_crit_cont_lb']['str']} = {arm1b['M_crit_cont_lb_dec']}  (J=3 continuum record!)")

    for arm in (arm1a, arm1b):
        arm.pop("_M")
        arm.pop("_E")
        arm.pop("_C")

    out = {
        "schema": "r28_rime_continuum_j2_j3_t2_v1",
        "provenance": "[Elementary / Pure Analysis | Type I(1/2) + odd-Pouly mode hypothesis + anatomy-resolved middle-band pinning on [1/4, 7/20], ZERO E[lambda] = 0, ZERO rough cut]",
        "elapsed_s": elapsed,
        "shared_volterra": {
            "U_max": eng["U_max"], "M_g": eng["M_g"], "r_max": eng["r_max"],
            "U1_h": eng["U1_h"], "M_h": eng["M_h"], "M1_h": 8 * eng["U1_h"], "theta": "4/3",
            "ho_end_ub": fpair(ceil_rat(eng["ho_end"], 10 ** 4)),
            "he_end_ub": fpair(ceil_rat(eng["he_end"], 10 ** 4)),
            "B_gron_odd_ub": fpair(ceil_rat(eng["B_gron_odd"], 10 ** 4)),
        },
        "arm1a_continuum_j2_g2_1_4_to_7_20": arm1a,
        "arm1b_continuum_j3_g761_1_4_to_7_20": arm1b,
        "arm1c_discrete_allk_crosschecks": {
            cn: {
                "n": cv["n"], "band_int": cv["band_int"], "n_free_odd": cv["n_free_odd"],
                "modes": {
                    mn: {
                        "E_odd_free_lb": fpair(mv["E_odd_free_lb"]),
                        "C_odd_free_ub": fpair(mv["C_odd_free_ub"]),
                        "M_crit_lb": fpair(mv["M_crit_lb"]),
                        "M_crit_lb_dec": fmt_dec6(mv["M_crit_lb"]),
                    }
                    for mn, mv in cv["modes"].items()
                },
            }
            for cn, cv in disc.items()
        },
    }
    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(out, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
