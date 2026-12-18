#!/usr/bin/env python3
"""
Round 26 Island 3 (@caustic-vernier):
100% STDLIB-ONLY, ZERO-FLOAT, PURE-INT DIRECTED-ROUNDING CONTINUUM CAP CERTIFICATE
for Even-Power Smooth Mobius Duals:
  Beta(0, 2): g(s) = (15/8)*(1/2 - s)_+^2 - (5/2)*(1/2 - s)_+^4 + 2*(1/2 - s)_+^6
  Beta(0, 1): g(s) = (3/2)*(1/2 - s)_+^2 - (1/2 - s)_+^4
  Beta(0, 0): g_2(s) = (1/2 - s)_+^2

Zero float, zero numpy, zero scipy, zero mpmath, zero math.sin/cos/log/pi!
Uses the 3D Sphere-Walk Theorem for Beta(0, 2) (Q_4 = -60*abcd*e_2 <= 0,
Q_5^bal <= 0 via Newton 1-shell monotonicity + exact 3-step symmetric polynomial,
Q_5^unb exact split at x_1 = 57/100, Q_6 = +720*abcdef => C_6 = 1/120 exact,
Q_{2m} = 0 for all even 2m >= 8) plus 1D Handa Volterra bounds on odd k >= 7.

Emits exact num/den rational upper bounds (denominator 1200000 so C_6 = 1/120 is exact)
ready for direct full-sum sealing in Lean 4 (Conf2Round26/Island3.lean).

Usage:
  python3 -I r26_beta02_zero_float_cert.py [--json out.json] [--red]
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from math import factorial

# High-precision fixed-point scale for exact transcendental brackets
S_TRIG = 10 ** 30
# Fixed-point scale for grid arrays P[k], Q[k], E[k], H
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


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_neg(x):
    return (-x[1], -x[0])


def iv_mul(x, y, scale=S_TRIG):
    # Interval product scaled down by scale (outward rounded)
    prods = [x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1]]
    return (div_floor(min(prods), scale), div_ceil(max(prods), scale))


def iv_div(x, y, scale=S_TRIG):
    # Interval quotient (x / y) * scale, requiring 0 not in y
    assert y[0] > 0 or y[1] < 0
    # Compute exact endpoints
    cands_lo = []
    cands_hi = []
    for a in (x[0], x[1]):
        for b in (y[0], y[1]):
            if b > 0:
                cands_lo.append(div_floor(a * scale, b))
                cands_hi.append(div_ceil(a * scale, b))
            else:
                cands_lo.append(div_floor((-a) * scale, -b))
                cands_hi.append(div_ceil((-a) * scale, -b))
    return (min(cands_lo), max(cands_hi))


def iv_scale_rat(x, num, den):
    # Multiply interval by exact rational num / den (den > 0)
    assert den > 0
    if num >= 0:
        return (div_floor(x[0] * num, den), div_ceil(x[1] * num, den))
    return (div_floor(x[1] * num, den), div_ceil(x[0] * num, den))


# ---------------------------------------------------------------------------
# 2. Pure-int alternating/geometric series brackets for pi, log 2, Si(pi), sin, cos
# ---------------------------------------------------------------------------
def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=35):
    """Exact alternating Taylor bracket for atan(1/q) * scale, integer q >= 2."""
    # sum_{m=0}^{2*n_pairs - 1} (-1)^m / ((2m+1) q^{2m+1})
    # After an even number of terms (ending with -), partial sum is a LOWER bound.
    # Adding the next + term gives an UPPER bound.
    s_lo = 0
    q2 = q * q
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_lo += div_floor(scale, den)
        else:
            s_lo -= div_ceil(scale, den)
        q_pow *= q2
    # Next positive term (m = 2*n_pairs) upper-bounds the remainder
    rem_hi = div_ceil(scale, (4 * n_pairs + 1) * q_pow)
    # Also compute strict upper bound using ceil on + terms, floor on - terms
    s_hi = rem_hi
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_hi += div_ceil(scale, den)
        else:
            s_hi -= div_floor(scale, den)
        q_pow *= q2
    assert s_lo <= s_hi
    return (s_lo, s_hi)


def pi_iv(scale=S_TRIG):
    """Machin's formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    a5 = atan_inv_q_iv(5, scale, n_pairs=30)
    a239 = atan_inv_q_iv(239, scale, n_pairs=12)
    return iv_sub((16 * a5[0], 16 * a5[1]), (4 * a239[0], 4 * a239[1]))


def log2_iv(scale=S_TRIG):
    """log(2) = 2 * artanh(1/3) = 2 * sum_{m>=0} 1 / ((2m+1) * 3^{2m+1})."""
    n_terms = 45
    lo = 0
    hi = 0
    p3 = 3
    for m in range(n_terms):
        den = (2 * m + 1) * p3
        lo += div_floor(2 * scale, den)
        hi += div_ceil(2 * scale, den)
        p3 *= 9
    # Geometric tail <= (2 / ((2*n_terms + 1) * p3)) * (9 / 8)
    tail_hi = div_ceil(2 * 9 * scale, 8 * (2 * n_terms + 1) * p3)
    return (lo, hi + tail_hi)


def log_int_iv(n, scale=S_TRIG):
    """Exact bracket for log(n) * scale for integer n >= 1 via n = 2^k * r, r in [1, 2)."""
    assert n >= 1
    if n == 1:
        return (0, 0)
    # Write n = 2^k * (n / 2^k) where u = (n - 2^k) / (n + 2^k) in [0, 1/3]
    k = n.bit_length() - 1
    p2 = 1 << k
    l2 = log2_iv(scale)
    res = (k * l2[0], k * l2[1])
    if n == p2:
        return res
    # log(n / p2) = 2 * sum_{m>=0} (num / den)^{2m+1} / (2m+1), num = n - p2, den = n + p2
    num = n - p2
    den = n + p2
    assert 3 * num <= den  # since n < 2*p2 => num/den < 1/3
    n_terms = 45
    lo = 0
    hi = 0
    npow = num
    dpow = den
    num2 = num * num
    den2 = den * den
    for m in range(n_terms):
        t_den = (2 * m + 1) * dpow
        lo += div_floor(2 * scale * npow, t_den)
        hi += div_ceil(2 * scale * npow, t_den)
        npow *= num2
        dpow *= den2
    # Geometric ratio num2/den2 <= 1/9 => tail <= (9/8) * next term
    tail_hi = div_ceil(2 * 9 * scale * npow, 8 * (2 * n_terms + 1) * dpow)
    return iv_add(res, (lo, hi + tail_hi))


def sin_cos_unit_iv(x_iv, scale=S_TRIG):
    """
    Exact interval bracket for (sin(x), cos(x)) given x_iv = [x_lo, x_hi] with 0 <= x_lo <= x_hi <= pi/2 + 0.01.
    Uses alternating Taylor series with 22 pairs (error < (1.6)^44 / 44! < 10^{-45} << 10^{-30}).
    """
    x_lo, x_hi = x_iv
    assert 0 <= x_lo <= x_hi <= 2 * scale

    def sin_pt(x):
        # Exact bracket for sin(x / scale) * scale
        s_lo = 0
        s_hi = 0
        x_pow = x  # x^{2m+1} / scale^{2m}
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        # Maintain exact interval for x^{2m+1} / scale^{2m}
        p_iv = (x, x)
        n_pairs = 20
        for m in range(2 * n_pairs):
            f = factorial(2 * m + 1)
            t_lo = div_floor(p_iv[0], f)
            t_hi = div_ceil(p_iv[1], f)
            if m % 2 == 0:
                s_lo += t_lo
                s_hi += t_hi
            else:
                s_lo -= t_hi
                s_hi -= t_lo
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        # Next positive term upper-bounds the remainder
        rem_hi = div_ceil(p_iv[1], factorial(4 * n_pairs + 1))
        return (s_lo, s_hi + rem_hi)

    def cos_pt(x):
        s_lo = 0
        s_hi = 0
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        p_iv = (scale, scale)
        n_pairs = 20
        for m in range(2 * n_pairs):
            f = factorial(2 * m)
            t_lo = div_floor(p_iv[0], f)
            t_hi = div_ceil(p_iv[1], f)
            if m % 2 == 0:
                s_lo += t_lo
                s_hi += t_hi
            else:
                s_lo -= t_hi
                s_hi -= t_lo
            p_iv = (div_floor(p_iv[0] * x2_lo, scale), div_ceil(p_iv[1] * x2_hi, scale))
        rem_hi = div_ceil(p_iv[1], factorial(4 * n_pairs))
        return (s_lo, s_hi + rem_hi)

    # On [0, pi/2], sin is increasing and cos is decreasing!
    # Check x_hi <= pi_lo / 2? Caller guarantees x_hi <= pi/2; to be safe take hull of endpoints
    # and if x_hi could slightly exceed pi/2 clamp sin_hi <= scale, cos_lo >= -scale.
    sl = sin_pt(x_lo)
    sh = sin_pt(x_hi)
    cl = cos_pt(x_lo)
    ch = cos_pt(x_hi)
    sin_res = (min(sl[0], sh[0]), min(scale, max(sl[1], sh[1])))
    cos_res = (max(-scale, min(cl[0], ch[0])), min(scale, max(cl[1], ch[1])))
    return sin_res, cos_res


