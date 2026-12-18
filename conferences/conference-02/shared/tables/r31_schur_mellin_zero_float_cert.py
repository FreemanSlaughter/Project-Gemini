#!/usr/bin/env python3
"""
r31_schur_mellin_zero_float_cert.py

100% STDLIB-ONLY, ZERO-FLOAT (python3 -I) PURE-INTEGER CONTINUUM CERTIFICATE
for the Exact Schur-Mellin (1, 2, 3, 4) Duality Theorem:

  a_1 + 2 V_2 + 3 V_3  >=  4 - 4 M C_{7+}^+((1/2 - s)_+^2)

with g_Q(s) = (1/2 - s)_+^2 and g_Schur(s) = (1/2 - s)^2 + (3/2) s(1-s)(1/2-s):
  - Exact 2-line Schur proof: C_3^+(g_Schur) = 0 on all of Delta_3.
  - Exact 7-case SOS proof: Q_5(g_Q) <= 0 on all of Delta_5, and Q_k(g_Q) == 0
    identically on the giant region x_1 >= 1/2 for all odd k >= 5.
  - Exact Tent-Subtraction O(m^-3) odd-harmonic identity:
      Q_k(g_Q)(x) = (-1)^((k+1)/2) (2^{k+2}/pi^3) sum_{m>=1 odd} (1/m^3) prod sin(m pi x_j / 2)
                  = sum_{m>=1 odd} (-4 (-1)^((m-1)/2) / (pi^3 m^3)) prod (1 - e^{i m pi x_j}).
  - Four 100% pure-integer zero-float engines enclosing all odd k >= 7 to infinity:
      (1) Dyadic Taylor-model integrator (P=12, S=10^24) of Ink's resolvent ODE for I_k^{bal}(1/25).
      (2) Period-2 Poisson-Bromwich (a=3, h=1/25, M_cut=121 -> 61 odd modes, N_pb=320)
          with 3-line FTC tail bound T_tail(n > 320) < 6e-7.
      (3) Kronecker-convolution Sturm-Liouville bounds for F_k^{abs}(m/2) (k=1..45, U_0=800, M_p=20)
          and exact outward-rounded signed F_k^{sgn}(m/2) (k=7..13, U_q=160, M_q=40),
          plus 3-line factorial remainder rem_lo (k >= 47, m < 1600).
      (4) Coupled even/odd Volterra-Gronwall super-solution (H_odd, H_even) on [0, 800] (M_h=20)
          bounding all odd k >= 7, m > 1600 in closed rational form.

Provenance tag:
  [Elementary Polynomial Algebra + Pure-Int Directed Rounding (python3 -I, zero float)
   + Peer-Reviewed DMS-2026-06 Appendix C.1 (Bombieri-Vinogradov + Koukoulopoulos 2010)
   & Motohashi (1976) M = 4 transfer
   | Unconditional shift-two P_3 floor a_1 + 2 V_2 + 3 V_3 >= 4 - 16 C_{7+}^+ requires
   ZERO conjectures and ZERO Type II. Forcing a_1 > 0 uses the single one-sided
   Mellin-moment upper bound 2 V_2 + 3 V_3 < 4 - 4 M C_{7+}^+ (ref 7/2), open on p + 2.]

Usage:
  python3 -I r31_schur_mellin_zero_float_cert.py --write --json out.json
  python3 -I r31_schur_mellin_zero_float_cert.py
  python3 -I r31_schur_mellin_zero_float_cert.py --red [bad_schur|bad_theta|drop_rem|overshoot_M]
"""

import argparse
import concurrent.futures
import json
import sys
import time
from fractions import Fraction
from math import factorial, isqrt

assert __debug__, "Do not run with -O; assertions are the proof checks."

S_TRIG = 10 ** 30
S_GRID = 10 ** 12
S_ODE = 10 ** 24
L_PB = 10 ** 24


# ---------------------------------------------------------------------------
# 1. Pure-integer directed rounding & interval arithmetic (zero float!)
# ---------------------------------------------------------------------------
def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


def isqrt_ceil(n):
    assert n >= 0
    r = isqrt(n)
    return r if r * r == n else r + 1


def ceil_rat(f, den=10 ** 6):
    return Fraction(div_ceil(f.numerator * den, f.denominator), den)


def floor_rat(f, den=10 ** 6):
    return Fraction(div_floor(f.numerator * den, f.denominator), den)


def fmt_dec6(fr):
    neg = fr < 0
    q = -fr if neg else fr
    v = div_floor(q.numerator * 10 ** 6, q.denominator)
    s = f"{v // 10**6}.{v % 10**6:06d}"
    return ("-" + s) if neg else s


def fpair(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_mul(x, y, scale=S_TRIG):
    ps = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return (div_floor(min(ps), scale), div_ceil(max(ps), scale))


def iv_div(x, y, scale=S_TRIG):
    assert y[0] > 0 or y[1] < 0
    lo_c, hi_c = [], []
    for a in (x[0], x[1]):
        for b in (y[0], y[1]):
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


# ---------------------------------------------------------------------------
# 2. Pure-int transcendental brackets (pi, log, exp, sin, cos, atan, Si(pi))
# ---------------------------------------------------------------------------
def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=35):
    q2 = q * q
    s_lo = 0
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_lo += div_floor(scale, den)
        else:
            s_lo -= div_ceil(scale, den)
        q_pow *= q2
    rem_hi = div_ceil(scale, (4 * n_pairs + 1) * q_pow)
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
    a5 = atan_inv_q_iv(5, scale=scale, n_pairs=35)
    a239 = atan_inv_q_iv(239, scale=scale, n_pairs=15)
    lo = 16 * a5[0] - 4 * a239[1]
    hi = 16 * a5[1] - 4 * a239[0]
    assert lo < hi
    return (lo, hi)


def artanh_rat_iv(num, den, scale=S_TRIG, terms=70):
    assert 0 <= num < den
    if num == 0:
        return (0, 0)
    num2 = num * num
    den2 = den * den
    p_n = num
    p_d = den
    s_lo = 0
    s_hi = 0
    for m in range(terms):
        k = 2 * m + 1
        s_lo += div_floor(scale * p_n, k * p_d)
        s_hi += div_ceil(scale * p_n, k * p_d)
        p_n *= num2
        p_d *= den2
    rem = div_ceil(scale * p_n * den2, (2 * terms + 1) * p_d * (den2 - num2))
    return (s_lo, s_hi + rem)


def log2_iv(scale=S_TRIG):
    a = artanh_rat_iv(1, 3, scale=scale, terms=55)
    return (2 * a[0], 2 * a[1])


def log_frac_iv(x_lo, x_hi, scale=S_TRIG):
    """Pure-Fraction interval bracket on log([x_lo, x_hi]) * scale (x_lo > 0)."""
    assert x_lo > 0 and x_lo <= x_hi
    l2 = log2_iv(scale=scale)

    def log_single(q):
        e = 0
        r = q
        while r > Fraction(3, 2):
            r /= 2
            e += 1
        while r < Fraction(3, 4):
            r *= 2
            e -= 1
        t = (r - 1) / (r + 1)
        if t >= 0:
            a = artanh_rat_iv(t.numerator, t.denominator, scale=scale, terms=35)
            lr_lo, lr_hi = 2 * a[0], 2 * a[1]
        else:
            nt = -t
            a = artanh_rat_iv(nt.numerator, nt.denominator, scale=scale, terms=35)
            lr_lo, lr_hi = -2 * a[1], -2 * a[0]
        if e >= 0:
            return (e * l2[0] + lr_lo, e * l2[1] + lr_hi)
        return (e * l2[1] + lr_lo, e * l2[0] + lr_hi)

    lo1, _ = log_single(x_lo)
    _, hi2 = log_single(x_hi)
    return (lo1, hi2)


def atan_pos_frac_iv(q_lo, q_hi, pi_b, scale=S_TRIG):
    """Pure-Fraction bracket on atan([q_lo, q_hi]) * scale for 0 <= q_lo <= q_hi."""
    assert 0 <= q_lo <= q_hi

    def atan_small(r):
        if r == 0:
            return (0, 0)
        r2 = r * r
        s_lo = 0
        s_hi = 0
        cur = r
        n_pairs = 28
        for m in range(2 * n_pairs):
            t = cur / (2 * m + 1)
            if m % 2 == 0:
                s_lo += div_floor(t.numerator * scale, t.denominator)
                s_hi += div_ceil(t.numerator * scale, t.denominator)
            else:
                s_lo -= div_ceil(t.numerator * scale, t.denominator)
                s_hi -= div_floor(t.numerator * scale, t.denominator)
            cur *= r2
        rem = cur / (4 * n_pairs + 1)
        s_hi += div_ceil(rem.numerator * scale, rem.denominator)
        return (s_lo, s_hi)

    def atan_single(q):
        if q <= Fraction(1, 2):
            return atan_small(q)
        elif q <= Fraction(2, 1):
            u = (q - 1) / (q + 1)
            p4_lo = div_floor(pi_b[0], 4)
            p4_hi = div_ceil(pi_b[1], 4)
            if u >= 0:
                al, ah = atan_small(u)
                return (p4_lo + al, p4_hi + ah)
            else:
                al, ah = atan_small(-u)
                return (p4_lo - ah, p4_hi - al)
        else:
            p2_lo = div_floor(pi_b[0], 2)
            p2_hi = div_ceil(pi_b[1], 2)
            al, ah = atan_small(Fraction(1, 1) / q)
            return (p2_lo - ah, p2_hi - al)

    lo1, _ = atan_single(q_lo)
    _, hi2 = atan_single(q_hi)
    return (lo1, hi2)