def sin_cos_pi_rat_iv(m, M, pi_b, scale=S_TRIG):
    """
    Exact interval bracket for (sin(pi * m / M), cos(pi * m / M)) for integers 0 <= m <= 2*M.
    Reduces symmetrically to [0, pi/2] using exact integer quadrants!
    """
    r = m % (2 * M)
    # Quadrant reduction on [0, 2*M) corresponding to [0, 2*pi)
    if r == 0:
        return (0, 0), (scale, scale)
    if 2 * r == M:
        return (scale, scale), (0, 0)
    if r == M:
        return (0, 0), (-scale, -scale)
    if 2 * r == 3 * M:
        return (-scale, -scale), (0, 0)

    if 2 * r < M:
        # Quadrant I: angle = pi * r / M in (0, pi/2)
        ang = iv_scale_rat(pi_b, r, M)
        return sin_cos_unit_iv(ang, scale)
    if r < M:
        # Quadrant II: sin(pi*(M-r)/M), -cos(pi*(M-r)/M)
        ang = iv_scale_rat(pi_b, M - r, M)
        s_iv, c_iv = sin_cos_unit_iv(ang, scale)
        return s_iv, iv_neg(c_iv)
    if 2 * r < 3 * M:
        # Quadrant III: -sin(pi*(r-M)/M), -cos(pi*(r-M)/M)
        ang = iv_scale_rat(pi_b, r - M, M)
        s_iv, c_iv = sin_cos_unit_iv(ang, scale)
        return iv_neg(s_iv), iv_neg(c_iv)
    # Quadrant IV: -sin(pi*(2M-r)/M), cos(pi*(2M-r)/M)
    ang = iv_scale_rat(pi_b, 2 * M - r, M)
    s_iv, c_iv = sin_cos_unit_iv(ang, scale)
    return iv_neg(s_iv), c_iv


def Si_pi_ub(pi_b, scale=S_TRIG):
    """Strict upper bound on Si(pi) = sum_{m>=0} (-1)^m pi^{2m+1} / ((2m+1)*(2m+1)!)."""
    # Alternating series with decreasing terms for m >= 1; after even 2*n_pairs terms + next + term => upper bound!
    s_hi = 0
    p2_lo = div_floor(pi_b[0] * pi_b[0], scale)
    p2_hi = div_ceil(pi_b[1] * pi_b[1], scale)
    p_iv = pi_b
    n_pairs = 25
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * factorial(2 * m + 1)
        if m % 2 == 0:
            s_hi += div_ceil(p_iv[1], den)
        else:
            s_hi -= div_floor(p_iv[0], den)
        p_iv = (div_floor(p_iv[0] * p2_lo, scale), div_ceil(p_iv[1] * p2_hi, scale))
    rem_hi = div_ceil(p_iv[1], (4 * n_pairs + 1) * factorial(4 * n_pairs + 1))
    return s_hi + rem_hi


# ---------------------------------------------------------------------------
# 3. Bit-exact Kronecker big-int linear convolution (zero float!)
# ---------------------------------------------------------------------------
def exact_int_conv(a, b, out_len):
    """Exact linear convolution of nonnegative Python int lists a, b, truncated to out_len."""
    la, lb = len(a), len(b)
    if la == 0 or lb == 0 or out_len <= 0:
        return [0] * max(out_len, 0)
    ma = max(a)
    mb = max(b)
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
        shift = mid * W
        return unpack(val & ((1 << shift) - 1), mid) + unpack(val >> shift, n - mid)

    C = pack(a) * pack(b)
    mask = (1 << (out_len * W)) - 1
    return unpack(C & mask, out_len)


def exact_signed_int_conv(a, b, out_len):
    """Exact linear convolution of signed Python int lists a, b via pos/neg split."""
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
# 4. Exact closed-form trig cell weights (pure-int directed intervals!)
# ---------------------------------------------------------------------------
def build_exact_cell_weights_iv(M, pi_b):
    """
    Build exact S_TRIG-scaled interval brackets for one full period (m = 1..2*M) of:
      W0[m], W1[m], W2[m]  (unsigned cell moments of |2 sin(pi*(m-t)/M)| / M)
      SL[m], SR[m]         (signed cell moments of (2 sin(pi*(m-t)/M)) / M)
    Note: unsigned weights have period M; signed weights have period 2*M!
    """
    th = iv_scale_rat(pi_b, 1, M)  # theta = pi / M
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
        # I0 = (ca - cb) / th
        I0 = iv_div(iv_sub(ca, cb), th)
        # I1 = ca / th - (sb - sa) / th^2
        I1 = iv_sub(iv_div(ca, th), iv_div(iv_sub(sb, sa), th2))
        # I2 = ca / th + 2*sa / th^2 - 2*(ca - cb) / th^3
        I2 = iv_sub(
            iv_add(iv_div(ca, th), iv_div((2 * sa[0], 2 * sa[1]), th2)),
            iv_div((2 * (ca[0] - cb[1]), 2 * (ca[1] - cb[0])), th3),
        )
        # Signed: SR = (2/M)*I1, SL = (2/M)*(I0 - I1)
        SR_iv[m] = iv_scale_rat(I1, 2, M)
        SL_iv[m] = iv_scale_rat(iv_sub(I0, I1), 2, M)
        if m <= M:
            # On m in 1..M, sin(pi*w) >= 0 on [(m-1)/M, m/M], so |2 sin| = +2 sin!
            w2 = iv_scale_rat(I2, 2, M)
            w1 = iv_scale_rat(iv_sub(I1, I2), 2, M)
            w0 = iv_scale_rat(iv_add(iv_sub(I0, (2 * I1[0], 2 * I1[1])), I2), 2, M)
            # Sanity: nonnegative and outward-rounded to S_GRID!
            assert w0[1] >= 0 and w1[1] >= 0 and w2[1] >= 0
            W0_hi[m] = div_ceil(w0[1] * S_GRID, S_TRIG)
            W1_hi[m] = div_ceil(w1[1] * S_GRID, S_TRIG)
            W2_hi[m] = div_ceil(w2[1] * S_GRID, S_TRIG)

    # Sanity check: sum over one half-period M of W0 + 2*W1 + W2 >= (4/pi)*S_GRID!
    hp_sum = sum(W0_hi[m] + 2 * W1_hi[m] + W2_hi[m] for m in range(1, M + 1))
    four_over_pi_lo = div_floor(4 * S_TRIG * S_GRID, pi_b[1] * S_TRIG)
    assert hp_sum >= four_over_pi_lo
    return W0_hi, W1_hi, W2_hi, SL_iv, SR_iv, sc


# ---------------------------------------------------------------------------
# 5. Exact zero-float Sturm-Liouville H_hi via block-Kronecker
# ---------------------------------------------------------------------------
def solve_H_zero_float(U_max, M_h, pi_b, block=512):
    """
    Zero-float exact directed-rounding block-Kronecker solver for H[n] >= h_1(n/M_h).
    All arrays are integers scaled by S_GRID.
    """
    Nh = U_max * M_h
    W0p, W1p, W2p, _, _, sc = build_exact_cell_weights_iv(M_h, pi_b)
    # Tile periodic weights up to Nh
    W0 = [0] + [W0p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W1 = [0] + [W1p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W2 = [0] + [W2p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(Nh + 1)]

    # c_dh = (pi / M_h) / sin(pi / M_h) upper bound scaled by S_TRIG
    th = iv_scale_rat(pi_b, 1, M_h)
    sin_th = sc[1][0]
    c_dh_iv = iv_div(th, sin_th)
    c_dh_hi = c_dh_iv[1]  # scaled by S_TRIG

    # B0_h = 2*pi / (1 - 2*pi / M_h) upper bound scaled by S_GRID
    den_b0 = S_TRIG - div_ceil(2 * pi_b[1], M_h)
    assert den_b0 > 0
    B0_h = div_ceil(2 * pi_b[1] * S_GRID, den_b0)

    # |2 sin(pi * n / M_h)| upper bound scaled by S_GRID
    ga_hi = [0] * (Nh + 1)
    for n in range(1, Nh + 1):
        s_iv = sc[n % (2 * M_h)][0]
        mag = max(abs(s_iv[0]), abs(s_iv[1]))
        ga_hi[n] = div_ceil(2 * mag * S_GRID, S_TRIG)

    H = [0] * (Nh + 1)
    H[0] = B0_h
    # n = 1: F_H(1/M_h) <= ga_hi[1] + B0_h * Wtot[1] / S_GRID; divide by 1/M_h -> multiply by M_h!
    H[1] = M_h * (ga_hi[1] + div_ceil(B0_h * Wtot[1], S_GRID))

    # Accumulated S_acc[n] (scaled by S_GRID^2) from completed blocks!
    S_acc = [0] * (Nh + 1)

    for b_start in range(2, Nh + 1, block):
        b_end = min(b_start + block - 1, Nh)
        j0 = max(1, b_start - 1)
        for n in range(b_start, b_end + 1):
            s_loc = 0
            # Left endpoints j = j0..n-1: (W0[n-j] + ceil(j/(j+1) * W1[n-j])) * H[j]
            # Right endpoints j = j0..n-2: (ceil((j+1)/j * W1[n-j]) + W2[n-j]) * H[j+1]
            # Wait: compute exact ceil inside sum with denominator j*(j+1) -> even faster:
            # pre-bound H_rd[j] = ceil(j*H[j]/(j+1)), H_ru[j] = ceil((j+1)*H[j+1]/j)!
            for j in range(j0, n):
                m_idx = n - j
                hj = H[j]
                s_loc += W0[m_idx] * hj + W1[m_idx] * div_ceil(j * hj, j + 1)
            for j in range(j0, n - 1):
                m_idx = n - j
                hj1 = H[j + 1]
                s_loc += W1[m_idx] * div_ceil((j + 1) * hj1, j) + W2[m_idx] * hj1

            # rhs_F (scaled by S_GRID) = ga_hi[n] + ceil(B0_h * Wtot[n] / S_GRID) + ceil(c_dh_hi * (S_acc[n] + s_loc) / (S_TRIG * S_GRID))
            rhs_F = (
                ga_hi[n]
                + div_ceil(B0_h * Wtot[n], S_GRID)
                + div_ceil(c_dh_hi * (S_acc[n] + s_loc), S_TRIG * S_GRID)
            )
            # Denominator for H[n]: n/M_h - c_dh * ( (n/(n-1))*W1[1] + W2[1] )
            # Compute strict LOWER bound on denominator scaled by S_TRIG * S_GRID:
            #   n/M_h = floor(n * S_TRIG * S_GRID / M_h)
            #   coeff_hi = c_dh_hi * (ceil(n * W1[1] / (n - 1)) + W2[1])
            lhs_lo = div_floor(n * S_TRIG * S_GRID, M_h) - c_dh_hi * (div_ceil(n * W1[1], n - 1) + W2[1])
            assert lhs_lo > 0
            H[n] = div_ceil(rhs_F * S_TRIG * S_GRID, lhs_lo)

        # Propagate completed cells j in [j0 .. b_end - 1] to all n in [b_end + 1 .. Nh] via exact Kronecker!
        if b_end < Nh:
            j1 = b_end - 1
            L_dst = Nh - b_end
            m_max = Nh - j0
            a_blk = [H[j] for j in range(j0, j1 + 1)]
            b_blk = [div_ceil(j * H[j], j + 1) + div_ceil((j + 1) * H[j + 1], j) for j in range(j0, j1 + 1)]
            c_blk = [H[j + 1] for j in range(j0, j1 + 1)]
            conv0 = exact_int_conv(a_blk, W0[:m_max + 1], m_max + 1)
            conv1 = exact_int_conv(b_blk, W1[:m_max + 1], m_max + 1)
            conv2 = exact_int_conv(c_blk, W2[:m_max + 1], m_max + 1)
            off = (b_end + 1) - j0
            for idx in range(L_dst):
                S_acc[b_end + 1 + idx] += conv0[off + idx] + conv1[off + idx] + conv2[off + idx]

    # Exact integral upper bound I0_hi = int_0^{U_max} h_1(u) du (exact Fraction!)
    # cell 0: B0_h / (M_h * S_GRID)
    # cells j = 1..Nh-1: (c_dh_hi / (M_h * S_TRIG * S_GRID)) * sum ( (1/3)H[j] + (1/6)*(j/(j+1) H[j] + (j+1)/j H[j+1]) + (1/3)H[j+1] )
    sum_6 = 0
    for j in range(1, Nh):
        sum_6 += 2 * H[j] + div_ceil(j * H[j], j + 1) + div_ceil((j + 1) * H[j + 1], j) + 2 * H[j + 1]
    I0_hi = Fraction(B0_h, M_h * S_GRID) + Fraction(c_dh_hi * sum_6, 6 * M_h * S_TRIG * S_GRID)
    h_end = Fraction(H[Nh], S_GRID)
    return h_end, I0_hi


# ---------------------------------------------------------------------------
# 6. Exact zero-float signed S_k on [0, U_q]
# ---------------------------------------------------------------------------
def compute_signed_Sk_zero_float(U_q, M_q, k_list, pi_b):
    """
    Zero-float exact directed-rounding evaluation of signed S_k on [0, U_q]
    for p=1 (g_2) and p=2 (g_4), returning exact Fraction intervals [S_lo, S_hi].
    """
    N = U_q * M_q
    W0p, W1p, W2p, SLp, SRp, sc = build_exact_cell_weights_iv(M_q, pi_b)

    W0 = [0] + [W0p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]

    # Signed weights SL_mid, SR_mid (scaled by S_GRID) and max half-width eps_SL, eps_SR (scaled by S_GRID)
    SL_mid = [0] * (N + 1)
    SR_mid = [0] * (N + 1)
    SL_err = [0] * (N + 1)
    SR_err = [0] * (N + 1)
    for m in range(1, N + 1):
        r = ((m - 1) % (2 * M_q)) + 1
        lo_l, hi_l = SLp[r]
        mid_l = div_floor((lo_l + hi_l) * S_GRID, 2 * S_TRIG)
        err_l = max(
            div_ceil(hi_l * S_GRID, S_TRIG) - mid_l,
            mid_l - div_floor(lo_l * S_GRID, S_TRIG),
        )
        SL_mid[m] = mid_l
        SL_err[m] = err_l

        lo_r, hi_r = SRp[r]
        mid_r = div_floor((lo_r + hi_r) * S_GRID, 2 * S_TRIG)
        err_r = max(
            div_ceil(hi_r * S_GRID, S_TRIG) - mid_r,
            mid_r - div_floor(lo_r * S_GRID, S_TRIG),
        )
        SR_mid[m] = mid_r
        SR_err[m] = err_r

    # c_d = (pi / M_q) / sin(pi / M_q) upper bound (scaled by S_TRIG)
    th = iv_scale_rat(pi_b, 1, M_q)
    c_d_hi = iv_div(th, sc[1][0])[1]

    # Exact constants
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)
    pi2_hi = div_ceil(pi_b[1] * pi_b[1], S_TRIG)  # scaled by S_TRIG

    # Initialize k = 1: P_prev[n], Q_prev[n], E_prev[n] (all scaled by S_GRID)
    P_prev2 = None
    P_prev = [0] * (N + 1)
    Q_prev = [0] * (N + 1)
    E_prev = [0] * (N + 1)
    P_prev[0] = two_pi_hi
    Q_prev[0] = div_floor(2 * pi_b[0] * S_GRID, S_TRIG)
    E_prev[0] = two_pi_hi - Q_prev[0]
    for n in range(1, N + 1):
        s_iv = sc[n % (2 * M_q)][0]
        # q_1(n/M_q) = 2*M_q * sin(pi*n/M_q) / n
        q_lo = div_floor(2 * M_q * s_iv[0] * S_GRID, n * S_TRIG)
        q_hi = div_ceil(2 * M_q * s_iv[1] * S_GRID, n * S_TRIG)
        q_mid = (q_lo + q_hi) // 2
        Q_prev[n] = q_mid
        E_prev[n] = max(q_hi - q_mid, q_mid - q_lo)
        P_prev[n] = max(abs(q_lo), abs(q_hi))

    # Precompute exact rational/bracketed cell weights for q_lin(v) / u^2 and q_lin(v) / u^4 on j = 1..N-1!
    # Wait: for u^{-2} on [j/M, (j+1)/M]:
    #   int_0^1 (1-t)/((j+t)/M)^2 * (1/M) dt = M * [ 1/j - log(1 + 1/j) ]
    #   int_0^1 t/((j+t)/M)^2 * (1/M) dt     = M * [ log(1 + 1/j) - 1/(j+1) ]
    # Use exact rational bracket on log(1 + 1/j) = 2 * artanh(1/(2j+1))!
    # For u^{-4}: PURE RATIONAL!
    #   int_0^1 1/(j+t)^4 dt = (1/3)*(1/j^3 - 1/(j+1)^3)
    #   int_0^1 t/(j+t)^4 dt = (1/2)*(1/j^2 - 1/(j+1)^2) - j * (1/3)*(1/j^3 - 1/(j+1)^3)
    def log_1_plus_inv_j_iv(j):
        # 2 * artanh(1 / (2j + 1)) = 2 * (1/r + 1/(3 r^3) + 1/(5 r^5) + ...), r = 2j + 1 >= 3!
        r = 2 * j + 1
        r2 = r * r
        lo = 0
        hi = 0
        rp = r
        n_t = 12 if j < 20 else 6
        for m in range(n_t):
            den = (2 * m + 1) * rp
            lo += div_floor(2 * S_TRIG, den)
            hi += div_ceil(2 * S_TRIG, den)
            rp *= r2
        # Tail <= (r2 / (r2 - 1)) * 2 / ((2*n_t + 1) * rp)
        tail = div_ceil(2 * r2 * S_TRIG, (r2 - 1) * (2 * n_t + 1) * rp)
        return (lo, hi + tail)

    # Exact cell weight brackets (scaled by S_TRIG) for j = 1..N-1 (p=1, p=2, p=3)
    J1_L_iv = [None] * N
    J1_R_iv = [None] * N
    J2_L_iv = [None] * N
    J2_R_iv = [None] * N
    J3_L_iv = [None] * N
    J3_R_iv = [None] * N
    M3 = M_q ** 3
    M5 = M_q ** 5
    for j in range(1, N):
        lg_lo, lg_hi = log_1_plus_inv_j_iv(j)
        inv_j_lo = div_floor(S_TRIG, j)
        inv_j_hi = div_ceil(S_TRIG, j)
        inv_j1_lo = div_floor(S_TRIG, j + 1)
        inv_j1_hi = div_ceil(S_TRIG, j + 1)
        J1_L_iv[j] = (M_q * (inv_j_lo - lg_hi), M_q * (inv_j_hi - lg_lo))
        J1_R_iv[j] = (M_q * (lg_lo - inv_j1_hi), M_q * (lg_hi - inv_j1_lo))

        j2 = j * j
        j3 = j2 * j
        j4 = j3 * j
        j5 = j4 * j
        jp = j + 1
        jp2 = jp * jp
        jp3 = jp2 * jp
        jp4 = jp3 * jp
        jp5 = jp4 * jp
        J2_L_iv[j] = (div_floor(M3 * (3 * j + 2) * S_TRIG, 6 * j3 * jp2), div_ceil(M3 * (3 * j + 2) * S_TRIG, 6 * j3 * jp2))
        J2_R_iv[j] = (div_floor(M3 * (3 * j + 1) * S_TRIG, 6 * j2 * jp3), div_ceil(M3 * (3 * j + 1) * S_TRIG, 6 * j2 * jp3))
        # u^{-6}: int_0^1 (1-t)/(j+t)^6 dt = (10j^3+20j^2+15j+4)/(20*j^5*(j+1)^4)
        #         int_0^1 t/(j+t)^6 dt     = (10j^3+10j^2+5j+1)/(20*j^4*(j+1)^5)
        n3l = M5 * (10 * j3 + 20 * j2 + 15 * j + 4) * S_TRIG
        d3l = 20 * j5 * jp4
        n3r = M5 * (10 * j3 + 10 * j2 + 5 * j + 1) * S_TRIG
        d3r = 20 * j4 * jp5
        J3_L_iv[j] = (div_floor(n3l, d3l), div_ceil(n3l, d3l))
        J3_R_iv[j] = (div_floor(n3r, d3r), div_ceil(n3r, d3r))

    # Constants c1 = 1/(2*pi^3), c2 = 3/(2*pi^5), c3 = 45/(4*pi^7) intervals (exact Fraction!)
    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    pi_hi_f = Fraction(pi_b[1], S_TRIG)
    c1_lo = Fraction(1, 2) / (pi_hi_f ** 3)
    c1_hi = Fraction(1, 2) / (pi_lo_f ** 3)
    c2_lo = Fraction(3, 2) / (pi_hi_f ** 5)
    c2_hi = Fraction(3, 2) / (pi_lo_f ** 5)
    c3_lo = Fraction(45, 4) / (pi_hi_f ** 7)
    c3_hi = Fraction(45, 4) / (pi_lo_f ** 7)

    # Exact 2-convolution kernel for P_cur inside S_k!
    W2p_ext_q = W2 + [W2p[(N % M_q) + 1]]
    K_02_q = [W0[m] + W2p_ext_q[m + 1] for m in range(N + 1)]

    k_max = max(k_list)
    out = {}

    for k in range(2, k_max + 1):
        # 1. Exact B0 upper bound on [0, 1/M_q] (scaled by S_GRID)
        if k == 2:
            B0 = two_pi_hi
        else:
            num_b0 = ((2 * pi_b[1]) ** (k - 1)) * S_GRID
            den_b0 = (S_TRIG ** (k - 1)) * (M_q ** (k - 2)) * factorial(k - 1) * factorial(k - 2)
            B0 = div_ceil(num_b0, den_b0)

        # 2. Rigorous P_cur via exact 2 nonnegative Kronecker convolutions (zero relaxation!)
        p_vec_q = [0] + P_prev[1:N + 1]
        a_vec_q = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        conv_p02 = exact_int_conv(p_vec_q, K_02_q, N + 1)
        conv_p1 = exact_int_conv(a_vec_q, W1, N + 1)
        P_cur = [0] * (N + 1)
        p1_prev_q = P_prev[1]
        for n in range(1, N + 1):
            c_tot_q = conv_p02[n] - W2[n] * p1_prev_q + conv_p1[n]
            f_n = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * c_tot_q, S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M_q * f_n, n)

        # 3. Signed Q_cur via signed Kronecker convolution + exact rounding error tracking!
        ql = Q_prev[:N] + [0]
        qr = Q_prev[1:N + 1] + [0]
        fq_l = exact_signed_int_conv(ql, SL_mid, N + 1)
        fq_r = exact_signed_int_conv(qr, SR_mid, N + 1)
        Q_cur = [0] * (N + 1)
        # Propagate weight-rounding error |ql| * SL_err + |qr| * SR_err
        aql = [abs(x) for x in ql]
        aqr = [abs(x) for x in qr]
        err_w_l = exact_int_conv(aql, SL_err, N + 1)
        err_w_r = exact_int_conv(aqr, SR_err, N + 1)

        # Cell interpolation error eps_cell[j] (scaled by S_GRID) for j = 0..N-1
        eps_cell = [0] * (N + 1)
        if k == 2:
            # |q_1''| <= (2/3)*pi^3 => (d^2/8)*(2/3)*pi^3 = pi^3 / (12 * M_q^2)
            eps_cell[0] = div_ceil((pi_b[1] ** 3) * S_GRID, 12 * (M_q ** 2) * (S_TRIG ** 3))
            # For j >= 1: |F_1''| <= 2*pi^2 => err_F = pi^2 / (4 * M_q^2) (scaled by S_GRID)
            err_F_k2 = div_ceil(pi2_hi * S_GRID, 4 * (M_q ** 2) * S_TRIG)
            for j in range(1, N):
                e_end = max(E_prev[j], E_prev[j + 1])
                dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                # err_F / (j/M_q) = M_q * err_F / j
                eps_cell[j] = e_end + div_ceil(dq, 4 * j) + div_ceil(M_q * err_F_k2, j)
        else:
            eps_cell[0] = 2 * B0 + E_prev[1]
            for j in range(1, N):
                # sup F_{k-1} <= c_d * max(j*P_prev[j], (j+1)*P_prev[j+1]) / M_q
                sup_F_num = c_d_hi * max(j * P_prev[j], (j + 1) * P_prev[j + 1])  # / (M_q * S_TRIG), scaled by S_GRID
                # sup p_{k-2} <= c_d * max(P_prev2[j], ceil((j+1)*P_prev2[j+1]/j))
                sup_pp_num = c_d_hi * max(P_prev2[j], div_ceil((j + 1) * P_prev2[j + 1], j))  # / S_TRIG, scaled by S_GRID
                # err_F / (j/M_q) = (1 / (8 * M_q * j)) * (2*pi*sup_pp + pi^2 * sup_F)
                # Term 1: 2*pi_hi * sup_pp_num / (8 * M_q * j * S_TRIG^2)
                t1 = div_ceil(2 * pi_b[1] * sup_pp_num, 8 * M_q * j * S_TRIG * S_TRIG)
                # Term 2: pi^2 * sup_F_num / (8 * M_q^2 * j * S_TRIG^2)
                t2 = div_ceil(pi2_hi * sup_F_num, 8 * M_q * M_q * j * S_TRIG * S_TRIG)
                e_end = max(E_prev[j], E_prev[j + 1])
                dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                eps_cell[j] = e_end + div_ceil(dq, 4 * j) + t1 + t2

        conv_e = exact_int_conv(eps_cell, Wtot, N + 1)
        E_cur = [0] * (N + 1)
        for n in range(1, N + 1):
            fq_tot = fq_l[n] + fq_r[n]  # scaled by S_GRID^2
            # Q_cur[n] = round(M_q * fq_tot / (n * S_GRID))
            # Use floor division and add +1 to E_cur[n] to cover truncation!
            Q_cur[n] = div_floor(M_q * fq_tot, n * S_GRID)
            e_tot_num = conv_e[n] + err_w_l[n] + err_w_r[n]  # scaled by S_GRID^2
            E_cur[n] = div_ceil(M_q * e_tot_num, n * S_GRID) + 1

        if k in k_list:
            # Compute exact Fraction intervals [S1_lo, S1_hi], [S2_lo, S2_hi], [S3_lo, S3_hi] for this k!
            m_odd = (k - 1) // 2
            sgn1 = 1 if ((m_odd + 1) % 2 == 0) else -1
            sgn2 = 1 if ((m_odd + 2) % 2 == 0) else -1
            sgn3 = 1 if ((m_odd + 3) % 2 == 0) else -1
            sum1_lo = 0
            sum1_hi = 0
            sum2_lo = 0
            sum2_hi = 0
            sum3_lo = 0
            sum3_hi = 0
            j_half_q = M_q // 2
            assert 2 * j_half_q == M_q
            for j in range(1, N):
                sup_Fk = c_d_hi * max(j * P_cur[j], (j + 1) * P_cur[j + 1])
                sup_pk1 = c_d_hi * max(P_prev[j], div_ceil((j + 1) * P_prev[j + 1], j))
                t1 = div_ceil(2 * pi_b[1] * sup_pk1, 8 * M_q * j * S_TRIG * S_TRIG)
                t2 = div_ceil(pi2_hi * sup_Fk, 8 * M_q * M_q * j * S_TRIG * S_TRIG)
                ec_j = max(E_cur[j], E_cur[j + 1]) + div_ceil(abs(Q_cur[j + 1] - Q_cur[j]) + E_cur[j] + E_cur[j + 1], 4 * j) + t1 + t2

                ql_v = Q_cur[j]
                qr_v = Q_cur[j + 1]
                p_items = [(J1_L_iv[j], J1_R_iv[j], 1), (J2_L_iv[j], J2_R_iv[j], 2)]
                if j >= j_half_q:
                    p_items.append((J3_L_iv[j], J3_R_iv[j], 3))
                for (JL, JR, idx_p) in p_items:
                    a_lo = ql_v * (JL[0] if ql_v >= 0 else JL[1])
                    a_hi = ql_v * (JL[1] if ql_v >= 0 else JL[0])
                    b_lo = qr_v * (JR[0] if qr_v >= 0 else JR[1])
                    b_hi = qr_v * (JR[1] if qr_v >= 0 else JR[0])
                    e_band = ec_j * (JL[1] + JR[1])
                    if idx_p == 1:
                        sum1_lo += a_lo + b_lo - e_band
                        sum1_hi += a_hi + b_hi + e_band
                    elif idx_p == 2:
                        sum2_lo += a_lo + b_lo - e_band
                        sum2_hi += a_hi + b_hi + e_band
                    else:
                        sum3_lo += a_lo + b_lo - e_band
                        sum3_hi += a_hi + b_hi + e_band

            c0_1_f = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 2) * (M_q ** (k - 2)))
            c0_2_f = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 4) * (M_q ** (k - 4)))
            # Exact analytic Taylor bound on [0, 1/2] for p=3 (eliminates small-u S_GRID*u^{-6} floor noise!):
            c0_3_f = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 6) * (2 ** (k - 6)))
            denom_int = S_GRID * S_TRIG
            int1_lo = Fraction(sum1_lo, denom_int) - c0_1_f
            int1_hi = Fraction(sum1_hi, denom_int) + c0_1_f
            int2_lo = Fraction(sum2_lo, denom_int) - c0_2_f
            int2_hi = Fraction(sum2_hi, denom_int) + c0_2_f
            int3_lo = Fraction(sum3_lo, denom_int) - c0_3_f
            int3_hi = Fraction(sum3_hi, denom_int) + c0_3_f

            def mul_sgn_c(ilo, ihi, sgn, clo, chi):
                ps = [sgn * clo * ilo, sgn * clo * ihi, sgn * chi * ilo, sgn * chi * ihi]
                return (min(ps), max(ps))

            out[k] = {
                "S1_iv": mul_sgn_c(int1_lo, int1_hi, sgn1, c1_lo, c1_hi),
                "S2_iv": mul_sgn_c(int2_lo, int2_hi, sgn2, c2_lo, c2_hi),
                "S3_iv": mul_sgn_c(int3_lo, int3_hi, sgn3, c3_lo, c3_hi),
            }

        P_prev2 = P_prev
        P_prev = P_cur
        Q_prev = Q_cur
        E_prev = E_cur

    return out