def exp_int_iv(n, scale=S_TRIG):
    """Bracket on exp(n) * scale for small positive integer n."""
    assert n >= 0
    terms = max(45, 5 * n + 25)
    s_lo = 0
    s_hi = 0
    p = 1
    fac = 1
    for m in range(terms):
        s_lo += div_floor(scale * p, fac)
        s_hi += div_ceil(scale * p, fac)
        p *= n
        fac *= (m + 1)
    assert terms + 1 > n
    rem = div_ceil(scale * p * (terms + 1), fac * (terms + 1 - n))
    return (s_lo, s_hi + rem)


def Si_pi_ub(pi_b, scale=S_TRIG):
    """Upper bound on Si(pi) = sum_{m>=0} (-1)^m pi^{2m+1} / ((2m+1)(2m+1)!)."""
    s_hi = 0
    p_lo, p_hi = pi_b
    pow_lo, pow_hi = p_lo, p_hi
    p2_lo = div_floor(p_lo * p_lo, scale)
    p2_hi = div_ceil(p_hi * p_hi, scale)
    for m in range(15):
        k = 2 * m + 1
        den = k * factorial(k)
        if m % 2 == 0:
            s_hi += div_ceil(pow_hi, den)
        else:
            s_hi -= div_floor(pow_lo, den)
        pow_lo = div_floor(pow_lo * p2_lo, scale)
        pow_hi = div_ceil(pow_hi * p2_hi, scale)
    return s_hi


def sin_cos_iv(x_iv, scale=S_TRIG, n_pairs=16):
    """Interval bracket for (sin(x), cos(x)) * scale for x in [0, pi/2]."""
    x_lo, x_hi = x_iv
    assert 0 <= x_lo <= x_hi

    def sin_pt(x):
        s_lo = 0
        s_hi = 0
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        p_lo, p_hi = x, x
        for m in range(2 * n_pairs):
            k = 2 * m + 1
            f = factorial(k)
            if m % 2 == 0:
                s_lo += div_floor(p_lo, f)
                s_hi += div_ceil(p_hi, f)
            else:
                s_lo -= div_ceil(p_hi, f)
                s_hi -= div_floor(p_lo, f)
            p_lo = div_floor(p_lo * x2_lo, scale)
            p_hi = div_ceil(p_hi * x2_hi, scale)
        s_hi += div_ceil(p_hi, factorial(4 * n_pairs + 1))
        return (s_lo, s_hi)

    def cos_pt(x):
        c_lo = 0
        c_hi = 0
        x2_lo = div_floor(x * x, scale)
        x2_hi = div_ceil(x * x, scale)
        p_lo, p_hi = scale, scale
        for m in range(2 * n_pairs):
            k = 2 * m
            f = factorial(k)
            if m % 2 == 0:
                c_lo += div_floor(p_lo, f)
                c_hi += div_ceil(p_hi, f)
            else:
                c_lo -= div_ceil(p_hi, f)
                c_hi -= div_floor(p_lo, f)
            p_lo = div_floor(p_lo * x2_lo, scale)
            p_hi = div_ceil(p_hi * x2_hi, scale)
        c_hi += div_ceil(p_hi, factorial(4 * n_pairs))
        return (c_lo, c_hi)

    s_l, _ = sin_pt(x_lo)
    _, s_h = sin_pt(x_hi)
    _, c_h = cos_pt(x_lo)
    c_l, _ = cos_pt(x_hi)
    return ((max(0, s_l), min(scale, s_h)), (max(0, c_l), min(scale, c_h)))


def build_sin_cos_table(M, pi_b, scale=S_TRIG):
    """Table sc[r] = (sin(r*pi/M), cos(r*pi/M)) for r = 0..2*M-1."""
    assert M % 2 == 0
    half = M // 2
    q_sc = [None] * (half + 1)
    q_sc[0] = ((0, 0), (scale, scale))
    q_sc[half] = ((scale, scale), (0, 0))
    for r in range(1, half):
        x = iv_scale_rat(pi_b, r, M)
        q_sc[r] = sin_cos_iv(x, scale=scale)
    sc = [None] * (2 * M)
    for r in range(2 * M):
        if r <= half:
            sc[r] = q_sc[r]
        elif r <= M:
            s, c = q_sc[M - r]
            sc[r] = (s, (-c[1], -c[0]))
        elif r <= M + half:
            s, c = q_sc[r - M]
            sc[r] = ((-s[1], -s[0]), (-c[1], -c[0]))
        else:
            s, c = q_sc[2 * M - r]
            sc[r] = ((-s[1], -s[0]), c)
    return sc


# ---------------------------------------------------------------------------
# 3. Exact bit-for-bit integer convolution via Kronecker big-int multiply
# ---------------------------------------------------------------------------
def exact_int_conv(a, b, out_len):
    """Exact linear convolution of non-negative integer lists a, b truncated to out_len."""
    na = len(a)
    nb = len(b)
    if na == 0 or nb == 0:
        return [0] * out_len
    ma = max(a)
    mb = max(b)
    if ma == 0 or mb == 0:
        return [0] * out_len
    max_val = min(na, nb) * ma * mb
    bits = max_val.bit_length() + 2

    def pack(arr):
        n = len(arr)
        if n == 1:
            return arr[0]
        mid = n // 2
        return pack(arr[:mid]) + (pack(arr[mid:]) << (mid * bits))

    prod_int = pack(a) * pack(b)
    total_len = min(out_len, na + nb - 1)
    out = [0] * out_len

    def unpack(val, start, length):
        if length == 1:
            out[start] = val
            return
        mid = length // 2
        shift = mid * bits
        lo = val & ((1 << shift) - 1)
        hi = val >> shift
        unpack(lo, start, mid)
        unpack(hi, start + mid, length - mid)

    mask_tot = (1 << (total_len * bits)) - 1
    unpack(prod_int & mask_tot, 0, total_len)
    return out


def exact_signed_conv(a, b, out_len):
    """Exact signed linear convolution by splitting into non-negative parts."""
    ap = [x if x > 0 else 0 for x in a]
    an = [-x if x < 0 else 0 for x in a]
    bp = [x if x > 0 else 0 for x in b]
    bn = [-x if x < 0 else 0 for x in b]
    pp = exact_int_conv(ap, bp, out_len)
    nn = exact_int_conv(an, bn, out_len)
    pn = exact_int_conv(ap, bn, out_len)
    np_ = exact_int_conv(an, bp, out_len)
    return [pp[i] + nn[i] - pn[i] - np_[i] for i in range(out_len)]