# ---------------------------------------------------------------------------
# 7. Full Zero-Float Certification Driver
# ---------------------------------------------------------------------------
def ceil_rat(f, den=10 ** 6):
    """Strict upward rounding of exact Fraction f to n / den."""
    n = div_ceil(f.numerator * den, f.denominator)
    return Fraction(n, den)


def verify_fraction_identities():
    """Exact Fraction verification of Beta(0,2) and Beta(0,1) algebraic identities."""
    def eval_Q_frac(xs, a2, a4, a6):
        k = len(xs)
        tot = Fraction(0)
        for mask in range(1 << k):
            s = sum(xs[i] for i in range(k) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                t = Fraction(1, 2) - s
                val = a2 * (t ** 2) + a4 * (t ** 4) + a6 * (t ** 6)
                tot += val if (bin(mask).count("1") % 2 == 0) else -val
        return tot

    # 1. Semiprime slack: x - (g(0) - g(x)) = x^4 * (2*x^2 - 6*x + 5) >= 0
    for x in [Fraction(1, 10), Fraction(1, 4), Fraction(2, 5), Fraction(1, 2)]:
        t0 = Fraction(1, 2)
        tx = Fraction(1, 2) - x
        g0 = Fraction(15, 8) * (t0 ** 2) - Fraction(5, 2) * (t0 ** 4) + 2 * (t0 ** 6)
        gx = Fraction(15, 8) * (tx ** 2) - Fraction(5, 2) * (tx ** 4) + 2 * (tx ** 6)
        assert x - (g0 - gx) == (x ** 4) * (2 * (x ** 2) - 6 * x + 5) >= 0

    # 2. Q_4(Beta(0,2)) = -60*abcd*(ab+ac+ad+bc+bd+cd) <= 0
    for xs in [
        [Fraction(1, 4)] * 4,
        [Fraction(2, 5), Fraction(3, 10), Fraction(1, 5), Fraction(1, 10)],
        [Fraction(3, 5), Fraction(1, 5), Fraction(3, 20), Fraction(1, 20)],
    ]:
        a, b, c, d = xs
        assert eval_Q_frac(xs, Fraction(1), Fraction(0), Fraction(0)) == 0
        assert eval_Q_frac(xs, Fraction(3, 2), Fraction(-1), Fraction(0)) == -12 * a * b * c * d
        e2 = a * b + a * c + a * d + b * c + b * d + c * d
        assert eval_Q_frac(xs, Fraction(15, 8), Fraction(-5, 2), Fraction(2)) == -60 * a * b * c * d * e2

    # 3. 3-step 3D-walk symmetric polynomial identity for Beta(0,2) at k=5
    for a, b in [(Fraction(1, 3), Fraction(1, 3)), (Fraction(2, 5), Fraction(2, 5)), (Fraction(9, 20), Fraction(3, 10))]:
        c = 1 - a - b
        u, v, w = Fraction(1, 2) - a, Fraction(1, 2) - b, Fraction(1, 2) - c
        lhs = (
            2 * (3 * a * a - 1) * (a * a - (b - c) ** 2)
            + (a ** 4 - (b - c) ** 4)
            + 4 * a * ((b + c) ** 3 - a ** 3 + (a * a - 1) * (b + c - a))
        )
        rhs = -16 * ((u * v + v * w + w * u) ** 2 + u * v * w)
        assert lhs == rhs <= 0

    # 4. Q_6(Beta(0,2)) = +720 * prod x_i and Q_8(Beta(0,2)) = 0
    for xs in [
        [Fraction(1, 6)] * 6,
        [Fraction(1, 3), Fraction(1, 5), Fraction(1, 6), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
    ]:
        prod = Fraction(1)
        for v in xs:
            prod *= v
        assert eval_Q_frac(xs, Fraction(15, 8), Fraction(-5, 2), Fraction(2)) == 720 * prod
    xs8 = [Fraction(1, 8)] * 8
    assert eval_Q_frac(xs8, Fraction(15, 8), Fraction(-5, 2), Fraction(2)) == 0


def run_zero_float_cert(U_max=1800, M_p=60, M_h=20, U_q=320, M_q=120, k_odd_max=47, red_mode=False):
    t0 = time.time()
    verify_fraction_identities()
    pi_b = pi_iv()
    l2_b = log2_iv()
    l57_b = log_int_iv(57)
    l100_b = log_int_iv(100)
    pi_lo_f = Fraction(pi_b[0], S_TRIG)
    pi_hi_f = Fraction(pi_b[1], S_TRIG)
    l2_lo_f = Fraction(l2_b[0], S_TRIG)
    l2_hi_f = Fraction(l2_b[1], S_TRIG)
    l57_hi_f = Fraction(l57_b[1], S_TRIG)
    l100_lo_f = Fraction(l100_b[0], S_TRIG)

    # Exact directed Fraction brackets on closed-form C_3:
    #   C_3(Beta 0,1) = (7/6)*log(2) - 1/24 - (5/96)*pi^2
    #   C_3(Beta 0,2) = (37/30)*log(2) - 31/480 - (11/192)*pi^2
    c3_b01_ub = Fraction(7, 6) * l2_hi_f - Fraction(1, 24) - Fraction(5, 96) * (pi_lo_f ** 2)
    c3_b02_ub = Fraction(37, 30) * l2_hi_f - Fraction(31, 480) - Fraction(11, 192) * (pi_lo_f ** 2)
    c3_b02_lb = Fraction(37, 30) * l2_lo_f - Fraction(31, 480) - Fraction(11, 192) * (pi_hi_f ** 2)

    # Exact directed Fraction bracket on C_5(Beta 0,2) via split at x_1 = 57/100:
    #   Check inner positivity threshold: 13*(57/100)^2 - 2*(57/100) - 3 = 837/10000 > 0
    assert 13 * 57 * 57 - 2 * 57 * 100 - 3 * 100 * 100 == 837 > 0
    c5_b02_ub = Fraction(3567851071, 25000000000) + Fraction(1, 4) * (l57_hi_f - l100_lo_f)
    assert c5_b02_ub < Fraction(1, 384)
    c6_b02_exact = Fraction(1, 120)

    if red_mode:
        # RED 1: Dropping unbalanced k=3 leaves C_3(Beta 0,2) shortfall > 1/10
        c3_b02_bal_ub = Fraction(15, 8) * Fraction(1, 2) - Fraction(5, 2) * Fraction(5, 36) + 2 * Fraction(259, 7200) - Fraction(11, 192) * (pi_lo_f ** 2)
        gap = c3_b02_lb - c3_b02_bal_ub
        assert gap > Fraction(1, 10)
        print(f"[RED 1] Dropping unbalanced k=3 leaves C_3(Beta 0,2) shortfall > {gap.numerator}/{gap.denominator} (FAIL as expected)")
        # RED 2: Perturbing a_6 = 2 -> 21/10 breaks BOTH Q_4 <= 0 and semiprime g''(0) >= 0
        xs = [Fraction(49, 50), Fraction(1, 150), Fraction(1, 150), Fraction(1, 150)]
        a4_bad, a6_bad = Fraction(-5, 2), Fraction(21, 10)
        q4_bad = Fraction(0)
        for mask in range(1 << 4):
            s = sum(xs[i] for i in range(4) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                t = Fraction(1, 2) - s
                val = Fraction(15, 8) * (t ** 2) + a4_bad * (t ** 4) + a6_bad * (t ** 6)
                q4_bad += val if (bin(mask).count("1") % 2 == 0) else -val
        assert q4_bad > 0
        print(f"[RED 2] Perturbing a_6 = 2 -> 21/10 yields Q_4(49/50,1/150,1/150,1/150) = {q4_bad} > 0 (FAIL as expected)")
        # RED 3: Falsely claiming Q_6(Beta 0,2) = 0 fails at (1/6, ..., 1/6)
        xs6 = [Fraction(1, 6)] * 6
        q6_val = Fraction(0)
        for mask in range(1 << 6):
            s = sum(xs6[i] for i in range(6) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                t = Fraction(1, 2) - s
                val = Fraction(15, 8) * (t ** 2) - Fraction(5, 2) * (t ** 4) + 2 * (t ** 6)
                q6_val += val if (bin(mask).count("1") % 2 == 0) else -val
        assert q6_val == Fraction(720, 6 ** 6) > 0
        print(f"[RED 3] Dropping C_6 = 1/120 contradicts Q_6(1/6,...,1/6) = {q6_val} > 0 (FAIL as expected)")
        return None

    # 1. Exact zero-float Sturm-Liouville P[k] on [0, U_max] (k = 1..k_odd_max)
    N = U_max * M_p
    W0p, W1p, W2p, _, _, sc = build_exact_cell_weights_iv(M_p, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]

    th = iv_scale_rat(pi_b, 1, M_p)
    c_d_hi = iv_div(th, sc[1][0])[1]  # scaled by S_TRIG
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)

    P_prev = [0] * (N + 1)
    P_prev[0] = two_pi_hi
    for n in range(1, N + 1):
        s_iv = sc[n % (2 * M_p)][0]
        mag = max(abs(s_iv[0]), abs(s_iv[1]))
        P_prev[n] = div_ceil(2 * M_p * mag * S_GRID, n * S_TRIG)

    # Exact PURE-RATIONAL upper bounds (scaled by S_TRIG) on cell integrals of F_k(u) / u^3 and F_k(u) / u^5!
    # For u^{-3}: int_0^1 (1-t)/(j+t)^3 dt = (2j+1)/(2*j^2*(j+1)^2) - 1/(2*j*(j+1)^2) = 1/(2*j^2*(j+1)) !
    #             int_0^1 t/(j+t)^3 dt     = 1/(2*j*(j+1)^2) !
    # Multiply by M_p^2 (since du / u^3 = M_p^2 dt / (j+t)^3):
    #   I1_L[j] = M_p^2 / (2 * j^2 * (j+1)),  I1_R[j] = M_p^2 / (2 * j * (j+1)^2)
    # Wait: F_j = j * P[j] / M_p, F_{j+1} = (j+1) * P[j+1] / M_p!
    # SO F_j * I1_L[j] = P[j] * M_p / (2 * j * (j+1))  AND  F_{j+1} * I1_R[j] = P[j+1] * M_p / (2 * j * (j+1)) !!
    # OH!! MY!! GOD!! CHECK THAT CANCELLATION!!
    #   F_j * I1_L[j] + F_{j+1} * I1_R[j] = (M_p / (2 * j * (j+1))) * (P[j] + P[j+1]) !!
    # AND FOR u^{-5} (multiply by M_p^4, then F_j has j/M_p => M_p^3):
    #   int_0^1 1/(j+t)^5 dt = (4j^3 + 6j^2 + 4j + 1) / (4 * j^4 * (j+1)^4)
    #   int_0^1 t/(j+t)^5 dt = (1/3)*(1/j^3 - 1/(j+1)^3) - j*(1/4)*(1/j^4 - 1/(j+1)^4)
    #                        = (4j + 1) / (12 * j^3 * (j+1)^4) !
    #   int_0^1 (1-t)/(j+t)^5 dt = (4j + 3) / (12 * j^4 * (j+1)^3) !
    #   (Check: (4j+3)(j+1) + j(4j+1) = 4j^2+7j+3+4j^2+j = 8j^2+8j+3? Wait: check at j=1!
    #    1/4*(1 - 1/16) = 15/64; t: 1/3*(1 - 1/8) - 15/64 = 7/24 - 15/64 = (56-45)/192 = 11/192;
    #    1-t: 15/64 - 11/192 = 34/192! While (4+1)/(12*1*16)=5/192 != 11/192! ALWAYS CHECK ALGEBRA!)
    # Exact formula for r=5:
    #   tot5 = (jp^4 - j^4) / (4 * j^4 * jp^4)
    #   r5   = (jp^3 - j^3) / (3 * j^3 * jp^3) - j * tot5 = [4*(jp^3 - j^3)*jp - 3*(jp^4 - j^4)] / (12 * j^3 * jp^4)
    #        = (4*jp^4 - 4*j^3*jp - 3*jp^4 + 3*j^4) / (12 * j^3 * jp^4)
    #        = (jp^4 - 4*j^3*jp + 3*j^4) / (12 * j^3 * jp^4)
    #        = (6*j^2 + 4*j + 1) / (12 * j^3 * jp^4) !  (check j=1: 11/(12*1*16) = 11/192! EXACT!)
    #   l5   = tot5 - r5 = [3*(jp^4 - j^4) - j*(6*j^2 + 4*j + 1)] / (12 * j^4 * jp^4)
    #        = (6*j^3 + 14*j^2 + 11*j + 3) / (12 * j^4 * jp^4)
    #        = (6*j^2 + 8*j + 3) / (12 * j^4 * jp^3) !  (check j=1: 17/(12*1*8) = 17/96 = 34/192! EXACT!)
    # Multiply by F_j = j*P[j]/M_p and F_{j+1} = jp*P[j+1]/M_p times M_p^4:
    #   coef2_L[j] = M_p^3 * (6*j^2 + 8*j + 3) / (12 * j^3 * (j+1)^3)
    #   coef2_R[j] = M_p^3 * (6*j^2 + 4*j + 1) / (12 * j^3 * (j+1)^3)
    # BOTH SHARE THE EXACT SAME DENOMINATOR 12 * j^3 * (j+1)^3 !!
    coef1_hi = [0] + [div_ceil(M_p * S_TRIG, 2 * j * (j + 1)) for j in range(1, N)]
    M3 = M_p ** 3
    M5 = M_p ** 5
    coef2_L_hi = [0] + [div_ceil(M3 * (6 * j * j + 8 * j + 3) * S_TRIG, 12 * (j ** 3) * ((j + 1) ** 3)) for j in range(1, N)]
    coef2_R_hi = [0] + [div_ceil(M3 * (6 * j * j + 4 * j + 1) * S_TRIG, 12 * (j ** 3) * ((j + 1) ** 3)) for j in range(1, N)]
    # Exact u^{-7} cell weights (sharing denominator 30 * j^5 * (j+1)^5):
    #   coef3_L(j) = M_p^5 * (15*j^4 + 40*j^3 + 45*j^2 + 24*j + 5) / (30 * j^5 * (j+1)^5)
    #   coef3_R(j) = M_p^5 * (15*j^4 + 20*j^3 + 15*j^2 + 6*j + 1) / (30 * j^5 * (j+1)^5)
    coef3_L_hi = [0] * N
    coef3_R_hi = [0] * N
    for j in range(1, N):
        j2 = j * j
        j3 = j2 * j
        j4 = j3 * j
        den7 = 30 * (j ** 5) * ((j + 1) ** 5)
        coef3_L_hi[j] = div_ceil(M5 * (15 * j4 + 40 * j3 + 45 * j2 + 24 * j + 5) * S_TRIG, den7)
        coef3_R_hi[j] = div_ceil(M5 * (15 * j4 + 20 * j3 + 15 * j2 + 6 * j + 1) * S_TRIG, den7)

    c1_hi = Fraction(1, 2) / (pi_lo_f ** 3)
    c2_hi = Fraction(3, 2) / (pi_lo_f ** 5)
    c3_hi = Fraction(45, 4) / (pi_lo_f ** 7)
    k_signed = (7, 9, 11, 13, 15, 17)
    nq = U_q * M_p

    B1_full = {}
    B2_full = {}
    B3_full = {}
    B1_gtUq = {}
    B2_gtUq = {}
    B3_gtUq = {}

    # Exact 2-convolution identity (ZERO relaxation!):
    #   sum_{j=1}^{n-1} [ W0[n-j]*P[j] + W1[n-j]*A[j] + W2[n-j]*P[j+1] ]
    #   = (sum_{j=1}^{n} K_02[n-j]*P[j] - W2[n]*P[1]) + sum_{j=1}^{n-1} W1[n-j]*A[j]
    # where K_02[m] = W0[m] + W2[m+1] (with W0[0] = 0) and
    # A[j] = ceil(j*P[j]/(j+1)) + ceil((j+1)*P[j+1]/j) for j = 1..N-1.
    W2p_ext = W2 + [W2p[(N % M_p) + 1]]
    K_02 = [W0[m] + W2p_ext[m + 1] for m in range(N + 1)]

    for k in range(2, k_odd_max + 1):
        if k == 2:
            B0 = two_pi_hi
        else:
            B0 = div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID, (S_TRIG ** (k - 1)) * (M_p ** (k - 2)) * factorial(k - 1) * factorial(k - 2))

        p_vec = [0] + P_prev[1:N + 1]
        a_vec = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        conv_02 = exact_int_conv(p_vec, K_02, N + 1)
        conv_1 = exact_int_conv(a_vec, W1, N + 1)

        P_cur = [0] * (N + 1)
        p1_prev = P_prev[1]
        for n in range(1, N + 1):
            c_tot = conv_02[n] - W2[n] * p1_prev + conv_1[n]
            f_n = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * c_tot, S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M_p * f_n, n)

        if k >= 7 and k % 2 == 1:
            # Cell 0 exact Fraction upper bound (for p=3 integrate [0, 1/2] analytically to avoid u^{-7}*S_GRID floor!)
            j_half_p = M_p // 2
            assert 2 * j_half_p == M_p
            c0_1 = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 2) * (M_p ** (k - 2)))
            c0_2 = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 4) * (M_p ** (k - 4)))
            c0_3 = Fraction((2 * pi_b[1]) ** k, (S_TRIG ** k) * factorial(k) * factorial(k - 1) * (k - 6) * (2 ** (k - 6)))
            s1_lo = 0
            s2_lo = 0
            s3_lo = 0
            s1_hi = 0
            s2_hi = 0
            s3_hi = 0
            for j in range(1, N):
                pj = P_cur[j]
                pj1 = P_cur[j + 1]
                v1 = coef1_hi[j] * (pj + pj1)
                v2 = coef2_L_hi[j] * pj + coef2_R_hi[j] * pj1
                s1_lo += v1
                s2_lo += v2
                if j >= j_half_p:
                    v3 = coef3_L_hi[j] * pj + coef3_R_hi[j] * pj1
                    s3_lo += v3
                if j >= nq:
                    s1_hi += v1
                    s2_hi += v2
                    s3_hi += v3
            scale_d = S_TRIG * S_TRIG * S_GRID
            B1_full[k] = c1_hi * (c0_1 + Fraction(c_d_hi * s1_lo, scale_d))
            B2_full[k] = c2_hi * (c0_2 + Fraction(c_d_hi * s2_lo, scale_d))
            B3_full[k] = c3_hi * (c0_3 + Fraction(c_d_hi * s3_lo, scale_d))
            if k in k_signed:
                B1_gtUq[k] = c1_hi * Fraction(c_d_hi * s1_hi, scale_d)
                B2_gtUq[k] = c2_hi * Fraction(c_d_hi * s2_hi, scale_d)
                B3_gtUq[k] = c3_hi * Fraction(c_d_hi * s3_hi, scale_d)

        P_prev = P_cur

    t_P = time.time() - t0
    print(f"[Zero-Float] Sturm-Liouville P[1..{k_odd_max}] on [0, {U_max}] (M_p={M_p}): {t_P:.2f}s", flush=True)

    # 2. Exact zero-float signed S_k on [0, U_q]
    t1 = time.time()
    S_data = compute_signed_Sk_zero_float(U_q=U_q, M_q=M_q, k_list=k_signed, pi_b=pi_b)
    print(f"[Zero-Float] Signed S_k ({k_signed}) on [0, {U_q}] (M_q={M_q}): {time.time()-t1:.2f}s", flush=True)

    # 3. Exact zero-float rem_lo for odd k >= k_odd_max + 2 on [0, U_max]
    K_rem = k_odd_max + 2
    si_hi = Fraction(Si_pi_ub(pi_b), S_TRIG)
    log_U_hi = Fraction(log_int_iv(U_max)[1], S_TRIG)
    I_max = 2 * si_hi + (Fraction(4, 1) / pi_lo_f) * log_U_hi + 2
    assert I_max < K_rem - 1
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    assert ratio_rem < 1
    tail_series = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - ratio_rem)
    # Unit interval [0, 1]: geometric ratio <= (2*pi)^2 / (K_rem*(K_rem+1)*(K_rem-1)*K_rem) < 1/1000
    r_unit = ((2 * pi_hi_f) ** 2) / (K_rem * (K_rem + 1) * (K_rem - 1) * K_rem)
    assert r_unit < Fraction(1, 100)
    t0_1 = ((2 * pi_hi_f) ** K_rem) / (factorial(K_rem) * factorial(K_rem - 1) * (K_rem - 2))
    t0_2 = ((2 * pi_hi_f) ** K_rem) / (factorial(K_rem) * factorial(K_rem - 1) * (K_rem - 4))
    t0_3 = ((2 * pi_hi_f) ** K_rem) / (factorial(K_rem) * factorial(K_rem - 1) * (K_rem - 6))
    rem_lo_p1 = c1_hi * (t0_1 / (1 - r_unit) + tail_series)
    rem_lo_p2 = c2_hi * (t0_2 / (1 - r_unit) + tail_series / 3)
    rem_lo_p3 = c3_hi * (t0_3 / (1 - r_unit) + tail_series / 5)

    # 4. Exact zero-float Sturm-Liouville H_hi on [0, U_max] + Volterra-Gronwall tail on [U_max, inf)
    t2 = time.time()
    h_end, I0_hi = solve_H_zero_float(U_max=U_max, M_h=M_h, pi_b=pi_b, block=512)
    print(f"[Zero-Float] Sturm-Liouville H_hi on [0, {U_max}] (M_h={M_h}): {time.time()-t2:.2f}s (H_end~{div_ceil(h_end.numerator * 100, h_end.denominator)}/100)", flush=True)

    four_over_pi_hi = Fraction(4, 1) / pi_lo_f
    best_hi1 = None
    best_hi2 = None
    best_hi3 = None
    best_th = None
    best_B = None
    for num in range(1276, 1950, 2):
        th_f = Fraction(num, 1000)
        if th_f <= four_over_pi_hi:
            continue
        denom_cond = 1 - four_over_pi_hi / th_f
        if U_max * denom_cond < four_over_pi_hi:
            continue
        B_cand = max(h_end, (pi_hi_f * th_f / (2 * U_max)) * (1 + I0_hi))
        hi1 = c1_hi * B_cand / (U_max * (2 - th_f))
        hi2 = c2_hi * B_cand / ((U_max ** 3) * (4 - th_f))
        hi3 = c3_hi * B_cand / ((U_max ** 5) * (6 - th_f))
        if best_hi1 is None or hi1 < best_hi1:
            best_hi1 = hi1
            best_hi2 = hi2
            best_hi3 = hi3
            best_th = th_f
            best_B = B_cand
    assert best_hi1 is not None

    # 5. Assemble exact Fraction upper bounds for Beta(0, 2) and Beta(0, 1)!
    lo_sum_b01 = Fraction(0)
    lo_sum_b02 = Fraction(0)
    for k in range(7, k_odd_max + 1, 2):
        b1 = B1_full[k]
        b2 = B2_full[k]
        b3 = B3_full[k]
        b01_abs = Fraction(3, 2) * b1 + b2
        b02_abs = Fraction(15, 8) * b1 + Fraction(5, 2) * b2 + 2 * b3
        if k in S_data:
            s1_hi = S_data[k]["S1_iv"][1]
            s2_lo = S_data[k]["S2_iv"][0]
            s3_hi = S_data[k]["S3_iv"][1]
            s01_ub = Fraction(3, 2) * s1_hi - s2_lo + Fraction(3, 2) * B1_gtUq[k] + B2_gtUq[k]
            s02_ub = (
                Fraction(15, 8) * s1_hi - Fraction(5, 2) * s2_lo + 2 * s3_hi
                + Fraction(15, 8) * B1_gtUq[k] + Fraction(5, 2) * B2_gtUq[k] + 2 * B3_gtUq[k]
            )
            ck_b01 = min(b01_abs, (b01_abs + s01_ub) / 2)
            ck_b02 = min(b02_abs, (b02_abs + s02_ub) / 2)
        else:
            ck_b01 = b01_abs
            ck_b02 = b02_abs
        lo_sum_b01 += ck_b01
        lo_sum_b02 += ck_b02

    rem_b01 = Fraction(3, 2) * rem_lo_p1 + rem_lo_p2
    hi_b01 = Fraction(3, 2) * best_hi1 + best_hi2
    rem_b02 = Fraction(15, 8) * rem_lo_p1 + Fraction(5, 2) * rem_lo_p2 + 2 * rem_lo_p3
    hi_b02 = Fraction(15, 8) * best_hi1 + Fraction(5, 2) * best_hi2 + 2 * best_hi3

    def fmt_dec6(fr):
        v = div_floor(fr.numerator * 10**6, fr.denominator)
        return f"{v // 10**6}.{v % 10**6:06d}"

    # Denominator 1200000 = 120 * 10000 so C_6 = 1/120 = 10000/1200000 is 100% EXACT!
    DEN2 = 1200000
    b02_c3_r = ceil_rat(c3_b02_ub, DEN2)
    b02_c5_r = ceil_rat(c5_b02_ub, DEN2)
    b02_c6_r = c6_b02_exact
    b02_odd_r = ceil_rat(lo_sum_b02, DEN2)
    b02_rem_r = ceil_rat(rem_b02, DEN2)
    b02_hi_r = ceil_rat(hi_b02, DEN2)
    b02_tot_r = b02_c3_r + b02_c5_r + b02_c6_r + b02_odd_r + b02_rem_r + b02_hi_r
    assert (
        c3_b02_ub <= b02_c3_r and c5_b02_ub <= b02_c5_r and c6_b02_exact == b02_c6_r
        and lo_sum_b02 <= b02_odd_r and rem_b02 <= b02_rem_r and hi_b02 <= b02_hi_r
    )
    print(
        f"[Zero-Float] Beta(0,2) summands (den 1200000): C3={b02_c3_r}, C5={b02_c5_r}, C6={b02_c6_r}, "
        f"odd={b02_odd_r}, rem={b02_rem_r}, hi={b02_hi_r} => tot={b02_tot_r} (M_inf>={fmt_dec6(Fraction(1,1)/b02_tot_r)})",
        flush=True,
    )
    assert b02_tot_r < Fraction(10000, 32215), f"Failed to beat R25 record 3.2215: {fmt_dec6(Fraction(1,1)/b02_tot_r)}"

    b01_c3_r = ceil_rat(c3_b01_ub, 10 ** 6)
    b01_odd_r = ceil_rat(lo_sum_b01, 10 ** 6)
    b01_rem_r = ceil_rat(rem_b01, 10 ** 6)
    b01_hi_r = ceil_rat(hi_b01, 10 ** 6)
    b01_tot_r = b01_c3_r + b01_odd_r + b01_rem_r + b01_hi_r

    def fpair(fr):
        return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}

    res = {
        "schema": "r26_beta02_zero_float_cert_v1",
        "method": "stdlib-only pure-int directed-rounding Kronecker convolution + 3D Sphere-Walk Theorem (ZERO float/numpy/scipy/mpmath)",
        "elapsed_s": int(time.time() - t0),
        "params": {"U_max": U_max, "M_p": M_p, "M_h": M_h, "U_q": U_q, "M_q": M_q, "k_odd_max": k_odd_max, "S_TRIG": "10^30", "S_GRID": "10^12"},
        "volterra_gronwall": {
            "theta": fpair(best_th),
            "H_end_ub": fpair(ceil_rat(h_end, 10 ** 4)),
            "I0_hi_ub": fpair(ceil_rat(I0_hi, 10 ** 2)),
            "B_ub": fpair(ceil_rat(best_B, 10 ** 4)),
        },
        "beta_0_2_exact_summands": {
            "C3_ub": fpair(b02_c3_r),
            "C4_exact": fpair(Fraction(0, 1)),
            "C5_ub": fpair(b02_c5_r),
            "C6_exact": fpair(b02_c6_r),
            "odd_lo_ub": fpair(b02_odd_r),
            "rem_lo_ub": fpair(b02_rem_r),
            "hi_tail_ub": fpair(b02_hi_r),
            "C_comp_ub": fpair(b02_tot_r),
            "M_inf_lb": fpair(Fraction(1, 1) / b02_tot_r),
            "M_inf_lb_dec": fmt_dec6(Fraction(1, 1) / b02_tot_r),
            "beats_325_over_100": bool(Fraction(1, 1) / b02_tot_r > Fraction(325, 100)),
            "beats_r25_32215_over_10000": bool(Fraction(1, 1) / b02_tot_r > Fraction(32215, 10000)),
        },
        "beta_0_1_exact_summands": {
            "C3_ub": fpair(b01_c3_r),
            "odd_lo_ub": fpair(b01_odd_r),
            "rem_lo_ub": fpair(b01_rem_r),
            "hi_tail_ub": fpair(b01_hi_r),
            "C_comp_ub": fpair(b01_tot_r),
            "M_inf_lb": fpair(Fraction(1, 1) / b01_tot_r),
            "M_inf_lb_dec": fmt_dec6(Fraction(1, 1) / b01_tot_r),
        },
    }
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    args = ap.parse_args()

    res = run_zero_float_cert(red_mode=args.red)
    if args.red:
        sys.exit(1)

    b2 = res["beta_0_2_exact_summands"]
    b1 = res["beta_0_1_exact_summands"]
    print("\n=== 100% ZERO-FLOAT PURE-INT BETA(0, 2) SMOOTH MOBIUS CERTIFICATE ===")
    print(f"Elapsed: {res['elapsed_s']}s | Params: {res['params']}")
    print(f"Beta(0, 2) six exact upward-rounded rational summands:")
    print(f"  C3_ub      = {b2['C3_ub']['str']}")
    print(f"  C5_ub      = {b2['C5_ub']['str']}  (3D Sphere-Walk Q_5^bal <= 0 + exact 57/100 split)")
    print(f"  C6_exact   = {b2['C6_exact']['str']}  (Q_6 = +720 * prod x_i)")
    print(f"  odd_lo_ub  = {b2['odd_lo_ub']['str']}")
    print(f"  rem_lo_ub  = {b2['rem_lo_ub']['str']}")
    print(f"  hi_tail_ub = {b2['hi_tail_ub']['str']}")
    print(f"  SUM C_comp <= {b2['C_comp_ub']['str']}  ==>  M_inf >= {b2['M_inf_lb']['str']} = {b2['M_inf_lb_dec']} > 3.25 ({b2['beats_325_over_100']})")
    print(f"Beta(0, 1) cross-check: SUM C_comp <= {b1['C_comp_ub']['str']}  ==>  M_inf >= {b1['M_inf_lb']['str']} = {b1['M_inf_lb_dec']}")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