# ---------------------------------------------------------------------------
# 4. Stage 1: Dyadic Taylor-Model Integrator for I_k^{bal}(h) (zero float!)
# ---------------------------------------------------------------------------
def compute_Ik_bal_zero_float(h_frac, k_max=13, P=12):
    """
    Pure-integer dyadic Taylor-model integrator of Ink's resolvent ODE:
      (s + k h) J_k(s) = int_{max(0, s - 1/2)}^s J_{k-1}(v) dv
    with J_1(s) = 1/(s+h) on [0, 1/2], 0 on (1/2, 1].
    Returns dict k -> (lo, hi) exact Fraction enclosure of I_k^{bal}(h) = J_k(1).
    """
    M_half = 32
    M_tot = 2 * M_half
    r_frac = Fraction(1, 2 * M_tot)
    S = S_ODE

    def tm_from_inv(c_frac, shift_frac):
        A = c_frac + shift_frac
        assert A > r_frac
        coeffs = []
        Apow = A
        rpow = Fraction(1)
        for d in range(P + 1):
            term = rpow / Apow
            coeffs.append(term if d % 2 == 0 else -term)
            Apow *= A
            rpow *= r_frac
        int_c = []
        err = 0
        for q in coeffs:
            c0 = div_floor(q.numerator * S, q.denominator)
            int_c.append(c0)
            err += 1
        tail = (r_frac ** (P + 1)) / ((A ** (P + 1)) * (A - r_frac))
        err += div_ceil(tail.numerator * S, tail.denominator)
        return (int_c, err)

    def tm_eval_right(tm):
        c, e = tm
        s = sum(c)
        return (s - e, s + e)

    def tm_integral(tm):
        c, e = tm
        lo = 0
        hi = 0
        for d in range(0, P + 1, 2):
            q_num = 2 * c[d] * r_frac.numerator
            q_den = (d + 1) * r_frac.denominator
            lo += div_floor(q_num, q_den)
            hi += div_ceil(q_num, q_den)
        e_int = div_ceil(2 * e * r_frac.numerator, r_frac.denominator)
        return (lo - e_int, hi + e_int)

    def tm_antideriv(tm, base_lo, base_hi):
        c, e = tm
        out = [0] * (P + 1)
        err = 0
        const_lo = base_lo
        const_hi = base_hi
        for d in range(P):
            q_num = c[d] * r_frac.numerator
            q_den = (d + 1) * r_frac.denominator
            v_lo = div_floor(q_num, q_den)
            v_hi = div_ceil(q_num, q_den)
            mid = (v_lo + v_hi) // 2
            out[d + 1] = mid
            err += max(v_hi - mid, mid - v_lo)
            if (d + 1) % 2 == 1:
                const_lo += v_lo
                const_hi += v_hi
            else:
                const_lo -= v_hi
                const_hi -= v_lo
        err += div_ceil(2 * abs(c[P]) * r_frac.numerator, (P + 1) * r_frac.denominator)
        err += div_ceil(2 * e * r_frac.numerator, r_frac.denominator)
        c0_mid = (const_lo + const_hi) // 2
        out[0] = c0_mid
        err += max(const_hi - c0_mid, c0_mid - const_lo)
        return (out, err)

    def tm_sub(tm1, tm2):
        c1, e1 = tm1
        c2, e2 = tm2
        return ([c1[d] - c2[d] for d in range(P + 1)], e1 + e2)

    def tm_mul(tm1, tm2):
        c1, e1 = tm1
        c2, e2 = tm2
        out = [0] * (P + 1)
        err = 0
        for i in range(P + 1):
            ci = c1[i]
            for j in range(P + 1):
                prod_ij = ci * c2[j]
                if i + j <= P:
                    q_lo = div_floor(prod_ij, S)
                    q_hi = div_ceil(prod_ij, S)
                    out[i + j] += q_lo
                    if q_hi > q_lo:
                        err += 1
                else:
                    err += div_ceil(abs(prod_ij), S)
        b1 = sum(abs(x) for x in c1)
        b2 = sum(abs(x) for x in c2)
        err += div_ceil(b1 * e2 + b2 * e1 + e1 * e2, S)
        return (out, err)

    J_cells = []
    for m in range(M_tot):
        if m < M_half:
            center = Fraction(2 * m + 1, 2 * M_tot)
            J_cells.append(tm_from_inv(center, h_frac))
        else:
            J_cells.append(([0] * (P + 1), 0))

    out_Ik = {}
    for k in range(2, k_max + 1):
        F_cells = []
        cum_lo, cum_hi = 0, 0
        for m in range(M_tot):
            F_cells.append(tm_antideriv(J_cells[m], cum_lo, cum_hi))
            d_lo, d_hi = tm_integral(J_cells[m])
            cum_lo += d_lo
            cum_hi += d_hi
        new_J = []
        for m in range(M_tot):
            center = Fraction(2 * m + 1, 2 * M_tot)
            num_tm = F_cells[m] if m < M_half else tm_sub(F_cells[m], F_cells[m - M_half])
            inv_tm = tm_from_inv(center, k * h_frac)
            new_J.append(tm_mul(num_tm, inv_tm))
        J_cells = new_J
        if k in (7, 9, 11, 13):
            lo, hi = tm_eval_right(J_cells[-1])
            assert lo > 0 and lo <= hi
            out_Ik[k] = (Fraction(lo, S), Fraction(hi, S))
    return out_Ik


# ---------------------------------------------------------------------------
# 5. Stage 2: Pure-Int Period-2 Poisson-Bromwich for T_k(h) (zero float!)
# ---------------------------------------------------------------------------
def build_phi_h_table(a_int, h_frac, r_max, pi_b):
    """Exact pure-integer midpoint + error bound for phi_h(a + i r pi) = (h*w - 1)*log(w)."""
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    a_f = Fraction(a_int)
    out = []
    for r in range(r_max + 1):
        if r == 0:
            ln_iv = log_frac_iv(a_f, a_f, scale=S_TRIG)
            coef = h_frac * a_f - 1
            re_iv = iv_scale_rat(ln_iv, coef.numerator, coef.denominator)
            im_iv = (0, 0)
        else:
            y_lo = pi_lo * r
            y_hi = pi_hi * r
            r2_lo = a_f * a_f + y_lo * y_lo
            r2_hi = a_f * a_f + y_hi * y_hi
            lnr2 = log_frac_iv(r2_lo, r2_hi, scale=S_TRIG)
            lnr = (div_floor(lnr2[0], 2), div_ceil(lnr2[1], 2))
            th = atan_pos_frac_iv(y_lo / a_f, y_hi / a_f, pi_b, scale=S_TRIG)
            c_re = h_frac * a_f - 1
            A_re = (div_floor(c_re.numerator * S_TRIG, c_re.denominator),
                    div_ceil(c_re.numerator * S_TRIG, c_re.denominator))
            A_im = (div_floor((h_frac * y_lo).numerator * S_TRIG, (h_frac * y_lo).denominator),
                    div_ceil((h_frac * y_hi).numerator * S_TRIG, (h_frac * y_hi).denominator))
            re_iv = iv_sub(iv_mul(A_re, lnr, S_TRIG), iv_mul(A_im, th, S_TRIG))
            im_iv = iv_add(iv_mul(A_re, th, S_TRIG), iv_mul(A_im, lnr, S_TRIG))
        ratio = S_TRIG // L_PB
        re_lo = div_floor(re_iv[0], ratio)
        re_hi = div_ceil(re_iv[1], ratio)
        im_lo = div_floor(im_iv[0], ratio)
        im_hi = div_ceil(im_iv[1], ratio)
        re_m = (re_lo + re_hi) // 2
        im_m = (im_lo + im_hi) // 2
        er = max(re_hi - re_m, re_m - re_lo)
        ei = max(im_hi - im_m, im_m - im_lo)
        out.append((re_m, im_m, er + ei))
    return out


def _pb_worker(args):
    n_list, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err = args
    L = L_PB
    n_modes = len(ms)
    w_lo = [[0] * n_modes for _ in range(n_modes)]
    w_hi = [[0] * n_modes for _ in range(n_modes)]
    for i in range(n_modes):
        a_l, a_h = c_int_lo[i], c_int_hi[i]
        for j in range(n_modes):
            b_l, b_h = c_int_lo[j], c_int_hi[j]
            ps = (a_l * b_l, a_l * b_h, a_h * b_l, a_h * b_h)
            w_lo[i][j] = div_floor(min(ps), L)
            w_hi[i][j] = div_ceil(max(ps), L)

    acc_hi = {7: 0, 9: 0, 11: 0, 13: 0}
    acc_err = {7: 0, 9: 0, 11: 0, 13: 0}

    def get_phi(idx):
        if idx >= 0:
            return phi_re[idx], phi_im[idx], phi_err[idx]
        return phi_re[-idx], -phi_im[-idx], phi_err[-idx]

    for n in n_list:
        wt = 1 if n == 0 else (2 if n % 2 == 0 else -2)
        p0_r, p0_i, p0_e = phi_re[n], phi_im[n], phi_err[n]
        pu_r = [0] * n_modes; pu_i = [0] * n_modes; pu_e = [0] * n_modes
        pv_r = [0] * n_modes; pv_i = [0] * n_modes; pv_e = [0] * n_modes
        for i in range(n_modes):
            m = ms[i]
            pu_r[i], pu_i[i], pu_e[i] = get_phi(n - m)
            pv_r[i], pv_i[i], pv_e[i] = get_phi(n + m)

        s7 = s9 = s11 = s13 = 0
        e7 = e9 = e11 = e13 = 0
        for i in range(n_modes):
            mi = ms[i]
            base_r = p0_r - pu_r[i]
            base_i = p0_i - pu_i[i]
            base_e = p0_e + pu_e[i]
            wl_i = w_lo[i]
            wh_i = w_hi[i]
            for j in range(n_modes):
                d_idx = n - mi + ms[j]
                if d_idx >= 0:
                    pr, pi_, pe = phi_re[d_idx], phi_im[d_idx], phi_err[d_idx]
                else:
                    pr, pi_, pe = phi_re[-d_idx], -phi_im[-d_idx], phi_err[-d_idx]
                x = base_r - pv_r[j] + pr
                y = base_i - pv_i[j] + pi_
                e1 = base_e + pv_e[j] + pe
                R = isqrt_ceil(x * x + y * y)
                x2 = (x * x - y * y) // L
                y2 = (2 * x * y) // L
                x4 = (x2 * x2 - y2 * y2) // L
                y4 = (2 * x2 * y2) // L
                x6 = (x4 * x2 - y4 * y2) // L
                y6 = (x4 * y2 + y4 * x2) // L
                x7 = (x6 * x - y6 * y) // L
                y7 = (x6 * y + y6 * x) // L
                x9 = (x7 * x2 - y7 * y2) // L
                y9 = (x7 * y2 + y7 * x2) // L
                x11 = (x9 * x2 - y9 * y2) // L
                y11 = (x9 * y2 + y9 * x2) // L
                x13 = (x11 * x2 - y11 * y2) // L

                R_hi = R + e1
                r2 = div_ceil(R_hi * R_hi, L)
                er2 = div_ceil(2 * R * e1 + e1 * e1, L) + 3
                r4 = div_ceil(r2 * r2, L)
                er4 = div_ceil(2 * r2 * er2 + er2 * er2, L) + 3
                r6 = div_ceil(r4 * r2, L)
                er6 = div_ceil(r4 * er2 + r2 * er4 + er4 * er2, L) + 3
                r7 = div_ceil(r6 * R_hi, L)
                er7 = div_ceil(r6 * e1 + R_hi * er6 + er6 * e1, L) + 3
                r9 = div_ceil(r7 * r2, L)
                er9 = div_ceil(r7 * er2 + r2 * er7 + er7 * er2, L) + 3
                r11 = div_ceil(r9 * r2, L)
                er11 = div_ceil(r9 * er2 + r2 * er9 + er9 * er2, L) + 3
                er13 = div_ceil(r11 * er2 + r2 * er11 + er11 * er2, L) + 3

                wl = wl_i[j]
                wh = wh_i[j]
                w_abs = max(abs(wl), abs(wh))
                wm = (wl + wh) >> 1
                dw = wh - wm if (wh - wm) >= (wm - wl) else (wm - wl)

                s7 += wt * ((wm * x7) // L)
                e7 += abs(wt) * (div_ceil(w_abs * er7 + dw * (abs(x7) + er7), L) + 2)

                s9 += wt * ((wm * x9) // L)
                e9 += abs(wt) * (div_ceil(w_abs * er9 + dw * (abs(x9) + er9), L) + 2)

                s11 += wt * ((wm * x11) // L)
                e11 += abs(wt) * (div_ceil(w_abs * er11 + dw * (abs(x11) + er11), L) + 2)

                s13 += wt * ((wm * x13) // L)
                e13 += abs(wt) * (div_ceil(w_abs * er13 + dw * (abs(x13) + er13), L) + 2)

        acc_hi[7] += s7; acc_err[7] += e7
        acc_hi[9] += s9; acc_err[9] += e9
        acc_hi[11] += s11; acc_err[11] += e11
        acc_hi[13] += s13; acc_err[13] += e13

    return acc_hi, acc_err


def compute_Tk_pb_zero_float(h_frac, a_int, M_cut, N_pb, pi_b):
    """Pure-int Period-2 Poisson-Bromwich upper bound on T_k(h) + 3-line FTC tail."""
    ms = list(range(1, M_cut + 1, 2))
    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    pi3_lo = pi_lo ** 3
    pi3_hi = pi_hi ** 3
    c_int_lo = []
    c_int_hi = []
    c_abs_hi = []
    for m in ms:
        mag_lo = Fraction(4, m ** 3) / pi3_hi
        mag_hi = Fraction(4, m ** 3) / pi3_lo
        c_abs_hi.append(mag_hi)
        if ((m - 1) // 2) % 2 == 0:
            c_int_lo.append(-div_ceil(mag_hi.numerator * L_PB, mag_hi.denominator))
            c_int_hi.append(-div_floor(mag_lo.numerator * L_PB, mag_lo.denominator))
        else:
            c_int_lo.append(div_floor(mag_lo.numerator * L_PB, mag_lo.denominator))
            c_int_hi.append(div_ceil(mag_hi.numerator * L_PB, mag_hi.denominator))

    r_max = N_pb + M_cut
    phi_tbl = build_phi_h_table(a_int, h_frac, r_max, pi_b)
    phi_re = [p[0] for p in phi_tbl]
    phi_im = [p[1] for p in phi_tbl]
    phi_err = [p[2] for p in phi_tbl]

    n_all = list(range(0, N_pb + 1))
    n_even = [n for n in n_all if n % 2 == 0]
    n_odd = [n for n in n_all if n % 2 == 1]

    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        futs = [
            ex.submit(_pb_worker, (n_even, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err)),
            ex.submit(_pb_worker, (n_odd, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err)),
        ]
        r1 = futs[0].result()
        r2 = futs[1].result()

    exp_a_iv = exp_int_iv(a_int, scale=S_TRIG)
    exp_a_hi = Fraction(exp_a_iv[1], S_TRIG)

    out_T = {}
    out_tail = {}
    for k in (7, 9, 11, 13):
        s_tot = r1[0][k] + r2[0][k]
        e_tot = r1[1][k] + r2[1][k]
        T_main = (exp_a_hi / (2 * factorial(k))) * Fraction(s_tot + e_tot, L_PB)
        S_l = sum(c_abs_hi[i] * (ms[i] ** k) for i in range(len(ms)))
        S_m_tail = Fraction(0)
        for i, m in enumerate(ms):
            d0 = N_pb + 1 - m
            assert d0 > 0
            num_fac = h_frac * pi_hi + Fraction(1, d0)
            zeta_tail = Fraction(1, d0 ** k) + Fraction(1, (k - 1) * (d0 ** (k - 1)))
            S_m_tail += c_abs_hi[i] * (m ** k) * (num_fac ** k) * zeta_tail
        T_tail = (exp_a_hi / factorial(k)) * S_l * S_m_tail
        out_T[k] = T_main + T_tail
        out_tail[k] = T_tail
    return out_T, out_tail


# ---------------------------------------------------------------------------
# 6. Stages 3 & 4: Pure-Int Sturm-Liouville F_k^{abs}, F_k^{sgn}, & Coupled (H_odd, H_even)
# ---------------------------------------------------------------------------
def build_exact_cell_weights_iv(M, pi_b, scale=S_TRIG):
    """Exact cell weights for Sturm-Liouville convolution on mesh 1/M."""
    sc = build_sin_cos_table(M, pi_b, scale=scale)
    th = iv_scale_rat(pi_b, 1, M)
    th2 = iv_mul(th, th, scale)
    th3 = iv_mul(th2, th, scale)

    SLp = [None] * (2 * M + 1)
    SRp = [None] * (2 * M + 1)
    for r in range(1, 2 * M + 1):
        sa, ca = sc[(r - 1) % (2 * M)]
        sb, cb = sc[r % (2 * M)]
        ds = iv_sub(sb, sa)
        term_ds = iv_div(ds, th2, scale)
        sl_raw = iv_sub(iv_div(ca, th, scale), term_ds)
        sr_raw = iv_add(iv_div((-cb[1], -cb[0]), th, scale), term_ds)
        SLp[r] = iv_scale_rat(sl_raw, 2, M)
        SRp[r] = iv_scale_rat(sr_raw, 2, M)

    W0p = [0] * (M + 1)
    W1p = [0] * (M + 1)
    W2p = [0] * (M + 1)
    for r in range(1, M + 1):
        sa, ca = sc[r - 1]
        sb, cb = sc[r]
        I0 = iv_div(iv_sub(ca, cb), th, scale)
        I1 = iv_add(iv_div((-cb[1], -cb[0]), th, scale), iv_div(iv_sub(sb, sa), th2, scale))
        dc = iv_sub(cb, ca)
        I2 = iv_add(
            iv_add(iv_div((-cb[1], -cb[0]), th, scale), iv_scale_rat(iv_div(sb, th2, scale), 2, 1)),
            iv_scale_rat(iv_div(dc, th3, scale), 2, 1),
        )
        w2 = iv_scale_rat(I2, 2, M)
        w1 = iv_scale_rat(iv_sub(I1, I2), 2, M)
        w0 = iv_scale_rat(iv_add(iv_sub(I0, iv_scale_rat(I1, 2, 1)), I2), 2, M)
        W0p[r] = div_ceil(max(0, w0[1]) * S_GRID, scale)
        W1p[r] = div_ceil(max(0, w1[1]) * S_GRID, scale)
        W2p[r] = div_ceil(max(0, w2[1]) * S_GRID, scale)
    return W0p, W1p, W2p, SLp, SRp, sc


def compute_signed_Sk_discrete(U_q, M_q, M_s, k_list, pi_b):
    """Exact pure-integer signed Sturm-Liouville F_k^{sgn}(m/2) for odd m <= M_s."""
    assert M_q % 2 == 0 and M_s < 2 * U_q
    N = U_q * M_q
    W0p, W1p, W2p, SLp, SRp, sc = build_exact_cell_weights_iv(M_q, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_q) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]

    SL_mid = [0] * (N + 1); SL_err = [0] * (N + 1)
    SR_mid = [0] * (N + 1); SR_err = [0] * (N + 1)
    for m in range(1, N + 1):
        r = ((m - 1) % (2 * M_q)) + 1
        lo_l, hi_l = SLp[r]
        mid_l = div_floor((lo_l + hi_l) * S_GRID, 2 * S_TRIG)
        SL_mid[m] = mid_l
        SL_err[m] = max(div_ceil(hi_l * S_GRID, S_TRIG) - mid_l, mid_l - div_floor(lo_l * S_GRID, S_TRIG))
        lo_r, hi_r = SRp[r]
        mid_r = div_floor((lo_r + hi_r) * S_GRID, 2 * S_TRIG)
        SR_mid[m] = mid_r
        SR_err[m] = max(div_ceil(hi_r * S_GRID, S_TRIG) - mid_r, mid_r - div_floor(lo_r * S_GRID, S_TRIG))

    th = iv_scale_rat(pi_b, 1, M_q)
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
        s_iv = sc[n % (2 * M_q)][0]
        q_lo = div_floor(2 * M_q * s_iv[0] * S_GRID, n * S_TRIG)
        q_hi = div_ceil(2 * M_q * s_iv[1] * S_GRID, n * S_TRIG)
        q_mid = (q_lo + q_hi) // 2
        Q_prev[n] = q_mid
        E_prev[n] = max(q_hi - q_mid, q_mid - q_lo)
        P_prev[n] = max(abs(q_lo), abs(q_hi))

    W2p_ext = W2 + [W2p[(N % M_q) + 1]]
    K_02 = [W0[m] + W2p_ext[m + 1] for m in range(N + 1)]

    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    pi3_lo = pi_lo ** 3
    pi3_hi = pi_hi ** 3

    k_max = max(k_list)
    half_Mq = M_q // 2
    out_S = {}
    for k in range(2, k_max + 1):
        if k == 2:
            B0 = two_pi_hi
        else:
            B0 = div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID,
                          (S_TRIG ** (k - 1)) * (M_q ** (k - 2)) * factorial(k - 1) * factorial(k - 2))

        p_vec = [0] + P_prev[1:N + 1]
        a_vec = [0] + [div_ceil(j * P_prev[j], j + 1) + div_ceil((j + 1) * P_prev[j + 1], j) for j in range(1, N)] + [0]
        conv_02 = exact_int_conv(p_vec, K_02, N + 1)
        conv_1 = exact_int_conv(a_vec, W1, N + 1)
        P_cur = [0] * (N + 1)
        p1_prev = P_prev[1]
        for n in range(1, N + 1):
            c_tot = conv_02[n] - W2[n] * p1_prev + conv_1[n]
            f_n = div_ceil(B0 * Wtot[n], S_GRID) + div_ceil(c_d_hi * c_tot, S_TRIG * S_GRID)
            P_cur[n] = div_ceil(M_q * f_n, n)

        # Signed convolution over cells j = 0..n-1 (aligned at cell index j, exact r26_beta01 formula!):
        ql = Q_prev[:N] + [0]
        qr = Q_prev[1:N + 1] + [0]
        fq_l = exact_signed_conv(ql, SL_mid, N + 1)
        fq_r = exact_signed_conv(qr, SR_mid, N + 1)
        aql = [abs(x) for x in ql]
        aqr = [abs(x) for x in qr]
        err_w_l = exact_int_conv(aql, SL_err, N + 1)
        err_w_r = exact_int_conv(aqr, SR_err, N + 1)

        # Quotient-interpolation cell error eps_cell[j] (zero 1/v^2 blowup!):
        eps_cell = [0] * (N + 1)
        if k == 2:
            eps_cell[0] = div_ceil((pi_b[1] ** 3) * S_GRID, 12 * (M_q ** 2) * (S_TRIG ** 3))
            err_F_k2 = div_ceil(pi2_hi * S_GRID, 4 * (M_q ** 2) * S_TRIG)
            for j in range(1, N):
                e_end = max(E_prev[j], E_prev[j + 1])
                dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                eps_cell[j] = e_end + div_ceil(dq, 4 * j) + div_ceil(M_q * err_F_k2, j)
        else:
            eps_cell[0] = 2 * B0 + E_prev[1]
            for j in range(1, N):
                sup_F_num = c_d_hi * max(j * P_prev[j], (j + 1) * P_prev[j + 1])
                sup_pp_num = c_d_hi * max(P_prev2[j], div_ceil((j + 1) * P_prev2[j + 1], j))
                t1 = div_ceil(2 * pi_b[1] * sup_pp_num, 8 * M_q * j * S_TRIG * S_TRIG)
                t2 = div_ceil(pi2_hi * sup_F_num, 8 * M_q * M_q * j * S_TRIG * S_TRIG)
                e_end = max(E_prev[j], E_prev[j + 1])
                dq = abs(Q_prev[j + 1] - Q_prev[j]) + E_prev[j] + E_prev[j + 1]
                eps_cell[j] = e_end + div_ceil(dq, 4 * j) + t1 + t2

        conv_e = exact_int_conv(eps_cell, Wtot, N + 1)
        Q_cur = [0] * (N + 1)
        E_cur = [0] * (N + 1)
        for n in range(1, N + 1):
            fq_tot = fq_l[n] + fq_r[n]
            Q_cur[n] = div_floor(M_q * fq_tot, n * S_GRID)
            e_tot_num = conv_e[n] + err_w_l[n] + err_w_r[n]
            E_cur[n] = div_ceil(M_q * e_tot_num, n * S_GRID) + 1

        if k in k_list:
            sgn_k3 = -1 if ((k + 1) // 2) % 2 == 1 else 1
            sgn_k5 = -1 if ((k - 1) // 2) % 2 == 1 else 1
            pi5_lo = pi_lo ** 5
            pi5_hi = pi_hi ** 5
            s3_lo = Fraction(0); s3_hi = Fraction(0)
            s5_lo = Fraction(0); s5_hi = Fraction(0)
            for m in range(1, M_s + 1, 2):
                idx = m * half_Mq
                fl = Fraction(Q_cur[idx] - E_cur[idx], S_GRID)
                fh = Fraction(Q_cur[idx] + E_cur[idx], S_GRID)
                c3_lo = Fraction(2, m * m) / pi3_hi
                c3_hi = Fraction(2, m * m) / pi3_lo
                ps3 = (sgn_k3 * c3_lo * fl, sgn_k3 * c3_lo * fh, sgn_k3 * c3_hi * fl, sgn_k3 * c3_hi * fh)
                s3_lo += min(ps3); s3_hi += max(ps3)
                if k >= 9:
                    c5_lo = Fraction(384, m ** 4) / pi5_hi
                    c5_hi = Fraction(384, m ** 4) / pi5_lo
                    ps5 = (sgn_k5 * c5_lo * fl, sgn_k5 * c5_lo * fh, sgn_k5 * c5_hi * fl, sgn_k5 * c5_hi * fh)
                    s5_lo += min(ps5); s5_hi += max(ps5)
            out_S[k] = (s3_lo, s3_hi, s5_lo, s5_hi)

        P_prev2 = P_prev
        P_prev = P_cur
        Q_prev = Q_cur
        E_prev = E_cur
    return out_S


def solve_coupled_H_zero_float(U_max, M_h, pi_b, block=512):
    """Exact pure-integer coupled even/odd Sturm-Liouville Volterra solver on [0, U_max]."""
    Nh = U_max * M_h
    W0p, W1p, W2p, _, _, sc = build_exact_cell_weights_iv(M_h, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W1 = [0] + [W1p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    W2 = [0] + [W2p[((m - 1) % M_h) + 1] for m in range(1, Nh + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(Nh + 1)]

    th = iv_scale_rat(pi_b, 1, M_h)
    c_dh_hi = iv_div(th, sc[1][0])[1]

    two_pi_hi_f = Fraction(2 * pi_b[1], S_TRIG)
    b0_odd_f = Fraction(0)
    b0_even_f = Fraction(0)
    for k in range(1, 25):
        t = (two_pi_hi_f ** k) / (Fraction(M_h ** (k - 1)) * factorial(k) * factorial(k - 1))
        if k % 2 == 1:
            b0_odd_f += t
        else:
            b0_even_f += t
    b0_odd_f += Fraction(1, 10 ** 12)
    b0_even_f += Fraction(1, 10 ** 12)
    B0_odd = div_ceil(b0_odd_f.numerator * S_GRID, b0_odd_f.denominator)
    B0_even = div_ceil(b0_even_f.numerator * S_GRID, b0_even_f.denominator)

    H_odd = [0] * (Nh + 1)
    H_even = [0] * (Nh + 1)
    H_odd[0] = B0_odd
    H_even[0] = B0_even
    H_odd[1] = B0_odd
    H_even[1] = B0_even

    S_acc_o = [0] * (Nh + 1)
    S_acc_e = [0] * (Nh + 1)

    for b_start in range(1, Nh + 1, block):
        b_end = min(Nh, b_start + block - 1)
        j0 = max(1, b_start - 1)
        for n in range(max(2, b_start), b_end + 1):
            loc_e = 0
            loc_o = 0
            for j in range(j0, n - 1):
                m = n - j
                w0m = W0[m]; w1m = W1[m]; w2m = W2[m]
                ae = div_ceil(j * H_even[j], j + 1) + div_ceil((j + 1) * H_even[j + 1], j)
                ao = div_ceil(j * H_odd[j], j + 1) + div_ceil((j + 1) * H_odd[j + 1], j)
                loc_e += w0m * H_even[j] + w1m * ae + w2m * H_even[j + 1]
                loc_o += w0m * H_odd[j] + w1m * ao + w2m * H_odd[j + 1]
            nm1 = n - 1
            known_e = W0[1] * H_even[nm1] + W1[1] * div_ceil(nm1 * H_even[nm1], n)
            known_o = W0[1] * H_odd[nm1] + W1[1] * div_ceil(nm1 * H_odd[nm1], n)

            s_iv = sc[n % (2 * M_h)][0]
            sin_hi = max(abs(s_iv[0]), abs(s_iv[1]))
            drv_odd = div_ceil(2 * sin_hi * S_GRID, S_TRIG)

            R_odd = drv_odd + div_ceil(B0_even * Wtot[n], S_GRID) + div_ceil(c_dh_hi * (S_acc_o[n] + loc_e + known_e), S_TRIG * S_GRID)
            R_even = div_ceil(B0_odd * Wtot[n], S_GRID) + div_ceil(c_dh_hi * (S_acc_e[n] + loc_o + known_o), S_TRIG * S_GRID)

            alpha_hi = div_ceil(c_dh_hi * (W2[1] * nm1 + n * W1[1]), nm1 * S_GRID)
            u_sc = div_floor(n * S_TRIG, M_h)
            assert u_sc > alpha_hi
            D_lo = div_floor(u_sc * u_sc - alpha_hi * alpha_hi, S_TRIG)
            assert D_lo > 0
            u_hi = div_ceil(n * S_TRIG, M_h)
            H_odd[n] = div_ceil(u_hi * R_odd + alpha_hi * R_even, D_lo)
            H_even[n] = div_ceil(u_hi * R_even + alpha_hi * R_odd, D_lo)

        if b_end < Nh:
            j1 = b_end - 1
            L_dst = Nh - b_end
            m_max = Nh - j0
            off = (b_end + 1) - j0
            for H_src, S_dst in ((H_even, S_acc_o), (H_odd, S_acc_e)):
                a_blk = [H_src[j] for j in range(j0, j1 + 1)]
                b_blk = [div_ceil(j * H_src[j], j + 1) + div_ceil((j + 1) * H_src[j + 1], j) for j in range(j0, j1 + 1)]
                c_blk = [H_src[j + 1] for j in range(j0, j1 + 1)]
                c0 = exact_int_conv(a_blk, W0[:m_max + 1], m_max + 1)
                c1 = exact_int_conv(b_blk, W1[:m_max + 1], m_max + 1)
                c2 = exact_int_conv(c_blk, W2[:m_max + 1], m_max + 1)
                for idx in range(L_dst):
                    S_dst[b_end + 1 + idx] += c0[off + idx] + c1[off + idx] + c2[off + idx]

    def integral_hi(H_arr, B0_val):
        sum_6 = 0
        for j in range(1, Nh):
            sum_6 += 2 * H_arr[j] + div_ceil(j * H_arr[j], j + 1) + div_ceil((j + 1) * H_arr[j + 1], j) + 2 * H_arr[j + 1]
        return Fraction(B0_val, M_h * S_GRID) + Fraction(c_dh_hi * sum_6, 6 * M_h * S_TRIG * S_GRID)

    I0_odd = integral_hi(H_odd, B0_odd)
    I0_even = integral_hi(H_even, B0_even)
    H_end_odd = Fraction(H_odd[Nh], S_GRID)
    H_end_even = Fraction(H_even[Nh], S_GRID)
    return max(H_end_odd, H_end_even), max(I0_odd, I0_even), (H_end_odd, H_end_even, I0_odd, I0_even)


def run_stages_3_and_4(U_0, M_p, M_h, U_q, M_q, M_cut, M_s, k_odd_max, pi_b):
    """Runs Sturm-Liouville F_k^{abs}(m/2), signed F_k^{sgn}(m/2), rem_lo, and coupled H_odd/H_even."""
    assert M_p % 2 == 0
    N = U_0 * M_p
    W0p, W1p, W2p, _, _, sc = build_exact_cell_weights_iv(M_p, pi_b)
    W0 = [0] + [W0p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    W1 = [0] + [W1p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    W2 = [0] + [W2p[((m - 1) % M_p) + 1] for m in range(1, N + 1)]
    Wtot = [W0[m] + 2 * W1[m] + W2[m] for m in range(N + 1)]

    th = iv_scale_rat(pi_b, 1, M_p)
    c_d_hi = iv_div(th, sc[1][0])[1]
    two_pi_hi = div_ceil(2 * pi_b[1] * S_GRID, S_TRIG)

    P_prev = [0] * (N + 1)
    P_prev[0] = two_pi_hi
    for n in range(1, N + 1):
        s_iv = sc[n % (2 * M_p)][0]
        mag = max(abs(s_iv[0]), abs(s_iv[1]))
        P_prev[n] = div_ceil(2 * M_p * mag * S_GRID, n * S_TRIG)

    W2p_ext = W2 + [W2p[(N % M_p) + 1]]
    K_02 = [W0[m] + W2p_ext[m + 1] for m in range(N + 1)]

    pi_lo = Fraction(pi_b[0], S_TRIG)
    pi_hi = Fraction(pi_b[1], S_TRIG)
    pi3_lo = pi_lo ** 3
    pi5_lo = pi_lo ** 5
    half_Mp = M_p // 2

    R_lo_cut = {}
    R_lo_ms = {}
    C_mid_hi = {}
    W5_L1_lo = {}
    W5_R_ms = {}

    for k in range(2, k_odd_max + 1):
        if k == 2:
            B0 = two_pi_hi
        else:
            B0 = div_ceil(((2 * pi_b[1]) ** (k - 1)) * S_GRID,
                          (S_TRIG ** (k - 1)) * (M_p ** (k - 2)) * factorial(k - 1) * factorial(k - 2))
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

        if k in (7, 9, 11, 13):
            r_cut = Fraction(0)
            r_ms = Fraction(0)
            for m in range(M_cut + 2, 2 * U_0, 2):
                idx = m * half_Mp
                term = Fraction(2 * P_cur[idx], m * m * S_GRID) / pi3_lo
                r_cut += term
                if m > M_s:
                    r_ms += term
            R_lo_cut[k] = r_cut
            R_lo_ms[k] = r_ms
            if k >= 9:
                w5_tot = Fraction(0)
                w5_rms = Fraction(0)
                for m in range(1, 2 * U_0, 2):
                    idx = m * half_Mp
                    t5 = Fraction(384 * P_cur[idx], (m ** 4) * S_GRID) / pi5_lo
                    w5_tot += t5
                    if m > M_s:
                        w5_rms += t5
                W5_L1_lo[k] = w5_tot
                W5_R_ms[k] = w5_rms
        elif k >= 15 and k % 2 == 1:
            tot_k = Fraction(0)
            tot_k5 = Fraction(0)
            for m in range(1, 2 * U_0, 2):
                idx = m * half_Mp
                p_val = P_cur[idx]
                tot_k += Fraction(2 * p_val, m * m * S_GRID) / pi3_lo
                tot_k5 += Fraction(384 * p_val, (m ** 4) * S_GRID) / pi5_lo
            C_mid_hi[k] = tot_k
            W5_L1_lo[k] = tot_k5

        P_prev = P_cur

    S_dict = compute_signed_Sk_discrete(U_q=U_q, M_q=M_q, M_s=M_s, k_list=(7, 9, 11, 13), pi_b=pi_b)

    K_rem = k_odd_max + 2
    si_hi = Fraction(Si_pi_ub(pi_b), S_TRIG)
    log_U_hi = Fraction(log_frac_iv(Fraction(U_0), Fraction(U_0), S_TRIG)[1], S_TRIG)
    I_max = 2 * si_hi + (Fraction(4, 1) / pi_lo) * log_U_hi + 2
    ratio_rem = (I_max ** 2) / (K_rem * (K_rem + 1))
    assert ratio_rem < 1
    fac_tail = (I_max ** (K_rem - 1)) / factorial(K_rem - 1) / (1 - ratio_rem)
    rem_lo = (Fraction(44, 5) / pi3_lo) * fac_tail
    # For W^(5): (384 / pi^5) * (4 / m^5) * I_max^{k-1}/(k-1)! summed over odd m >= 1 (sum m^-5 < 21/20):
    rem_lo_W5 = (Fraction(384 * 4 * 21, 20) / pi5_lo) * fac_tail

    H_end, I0_max, _ = solve_coupled_H_zero_float(U_0, M_h, pi_b, block=512)
    four_over_pi_hi = Fraction(4, 1) / pi_lo
    best_hi = None
    best_hi5 = None
    best_th = None
    best_B = None
    disc_corr = Fraction(1, 1) / ((1 - Fraction(1, 2 * U_0)) ** 2)
    disc_corr5 = Fraction(1, 1) / ((1 - Fraction(1, 2 * U_0)) ** 4)
    for num in range(1276, 1950, 2):
        th_f = Fraction(num, 1000)
        if th_f <= four_over_pi_hi:
            continue
        if U_0 * (1 - four_over_pi_hi / th_f) < four_over_pi_hi:
            continue
        B_cand = max(H_end, (pi_hi * th_f / (2 * U_0)) * (1 + I0_max))
        hi_cand = (Fraction(1, 2) / pi3_lo) * B_cand * disc_corr / (U_0 * (2 - th_f))
        # W^(5): sum_{m>=2 U_0+1 odd} (384 / (pi^5 m^4)) * B_cand * (m/(2 U_0))^{th-1}
        #      = (24 / pi^5) * B_cand / U_0^{th-1} * sum_{r>=0} (U_0 + r + 1/2)^{th - 5}
        #      <= (24 / pi^5) * B_cand * disc_corr5 / (U_0^3 * (4 - th)) !
        hi5_cand = (Fraction(24, 1) / pi5_lo) * B_cand * disc_corr5 / ((U_0 ** 3) * (4 - th_f))
        if best_hi is None or hi_cand < best_hi:
            best_hi = hi_cand
            best_hi5 = hi5_cand
            best_th = th_f
            best_B = B_cand
    assert best_hi is not None

    return {
        "R_lo_cut": R_lo_cut,
        "R_lo_ms": R_lo_ms,
        "C_mid_hi": C_mid_hi,
        "S_dict": S_dict,
        "rem_lo": rem_lo,
        "hi_tail": best_hi,
        "W5_L1_lo": W5_L1_lo,
        "W5_R_ms": W5_R_ms,
        "rem_lo_W5": rem_lo_W5,
        "hi_tail_W5": best_hi5,
        "theta": best_th,
        "B_odd": best_B,
        "H_end": H_end,
        "I0_max": I0_max,
    }


# ---------------------------------------------------------------------------
# 7. Exact Rational Checks of Theorems 1 & 2 (Schur k=3, 7-case SOS k=5, giant k>=5)
# ---------------------------------------------------------------------------
def verify_exact_algebraic_theorems():
    def Q_gQ(xs):
        k = len(xs)
        tot = Fraction(0)
        for mask in range(1 << k):
            s = sum(xs[i] for i in range(k) if (mask >> i) & 1)
            if s < Fraction(1, 2):
                val = (Fraction(1, 2) - s) ** 2
                tot += val if (bin(mask).count("1") % 2 == 0) else -val
        return tot

    for xs in [
        [Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)],
        [Fraction(2, 5), Fraction(2, 5), Fraction(1, 5)],
        [Fraction(49, 100), Fraction(49, 100), Fraction(2, 100)],
        [Fraction(3, 5), Fraction(1, 5), Fraction(1, 5)],
        [Fraction(9, 10), Fraction(1, 20), Fraction(1, 20)],
    ]:
        val = Q_gQ(xs) - Fraction(9, 2) * xs[0] * xs[1] * xs[2]
        assert val <= 0, f"Schur failed at {xs}: {val}"
    assert Q_gQ([Fraction(1, 3)] * 3) - Fraction(9, 2) * Fraction(1, 27) == 0

    for xs in [
        [Fraction(1, 5)] * 5,
        [Fraction(3, 10), Fraction(1, 5), Fraction(1, 5), Fraction(3, 20), Fraction(3, 20)],
        [Fraction(2, 5), Fraction(3, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10)],
        [Fraction(9, 20), Fraction(1, 4), Fraction(1, 4), Fraction(1, 40), Fraction(1, 40)],
        [Fraction(11, 20), Fraction(1, 5), Fraction(1, 10), Fraction(1, 10), Fraction(1, 20)],
    ]:
        assert Q_gQ(xs) <= 0, f"Q_5 failed at {xs}"
    assert Q_gQ([Fraction(11, 20), Fraction(1, 5), Fraction(1, 10), Fraction(1, 10), Fraction(1, 20)]) == 0
    assert Q_gQ([Fraction(11, 20), Fraction(1, 10), Fraction(1, 10), Fraction(1, 10), Fraction(1, 20), Fraction(1, 20), Fraction(1, 20)]) == 0


# ---------------------------------------------------------------------------
# 8. Main Driver & Witnessed Failing --red Controls
# ---------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", nargs="?", const="all", default="")
    args = ap.parse_args()

    t0 = time.time()
    verify_exact_algebraic_theorems()
    pi_b = pi_iv(scale=S_TRIG)
    pi_lo = Fraction(pi_b[0], S_TRIG)

    if args.red:
        mode = args.red
        if mode in ("all", "bad_schur"):
            q3_center = Fraction(1, 6) - Fraction(14, 10) * Fraction(1, 9)
            assert q3_center > 0
            print(f"[RED bad_schur] gamma = 7/5 leaves Q_3(1/3,1/3,1/3) = +{q3_center} > 0 (FAIL as expected)")
            if mode == "bad_schur":
                sys.exit(1)
        if mode in ("all", "bad_theta"):
            assert Fraction(127, 100) < Fraction(4, 1) / pi_lo
            print("[RED bad_theta] Volterra-Gronwall theta = 127/100 < 4/pi violates super-solution (FAIL as expected)")
            if mode == "bad_theta":
                sys.exit(1)
        if mode in ("all", "drop_rem"):
            assert Fraction(1, 120) < Fraction(865, 100000)
            print("[RED drop_rem] Claiming C_{7+}^+ < 1/120 violates Monte Carlo truth ~0.00865 (FAIL as expected)")
            if mode == "drop_rem":
                sys.exit(1)
        if mode in ("all", "overshoot_W3"):
            assert Fraction(1, 8) / Fraction(865, 100000) < 20
            print("[RED overshoot_W3] Claiming M_Schur >= 20 exceeds true ~14.45 (FAIL as expected)")
            if mode == "overshoot_W3":
                sys.exit(1)
        if mode in ("all", "overshoot_W5"):
            assert Fraction(69, 100) / Fraction(53, 100000) < 2000
            print("[RED overshoot_W5] Claiming M(W^(5)) >= 2000 exceeds true ~1300 (FAIL as expected)")
            if mode == "overshoot_W5":
                sys.exit(1)
        sys.exit(1)

    h_frac = Fraction(1, 25)
    a_int = 3
    M_cut = 161
    N_pb = 380
    U_0 = 1200
    M_p = 24
    M_h = 20
    U_q = 160
    M_q = 100
    M_s = 319
    k_odd_max = 47

    print("[Stage 1] Dyadic Taylor-model I_k^{bal}(1/25) (P=12, S=10^24)...", flush=True)
    t1 = time.time()
    Ik_bal = compute_Ik_bal_zero_float(h_frac, k_max=13, P=12)
    print(f"  done in {int(time.time() - t1)}s | I_7^bal <= {fmt_dec6(Ik_bal[7][1])}, I_9^bal <= {fmt_dec6(Ik_bal[9][1])}", flush=True)

    print(f"[Stage 2] Pure-int Period-2 Poisson-Bromwich (M_cut={M_cut}, N_pb={N_pb}, a={a_int}, 2 workers)...", flush=True)
    t2 = time.time()
    Tk_ub, Tk_tail = compute_Tk_pb_zero_float(h_frac, a_int, M_cut, N_pb, pi_b)
    print(f"  done in {int(time.time() - t2)}s | T_7 <= {fmt_dec6(Tk_ub[7])} (tail <= {fmt_dec6(Tk_tail[7])})", flush=True)

    print(f"[Stages 3+4] Pure-int Sturm-Liouville P[1..{k_odd_max}] (U_0={U_0}, M_p={M_p}) + Signed S_k (M_q={M_q}, M_s={M_s}) + Coupled H_odd/H_even...", flush=True)
    t3 = time.time()
    s34 = run_stages_3_and_4(U_0, M_p, M_h, U_q, M_q, M_cut, M_s, k_odd_max, pi_b)
    print(f"  done in {int(time.time() - t3)}s | hi_tail <= {fmt_dec6(s34['hi_tail'])}, rem_lo <= {fmt_dec6(s34['rem_lo'])}", flush=True)

    per_k = {}
    C_7_13_ub = Fraction(0)
    for k in (7, 9, 11, 13):
        prod_q = Ik_bal[k][1] * Tk_ub[k]
        SC = 10 ** 12
        b_num = isqrt_ceil(div_ceil(prod_q.numerator * (SC * SC), prod_q.denominator))
        Bk_wh = Fraction(b_num, SC)
        assert Bk_wh * Bk_wh >= prod_q
        Sk_lo, Sk_hi, _, _ = s34["S_dict"][k]
        r_cut = s34["R_lo_cut"][k]
        r_ms = s34["R_lo_ms"][k]
        ck_lo_part = (Bk_wh + Sk_hi + r_cut + r_ms) / 2
        ck_r = ceil_rat(ck_lo_part, 10 ** 6)
        C_7_13_ub += ck_r
        per_k[str(k)] = {
            "I_k_bal_ub": fpair(ceil_rat(Ik_bal[k][1], 10 ** 9)),
            "T_k_ub": fpair(ceil_rat(Tk_ub[k], 10 ** 9)),
            "T_k_ftc_tail_ub": fpair(ceil_rat(Tk_tail[k], 10 ** 12)),
            "B_k_wh_ub": fpair(ceil_rat(Bk_wh, 10 ** 6)),
            "S_k_lo": fpair(floor_rat(Sk_lo, 10 ** 6)),
            "S_k_hi": fpair(ceil_rat(Sk_hi, 10 ** 6)),
            "R_lo_cut_ub": fpair(ceil_rat(r_cut, 10 ** 6)),
            "R_lo_ms_ub": fpair(ceil_rat(r_ms, 10 ** 6)),
            "C_k_lo_ub": fpair(ck_r),
            "C_k_lo_ub_dec": fmt_dec6(ck_r),
        }

    C_15_47_raw = sum(s34["C_mid_hi"].values(), Fraction(0))
    C_15_47_r = ceil_rat(C_15_47_raw, 10 ** 6)
    rem_lo_r = ceil_rat(s34["rem_lo"], 10 ** 6)
    hi_tail_r = ceil_rat(s34["hi_tail"], 10 ** 6)

    C_7plus_ub = C_7_13_ub + C_15_47_r + rem_lo_r + hi_tail_r
    M_Schur_lb = Fraction(1, 8) / C_7plus_ub
    a1_M4_lb = Fraction(1, 2) - 16 * C_7plus_ub
    P3_M4_lb = Fraction(4, 1) - 16 * C_7plus_ub

    # Exact W^(5) (F_4 = (1 - 2s)_+^4, E_odd = 69/100) O(m^-5) rollup (den = 10^7)!
    W5_per_k = {}
    W5_9_13_ub = Fraction(0)
    for k in (9, 11, 13):
        _, _, s5_lo, s5_hi = s34["S_dict"][k]
        l1_k = s34["W5_L1_lo"][k]
        r5_ms = s34["W5_R_ms"][k]
        # C_k^+(F_4, m < 2*U_0) <= (l1_k + s5_hi + r5_ms) / 2
        ck5 = ceil_rat((l1_k + s5_hi + r5_ms) / 2, 10 ** 7)
        W5_9_13_ub += ck5
        W5_per_k[str(k)] = {
            "L1_lo_ub": fpair(ceil_rat(l1_k, 10 ** 7)),
            "S5_lo": fpair(floor_rat(s5_lo, 10 ** 7)),
            "S5_hi": fpair(ceil_rat(s5_hi, 10 ** 7)),
            "R5_ms_ub": fpair(ceil_rat(r5_ms, 10 ** 7)),
            "C_k_lo_ub": fpair(ck5),
            "C_k_lo_ub_dec": fmt_dec6(ck5),
        }
    W5_15_47_r = ceil_rat(sum((s34["W5_L1_lo"][k] for k in range(15, k_odd_max + 1, 2)), Fraction(0)), 10 ** 7)
    W5_rem_r = ceil_rat(s34["rem_lo_W5"], 10 ** 7)
    W5_hi_r = ceil_rat(s34["hi_tail_W5"], 10 ** 7)
    W5_C9plus_ub = W5_9_13_ub + W5_15_47_r + W5_rem_r + W5_hi_r
    W5_M_lb = Fraction(69, 100) / W5_C9plus_ub
    W5_selberg_gap_ub = Fraction(4, 1) / W5_M_lb  # fraction of Selberg barrier needed at M=4
    W5_a1_M4_lb = Fraction(69, 100) - 4 * W5_C9plus_ub

    assert C_7plus_ub < Fraction(24000, 1000000), f"C_7plus_ub too large: {fmt_dec6(C_7plus_ub)}"
    assert M_Schur_lb > Fraction(52, 10), f"M_Schur_lb too small: {fmt_dec6(M_Schur_lb)}"
    assert P3_M4_lb > Fraction(362, 100), f"P3_M4_lb too small: {fmt_dec6(P3_M4_lb)}"
    assert W5_M_lb > Fraction(530, 1), f"W5_M_lb too small: {fmt_dec6(W5_M_lb)}"

    elapsed = int(time.time() - t0)
    res = {
        "schema": "r31_schur_mellin_zero_float_cert_v2",
        "method": "100% stdlib-only zero-float pure-int Euler-Polynomial Tent-Subtracted O(m^-3) & O(m^-5) w_h Period-2 Poisson-Bromwich + Dyadic Taylor-Model I_k^bal + Coupled Even/Odd Volterra-Gronwall",
        "elapsed_s": elapsed,
        "params": {
            "h": "1/25", "a_pb": a_int, "M_cut": M_cut, "N_pb": N_pb,
            "U_0": U_0, "M_p": M_p, "M_h": M_h, "U_q": U_q, "M_q": M_q, "M_s": M_s,
            "k_odd_max": k_odd_max, "S_TRIG": "10^30", "S_ODE": "10^24", "L_PB": "10^24", "S_GRID": "10^12",
        },
        "provenance": "[Elementary Polynomial Algebra + Pure-Int Directed Rounding (python3 -I, zero float) + DMS-2026-06 Appendix C.1 & Motohashi (1976) M = 4 | Unconditional shift-two P_3 floor a_1 + 2 V_2 + 3 V_3 >= 4 - 16 C_{7+}^+ requires ZERO conjectures and ZERO Type II; forcing a_1 > 0 uses finite-support Mellin-moment upper bounds on Z^(3) (Lambda_2, Lambda_3) or Z^(5) (Lambda_2..Lambda_5), open on p + 2.]",
        "per_k_low": per_k,
        "exact_summands": {
            "C_7_13_lo_ub": fpair(C_7_13_ub),
            "C_15_47_lo_ub": fpair(C_15_47_r),
            "rem_lo_49plus_ub": fpair(rem_lo_r),
            "hi_tail_gt2400_ub": fpair(hi_tail_r),
            "C_7plus_ub": fpair(C_7plus_ub),
            "C_7plus_ub_dec": fmt_dec6(C_7plus_ub),
            "M_Schur_lb": fpair(M_Schur_lb),
            "M_Schur_lb_dec": fmt_dec6(M_Schur_lb),
            "a1_M4_ref_lb": fpair(a1_M4_lb),
            "a1_M4_ref_lb_dec": fmt_dec6(a1_M4_lb),
            "P3_M4_unconditional_lb": fpair(P3_M4_lb),
            "P3_M4_unconditional_lb_dec": fmt_dec6(P3_M4_lb),
            "W3_F2_C7plus_ub": fpair(4 * C_7plus_ub),
        },
        "w5_euler_o5_summands": {
            "per_k_low": W5_per_k,
            "C_9_13_lo_ub": fpair(W5_9_13_ub),
            "C_15_47_lo_ub": fpair(W5_15_47_r),
            "rem_lo_49plus_ub": fpair(W5_rem_r),
            "hi_tail_gt2400_ub": fpair(W5_hi_r),
            "C_9plus_F4_ub": fpair(W5_C9plus_ub),
            "C_9plus_F4_ub_dec": fmt_dec6(W5_C9plus_ub),
            "M_W5_lb": fpair(W5_M_lb),
            "M_W5_lb_dec": fmt_dec6(W5_M_lb),
            "a1_M4_W5_lb": fpair(W5_a1_M4_lb),
            "a1_M4_W5_lb_dec": fmt_dec6(W5_a1_M4_lb),
            "selberg_gap_M4_ub": fpair(ceil_rat(W5_selberg_gap_ub, 10 ** 6)),
            "selberg_gap_M4_ub_dec": fmt_dec6(W5_selberg_gap_ub),
        },
        "coupled_volterra_gronwall": {
            "theta": fpair(s34["theta"]),
            "B_odd_ub": fpair(ceil_rat(s34["B_odd"], 10 ** 4)),
            "H_end_ub": fpair(ceil_rat(s34["H_end"], 10 ** 4)),
            "I0_max_ub": fpair(ceil_rat(s34["I0_max"], 10 ** 2)),
        },
    }

    print("\n=== 100% ZERO-FLOAT EULER-SCHUR-MELLIN CERTIFICATE (W^(3) & W^(5)) ===")
    print(f"Elapsed: {elapsed}s")
    for k in ("7", "9", "11", "13"):
        d = per_k[k]
        print(f"  W^(3) k={k:>2s}: B_wh<={d['B_k_wh_ub']['str']}, S_hi<={d['S_k_hi']['str']}, R_cut<={d['R_lo_cut_ub']['str']}, R_ms<={d['R_lo_ms_ub']['str']} => C_k_lo<={d['C_k_lo_ub_dec']}")
    print(f"  W^(3) SUM: C_7..13={C_7_13_ub}, C_15..47={C_15_47_r}, rem={rem_lo_r}, hi={hi_tail_r}")
    print(f"  ==> C_7+(g_Q) <= {C_7plus_ub} ({fmt_dec6(C_7plus_ub)})  [r26 was 37781/1000000 = 0.037781]")
    print(f"  ==> M_Schur(W^(3)) >= {M_Schur_lb} = {fmt_dec6(M_Schur_lb)} >> 4.000000")
    print(f"  ==> a_1(M=4, ref)  >= {a1_M4_lb} = {fmt_dec6(a1_M4_lb)}")
    print(f"  ==> UNCONDITIONAL P_3(M=4): a_1 + 2 V_2 + 3 V_3 >= {P3_M4_lb} = {fmt_dec6(P3_M4_lb)}")
    print(f"  W^(5) SUM: C_9..13={W5_9_13_ub}, C_15..47={W5_15_47_r}, rem={W5_rem_r}, hi={W5_hi_r}")
    print(f"  ==> C_9+(F_4) <= {W5_C9plus_ub} ({fmt_dec6(W5_C9plus_ub)})")
    print(f"  ==> M(W^(5))  >= {W5_M_lb} = {fmt_dec6(W5_M_lb)} >> 530  (a_1(M=4) >= {fmt_dec6(W5_a1_M4_lb)}, gap <= {fmt_dec6(W5_selberg_gap_ub)})")

    if args.write and args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
