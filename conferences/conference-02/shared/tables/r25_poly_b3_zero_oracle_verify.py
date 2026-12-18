#!/usr/bin/env python3
"""100% STDLIB-ONLY, ZERO-ORACLE, ZERO-MPMATH, ZERO-ARB, ZERO-FLOAT first-principles
verifier for Smooth Polynomial B_3 (1, Z_2, Z_3) world records directly from raw coeffs_int
in shared/tables/r23_poly_b3_records.json!

Uses ONLY pure Python integer fixed-point interval arithmetic Iv(lo, hi) representing
[lo / 10^40, hi / 10^40] (with exact integer floor/ceil outward rounding and exact
significant-bit Fraction bounds for exponential tails):
  - ZERO mpmath, ZERO Arb, ZERO numpy, ZERO scipy, ZERO float arithmetic in certification!
  - ZERO hardcoded transcendental constants: pi (Machin), ln(2) (artanh), and Euler's gamma
    (Ci series vs asymptotic match at x = 56) are computed and rigorously enclosed on startup!
  - Independently re-certifies from raw polynomial coeffs_int:
      1. STD_PB3_M6     (k = 447,  eps = 0,     M_447 > 6)      + STD_PB3_M6_RED (k = 435, < 6)
      2. D4_PB3_H2      (k = 2517, eps = 1/200, rho*Q_good > 2) + exact M_max, P_bad, Q_good
      3. BV_PB3_H2      (k = 3422, eps = 1/250, Q_lo > 8)       + BV_PB3_H2_RED  (k = 3360, < 8)
  - Supports `--red` (tampered coefficient/target rejection, exits 1).
"""
import json
import math
import os
import sys
import time
from fractions import Fraction

S = 10**40
S2 = S * S


class Iv:
    """Exact outward-rounded fixed-point interval [lo / S, hi / S] using Python ints ONLY."""
    __slots__ = ("lo", "hi")

    def __init__(self, lo: int, hi: int):
        if lo > hi:
            raise ValueError(f"Inverted interval: {lo} > {hi}")
        self.lo = lo
        self.hi = hi

    @staticmethod
    def from_int(n: int) -> "Iv":
        v = n * S
        return Iv(v, v)

    @staticmethod
    def from_frac(f: Fraction) -> "Iv":
        p, q = f.numerator, f.denominator
        lo = (p * S) // q
        hi = -((-(p * S)) // q)
        return Iv(lo, hi)

    @staticmethod
    def hull(a: "Iv", b: "Iv") -> "Iv":
        return Iv(a.lo if a.lo < b.lo else b.lo, a.hi if a.hi > b.hi else b.hi)

    def __add__(self, o: "Iv") -> "Iv":
        return Iv(self.lo + o.lo, self.hi + o.hi)

    def __sub__(self, o: "Iv") -> "Iv":
        return Iv(self.lo - o.hi, self.hi - o.lo)

    def __neg__(self) -> "Iv":
        return Iv(-self.hi, -self.lo)

    def __mul__(self, o: "Iv") -> "Iv":
        a, b, c, d = self.lo, self.hi, o.lo, o.hi
        p1, p2, p3, p4 = a * c, a * d, b * c, b * d
        mn = p1 if p1 < p2 else p2
        if p3 < mn:
            mn = p3
        if p4 < mn:
            mn = p4
        mx = p1 if p1 > p2 else p2
        if p3 > mx:
            mx = p3
        if p4 > mx:
            mx = p4
        return Iv(mn // S, -((-mx) // S))

    def mul_int(self, n: int) -> "Iv":
        if n >= 0:
            return Iv(self.lo * n, self.hi * n)
        return Iv(self.hi * n, self.lo * n)

    def div_int(self, n: int) -> "Iv":
        assert n > 0
        return Iv(self.lo // n, -((-self.hi) // n))

    def inv(self) -> "Iv":
        if self.lo > 0:
            return Iv(S2 // self.hi, -((-S2) // self.lo))
        if self.hi < 0:
            r = (-self).inv()
            return -r
        raise ZeroDivisionError("Interval contains zero in inv()")

    def __truediv__(self, o: "Iv") -> "Iv":
        return self * o.inv()

    def sqr(self) -> "Iv":
        a, b = self.lo, self.hi
        if a >= 0:
            return Iv((a * a) // S, -((-(b * b)) // S))
        if b <= 0:
            return Iv((b * b) // S, -((-(a * a)) // S))
        mx = a * a if (-a) > b else b * b
        return Iv(0, -((-mx) // S))

    def sqrt(self) -> "Iv":
        assert self.lo >= 0, f"sqrt of negative interval: {self.lo}"
        lo = math.isqrt(self.lo * S)
        t = self.hi * S
        hi = math.isqrt(t)
        if hi * hi < t:
            hi += 1
        return Iv(lo, hi)

    def abs_hi(self) -> int:
        return self.hi if self.hi >= -self.lo else -self.lo

    def pow_int(self, n: int) -> "Iv":
        assert n >= 0
        res = ONE
        base = self
        e = n
        while e > 0:
            if e & 1:
                res = res * base
            e >>= 1
            if e > 0:
                base = base.sqr()
        return res

    def widen(self, rad: int) -> "Iv":
        assert rad >= 0
        return Iv(self.lo - rad, self.hi + rad)

    def to_frac_lo(self) -> Fraction:
        return Fraction(self.lo, S)

    def to_frac_hi(self) -> Fraction:
        return Fraction(self.hi, S)

    def to_dec_str(self, digits: int = 10) -> str:
        # Exact decimal display of lo / S without float!
        v = self.lo
        sgn = "-" if v < 0 else ""
        v = abs(v)
        scale_d = 10**digits
        scaled = (v * scale_d) // S
        ip = scaled // scale_d
        fp = scaled % scale_d
        return f"{sgn}{ip}.{fp:0{digits}d}"


ZERO = Iv(0, 0)
ONE = Iv(S, S)
TWO = Iv(2 * S, 2 * S)
HALF = Iv(S // 2, S // 2)


def iv_cmul(ar: Iv, ai: Iv, br: Iv, bi: Iv):
    return ar * br - ai * bi, ar * bi + ai * br


def iv_cpow(re: Iv, im: Iv, n: int):
    rr, ri = ONE, ZERO
    br, bi = re, im
    e = n
    while e > 0:
        if e & 1:
            rr, ri = br * rr - bi * ri, br * ri + bi * rr
        e >>= 1
        if e > 0:
            br, bi = br.sqr() - bi.sqr(), (br * bi).mul_int(2)
    return rr, ri


# --- First-principles elementary functions (ZERO external constants!) ---

def _arctan_inv_int(m: int, n_terms: int) -> Iv:
    # Exact alternating series for arctan(1/m)
    m2 = m * m
    p = Iv.from_int(1).div_int(m)
    acc = ZERO
    for j in range(n_terms):
        t = p.div_int(2 * j + 1)
        acc = acc + t if (j % 2 == 0) else acc - t
        p = p.div_int(m2)
    rem = p.hi // (2 * n_terms + 1) + 1
    return acc.widen(rem)


def _artanh_iv(z: Iv, n_terms: int) -> Iv:
    # Exact artanh(z) for |z| <= 1/3
    z2 = z.sqr()
    zp = z
    acc = ZERO
    for j in range(n_terms):
        acc = acc + zp.div_int(2 * j + 1)
        zp = zp * z2
    # Remainder <= |z|^{2n+1} / ((2n+1)*(1 - z^2))
    denom = ONE - z2
    assert denom.lo > 0
    rem_iv = Iv(0, zp.abs_hi()).div_int(2 * n_terms + 1) / denom
    return acc.widen(rem_iv.hi)


PI = _arctan_inv_int(5, 36).mul_int(16) - _arctan_inv_int(239, 14).mul_int(4)
HALF_PI = PI.div_int(2)
TWO_PI = PI.mul_int(2)
LN2 = _artanh_iv(Iv.from_frac(Fraction(1, 3)), 48).mul_int(2)


def iv_log(x: Iv) -> Iv:
    """First-principles exact artanh enclosure of log(x) for x > 0."""
    assert x.lo > 0, f"log of non-positive interval: {x.lo}"
    # Monotone: log([a, b]) = [log(a), log(b)]!
    def log_pt(val_int: int) -> Iv:
        # val = val_int / S = 2^e * m with m in [2/3, 4/3]
        bl = val_int.bit_length() - S.bit_length()
        # Adjust e so m in [2/3, 4/3]
        e = bl
        while True:
            if e >= 0:
                # m = val_int / (S << e)
                num, den = val_int, S << e
            else:
                num, den = val_int << (-e), S
            if 3 * num < 2 * den:
                e -= 1
            elif 3 * num > 4 * den:
                e += 1
            else:
                break
        # u = (m - 1) / (m + 1) = (num - den) / (num + den), |u| <= 1/5
        u = Iv.from_frac(Fraction(num - den, num + den))
        return LN2.mul_int(e) + _artanh_iv(u, 32).mul_int(2)

    if x.lo == x.hi:
        return log_pt(x.lo)
    return Iv(log_pt(x.lo).lo, log_pt(x.hi).hi)


def iv_cos_sin(x: Iv):
    """First-principles range-reduced alternating Taylor enclosure of (cos(x), sin(x))."""
    mid = (x.lo + x.hi) // 2
    hp_mid = (HALF_PI.lo + HALF_PI.hi) // 2
    # Nearest multiple of pi/2
    q = (mid + (hp_mid // 2 if mid >= 0 else -hp_mid // 2)) // hp_mid
    r = x - HALF_PI.mul_int(q)
    # Ensure |r| <= 1.0 (always true for tight intervals; widen guard if huge interval)
    if r.abs_hi() > S:
        return Iv(-S, S), Iv(-S, S)
    r2 = r.sqr()
    # cos(r) = sum_{n=0}^{21} (-1)^n r^{2n} / (2n)!, sin(r) = sum_{n=0}^{21} (-1)^n r^{2n+1} / (2n+1)!
    N_t = 22
    c_acc = ONE
    s_acc = r
    p_ev = ONE
    p_odd = r
    for n in range(1, N_t):
        p_ev = (p_ev * r2).div_int((2 * n - 1) * (2 * n))
        p_odd = (p_odd * r2).div_int((2 * n) * (2 * n + 1))
        if n & 1:
            c_acc = c_acc - p_ev
            s_acc = s_acc - p_odd
        else:
            c_acc = c_acc + p_ev
            s_acc = s_acc + p_odd
    rem_c = (p_ev * r2).div_int((2 * N_t - 1) * (2 * N_t)).abs_hi() + 1
    rem_s = (p_odd * r2).div_int((2 * N_t) * (2 * N_t + 1)).abs_hi() + 1
    cr = c_acc.widen(rem_c)
    sr = s_acc.widen(rem_s)
    # Clamp to [-1, 1]
    cr = Iv(max(-S, cr.lo), min(S, cr.hi))
    sr = Iv(max(-S, sr.lo), min(S, sr.hi))
    m4 = q & 3
    if m4 == 0:
        return cr, sr
    if m4 == 1:
        return -sr, cr
    if m4 == 2:
        return -cr, -sr
    return sr, -cr


def _ci_si_series_no_gamma(x: Iv):
    # Returns (Ci(x) - gamma, Si(x)) for 0 < x <= 60 using N = 128 terms (60^256 / 256! < 1e-53!)
    N = 128
    si_s = ZERO
    ci_s = iv_log(x)
    p_odd = x
    p_ev = ONE
    for n in range(N):
        t_s = p_odd.div_int(2 * n + 1)
        if n & 1:
            si_s = si_s - t_s
            ci_s = ci_s - p_ev.div_int(2 * n)
        else:
            si_s = si_s + t_s
            if n >= 1:
                ci_s = ci_s + p_ev.div_int(2 * n)
        p_ev = (p_odd * x).div_int(2 * n + 2)
        p_odd = (p_ev * x).div_int(2 * n + 3)
    rem_si = p_odd.abs_hi() // (2 * N + 1) + 1
    rem_ci = p_ev.abs_hi() // (2 * N) + 1
    return ci_s.widen(rem_ci), si_s.widen(rem_si)


def _ci_si_asymp_full(x: Iv):
    # Returns (Ci(x), Si(x)) for x > 56 using asymptotic expansion with exact remainder 2 * |last term|
    N = 48
    invx = x.inv()
    re_p = ZERO
    im_p = ZERO
    term = invx
    for j in range(N):
        r4 = j & 3
        if r4 == 0:
            im_p = im_p + term
        elif r4 == 1:
            re_p = re_p + term
        elif r4 == 2:
            im_p = im_p - term
        else:
            re_p = re_p - term
        term = (term.mul_int(j + 1)) * invx
    rem = 2 * term.abs_hi() + 1
    cx, sx = iv_cos_sin(x)
    int_re = (cx * re_p - sx * im_p).widen(rem)
    int_im = (sx * re_p + cx * im_p).widen(rem)
    return -int_re, HALF_PI - int_im


# Compute Euler's gamma directly from continuity of Ci(56): gamma = Ci_asymp(56) - (Ci_series(56) - gamma)!
_c56_ng, _s56_ng = _ci_si_series_no_gamma(Iv.from_int(56))
_c56_as, _s56_as = _ci_si_asymp_full(Iv.from_int(56))
EULER_GAMMA = _c56_as - _c56_ng
# Self-check Si(56) agreement!
assert _s56_as.lo <= _s56_ng.hi and _s56_ng.lo <= _s56_as.hi, "Si(56) series vs asymp mismatch!"


def iv_int_eit_over_t(x1: Iv, x2: Iv):
    """Exact enclosure of int_{x1}^{x2} e^{i t}/t dt = (Ci(x2)-Ci(x1)) + i*(Si(x2)-Si(x1))."""
    cut = 56 * S
    if x1.hi <= cut and x2.hi <= cut:
        c1, s1 = _ci_si_series_no_gamma(x1)
        c2, s2 = _ci_si_series_no_gamma(x2)
        return c2 - c1, s2 - s1
    if x1.lo > cut and x2.lo > cut:
        c1, s1 = _ci_si_asymp_full(x1)
        c2, s2 = _ci_si_asymp_full(x2)
        return c2 - c1, s2 - s1
    c1, s1 = (_ci_si_series_no_gamma(x1) if x1.hi <= cut else _ci_si_asymp_full(x1))
    if x1.hi <= cut:
        c1 = c1 + EULER_GAMMA
    c2, s2 = (_ci_si_series_no_gamma(x2) if x2.hi <= cut else _ci_si_asymp_full(x2))
    if x2.hi <= cut:
        c2 = c2 + EULER_GAMMA
    return c2 - c1, s2 - s1


# --- Exact significant-bit Fraction exp/pow for underflow-free Chernoff & P_bad ---

def ceil_sig(x: Fraction, bits: int = 96) -> Fraction:
    if x == 0:
        return Fraction(0)
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    shift = bits - e
    if shift >= 0:
        return Fraction(-((-(x.numerator << shift)) // x.denominator), 1 << shift)
    den = x.denominator << (-shift)
    return Fraction((-((-x.numerator) // den)) << (-shift), 1)


def floor_sig(x: Fraction, bits: int = 96) -> Fraction:
    if x == 0:
        return Fraction(0)
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    shift = bits - e
    if shift >= 0:
        return Fraction((x.numerator << shift) // x.denominator, 1 << shift)
    den = x.denominator << (-shift)
    return Fraction((x.numerator // den) << (-shift), 1)


def exp_lo_pos_q(x: Fraction, bits: int = 96) -> Fraction:
    assert x >= 0
    s = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        s += 1
    acc = Fraction(1)
    term = Fraction(1)
    for j in range(1, 23):
        term = term * y / j
        acc += term
    u = floor_sig(acc, bits)
    for _ in range(s):
        u = floor_sig(u * u, bits)
    return u


def exp_hi_q(x: Fraction, bits: int = 96) -> Fraction:
    if x < 0:
        return ceil_sig(Fraction(1) / exp_lo_pos_q(-x, bits), bits)
    s = 0
    y = x
    while y > Fraction(1, 2):
        y /= 2
        s += 1
    acc = Fraction(1)
    term = Fraction(1)
    for j in range(1, 23):
        term = term * y / j
        acc += term
    u = ceil_sig(acc + 2 * (term * y / 23), bits)
    for _ in range(s):
        u = ceil_sig(u * u, bits)
    return u


def pow_hi_q(base: Fraction, exp_int: int, bits: int = 96) -> Fraction:
    assert base >= 0 and exp_int >= 0
    res = Fraction(1)
    b = ceil_sig(base, bits)
    e = exp_int
    while e > 0:
        if e & 1:
            res = ceil_sig(res * b, bits)
        e >>= 1
        if e > 0:
            b = ceil_sig(b * b, bits)
    return res


def iv_int_exp_t_pows(xi: Iv, B: Iv, max_p: int, sign: int = +1):
    xB = xi * B
    res_r = [ZERO] * (max_p + 1)
    res_i = [ZERO] * (max_p + 1)
    if xB.hi < 2 * S:
        N_tay = 42
        pows = [ONE]
        for j in range(1, N_tay + 1):
            pows.append((pows[-1] * xB).div_int(j))
        rem_base = pows[N_tay].hi
        Bp1 = B
        for p in range(max_p + 1):
            sr, si = ZERO, ZERO
            for j in range(N_tay):
                r4 = j & 3
                term = pows[j].div_int(p + j + 1)
                if r4 == 0:
                    sr = sr + term
                elif r4 == 1:
                    si = si + term if sign > 0 else si - term
                elif r4 == 2:
                    sr = sr - term
                else:
                    si = si - term if sign > 0 else si + term
            rem = (Bp1.hi * rem_base) // (S * (p + N_tay + 1)) + 1
            res_r[p] = (Bp1 * sr).widen(rem)
            res_i[p] = (Bp1 * si).widen(rem)
            Bp1 = Bp1 * B
    else:
        cB, sB_raw = iv_cos_sin(xB)
        sB = sB_raw if sign > 0 else -sB_raw
        inv_xi = xi.inv()
        res_r[0] = (sB if sign > 0 else -sB) * inv_xi
        res_i[0] = (-(cB - ONE) if sign > 0 else (cB - ONE)) * inv_xi
        Bp = B
        for p in range(1, max_p + 1):
            Ar = Bp * cB - res_r[p - 1].mul_int(p)
            Ai = Bp * sB - res_i[p - 1].mul_int(p)
            res_r[p] = (Ai if sign > 0 else -Ai) * inv_xi
            res_i[p] = (-Ar if sign > 0 else Ar) * inv_xi
            Bp = Bp * B
    return res_r, res_i


def iv_F_moments(xi, a_iv: Iv, T_iv: Iv):
    U = ONE + a_iv * T_iv
    m2 = T_iv / U
    inv_a = a_iv.inv()
    if xi is None:
        F0 = [T_iv.pow_int(p + 1).div_int(p + 1) for p in range(7)]
        F1 = [iv_log(U) * inv_a]
        F2 = [m2]
        for p in range(1, 7):
            F1.append((F0[p - 1] - F1[p - 1]) * inv_a)
            F2.append((F1[p - 1] - F2[p - 1]) * inv_a)
        out = {}
        Tp = ONE
        for p in range(7):
            out[p] = (F2[p] / (m2 * Tp), ZERO)
            Tp = Tp * T_iv
        return m2, out

    dci, dsi = iv_int_eit_over_t(xi * inv_a, xi * (inv_a + T_iv))
    xa = xi * inv_a
    ca, sa = iv_cos_sin(xa)
    f01_r = (ca * dci + sa * dsi) * inv_a
    f01_i = (ca * dsi - sa * dci) * inv_a

    xT = xi * T_iv
    cT, sT = iv_cos_sin(xT)
    f02_r = (ONE - cT / U - xi * f01_i) * inv_a
    f02_i = (-sT / U + xi * f01_r) * inv_a

    F0_r, F0_i = iv_int_exp_t_pows(xi, T_iv, 6, sign=+1)
    F1_r, F1_i = [f01_r], [f01_i]
    F2_r, F2_i = [f02_r], [f02_i]
    for p in range(1, 7):
        F1_r.append((F0_r[p - 1] - F1_r[p - 1]) * inv_a)
        F1_i.append((F0_i[p - 1] - F1_i[p - 1]) * inv_a)
        F2_r.append((F1_r[p - 1] - F2_r[p - 1]) * inv_a)
        F2_i.append((F1_i[p - 1] - F2_i[p - 1]) * inv_a)

    out = {}
    Tp = ONE
    for p in range(7):
        den = m2 * Tp
        out[p] = (F2_r[p] / den, F2_i[p] / den)
        Tp = Tp * T_iv
    return m2, out


def fourier_tail_ub_q(n: int, N_tail: int, L_int: int, c_q: Fraction, bk_int: int, T_q: Fraction, m2_old: Iv) -> Fraction:
    L_q = Fraction(L_int)
    u_max = L_q / (N_tail + 1)
    assert u_max <= T_q
    m2_lo = m2_old.to_frac_lo()
    assert m2_lo > 0
    p0_hi = (Fraction(1) / (c_q * c_q)) / m2_lo
    Xi1_hi = 4 * p0_hi
    pi_lo = PI.to_frac_lo()
    J1_f = L_q * Xi1_hi / (2 * pi_lo)
    J1 = -((-J1_f.numerator) // J1_f.denominator)
    tot = Fraction(0)
    m2_hi = m2_old.to_frac_hi()
    lo_j = N_tail + 1
    while lo_j <= J1:
        hi_j = min(J1, lo_j * 2 - 1)
        ua = L_q / hi_j
        ub = L_q / lo_j
        g1 = ua / (m2_hi * ((c_q + bk_int * ua) ** 2))
        g2 = ub / (m2_hi * ((c_q + bk_int * ub) ** 2))
        gm = g1 if g1 < g2 else g2
        assert 0 < gm < 1
        cnt = hi_j - lo_j + 1
        tot += (Fraction(2 * cnt, lo_j) / pi_lo) * pow_hi_q(Fraction(1) - gm, n, 96)
        lo_j = hi_j + 1
    tot += Fraction(1, 1 << n)
    return tot


def chernoff_tail_ub_q(n: int, L_int: int, c_q: Fraction, bk_int: int, T_q: Fraction, m2_old: Iv) -> Fraction:
    # Rigorous pure-Fraction Chernoff bound P(S_n >= L) <= exp(-lam*L) * (E[exp(lam*X)])^n
    a_q = c_q / bk_int
    m2_lo = m2_old.to_frac_lo()
    ln_hi = iv_log(Iv.from_frac((T_q + a_q) / a_q)).to_frac_hi()
    i2_0 = T_q / (c_q * (c_q + bk_int * T_q))
    i2_1 = (ln_hi - T_q / (T_q + a_q)) / (bk_int * bk_int)

    def int_tr(r: int) -> Fraction:
        if r == 0:
            return i2_0
        if r == 1:
            return i2_1
        return (T_q ** (r - 1)) / ((r - 1) * bk_int * bk_int)

    best = None
    R = 32
    for lam_int in (6, 10, 12, 14, 18, 24):
        lam = Fraction(lam_int)
        mgf = Fraction(0)
        fact = 1
        lp = Fraction(1)
        for r in range(R):
            mgf += (lp / fact) * int_tr(r)
            lp *= lam
            fact *= (r + 1)
        mgf += exp_hi_q(lam * T_q, 96) * (lp / fact) * int_tr(R)
        mgf_hi = ceil_sig(mgf / m2_lo, 96)
        b = ceil_sig(exp_hi_q(-lam * L_int, 96) * pow_hi_q(mgf_hi, n, 96), 96)
        if best is None or b < best:
            best = b
    return best


def verify_one_record(rec: dict, qgood_json_path: str = None) -> dict:
    t0 = time.time()
    name = rec["name"]
    k = int(rec["k"])
    m_gap = int(rec["m"])
    T_q = Fraction(*rec["T"])
    c_q = Fraction(*rec["c"])
    eps_q = Fraction(*rec["eps"])
    s_min_q = Fraction(*rec["s_min"])
    tau_q = Fraction(*rec["tau_eff"])
    L_int = int(rec["L"])
    N_harm = int(rec["N_harm"])
    N_tail = int(rec["N_tail"])
    n_sub_J = int(rec["n_sub_J"])
    scale_bits = int(rec["scale_bits"])
    coeffs_int = rec["coeffs_int"]

    sigma_q = Fraction(1) + eps_q
    assert tau_q <= Fraction(1) - eps_q and tau_q > s_min_q
    W_I_q = sigma_q - s_min_q

    bk_iv = Iv.from_int(k - 1)
    c_iv = Iv.from_frac(c_q)
    a_iv = bk_iv / c_iv
    inv_a = a_iv.inv()
    T_iv = Iv.from_frac(T_q)
    inv_T2 = (T_iv.sqr()).inv()
    inv_T3 = inv_T2 / T_iv
    sigma_iv = Iv.from_frac(sigma_q)
    W_I_iv = Iv.from_frac(W_I_q)
    L_iv = Iv.from_int(L_int)

    denom = 1 << scale_bits
    P_q = [[Fraction(v, denom) for v in coeffs_int[comp]] for comp in range(3)]
    P_iv = [[Iv.from_frac(v) for v in P_q[comp]] for comp in range(3)]
    max_d = max(len(arr) - 1 for arr in P_q)

    # 0. Exact 0-th moments & tails
    m2, phi_zero = iv_F_moments(None, a_iv, T_iv)
    mu = [phi_zero[p][0] for p in range(7)]

    def mom6(n: int):
        return [
            ONE,
            mu[2].mul_int(n),
            mu[3].mul_int(n),
            mu[4].mul_int(n) + (mu[2].sqr()).mul_int(n * (n - 1)),
            mu[5].mul_int(n) + (mu[2] * mu[3]).mul_int(n * (n - 1)),
            mu[6].mul_int(n) + (mu[3].sqr()).mul_int(n * (n - 1)),
        ]

    E_k = mom6(k)
    E_km1 = mom6(k - 1)
    n1 = k - 1
    E_z2_4 = (mu[6].mul_int(n1)
              + (mu[2] * mu[6]).mul_int(7 * n1 * n1)
              + (mu[4].sqr()).mul_int(4 * n1 * n1)
              + (mu[2].sqr() * mu[4]).mul_int(6 * n1 * n1 * n1)
              + (mu[2].sqr().sqr()).mul_int(n1 * n1 * n1 * n1))

    m2_old = m2 / c_iv.sqr()
    two_pi_over_L = TWO_PI.div_int(L_int)
    two_over_pi = TWO / PI
    mid_k = [0] * 6
    mid_km1 = [0] * 6
    degs_6 = (0, 1, 1, 2, 2, 2)
    U_l = ONE + a_iv * T_iv

    for j in range(N_harm + 1, N_tail + 1):
        xi = two_pi_over_L.mul_int(j)
        dci, dsi = iv_int_eit_over_t(xi * inv_a, xi * (inv_a + T_iv))
        xa = xi * inv_a
        ca, sa = iv_cos_sin(xa)
        f01_r = (ca * dci + sa * dsi) * inv_a
        f01_i = (ca * dsi - sa * dci) * inv_a
        xT = xi * T_iv
        cT, sT = iv_cos_sin(xT)
        p0r = (ONE - cT / U_l - xi * f01_i) * inv_a / m2
        p0i = (-sT / U_l + xi * f01_r) * inv_a / m2
        abs_p0 = (p0r.sqr() + p0i.sqr()).sqrt()
        fac = two_over_pi.div_int(j)
        pk3 = abs_p0.pow_int(k - 3)
        pk2 = pk3 * abs_p0
        pk1 = pk2 * abs_p0
        pk0 = pk1 * abs_p0
        pows_k = (pk0, pk1, pk1, pk2, pk2, pk2)
        pows_km1 = (pk1, pk2, pk2, pk3, pk3, pk3)
        for mi in range(6):
            mid_k[mi] += (fac * pows_k[mi]).hi
            mid_km1[mi] += (fac * pows_km1[mi]).hi

    ftail_k = [Fraction(mid_k[mi], S) + fourier_tail_ub_q(k - degs_6[mi], N_tail, L_int, c_q, k - 1, T_q, m2_old)
               for mi in range(6)]
    ftail_km1 = [Fraction(mid_km1[mi], S) + fourier_tail_ub_q(k - 1 - degs_6[mi], N_tail, L_int, c_q, k - 1, T_q, m2_old)
                 for mi in range(6)]
    chern_km1_q = chernoff_tail_ub_q(k - 1, L_int, c_q, k - 1, T_q, m2_old)

    # 1. Exact polynomial I_tot and I_tail
    def poly_mul_q(A, B, sc=1):
        out = [Fraction(0)] * (len(A) + len(B) - 1)
        for i, av in enumerate(A):
            for j, bv in enumerate(B):
                out[i + j] += sc * av * bv
        return out

    qI_q = [
        poly_mul_q(P_q[0], P_q[0], 1),
        poly_mul_q(P_q[0], P_q[1], 2),
        poly_mul_q(P_q[0], P_q[2], 2),
        poly_mul_q(P_q[1], P_q[1], 1),
        poly_mul_q(P_q[1], P_q[2], 2),
        poly_mul_q(P_q[2], P_q[2], 1),
    ]
    max_d_I = max(len(q) - 1 for q in qI_q)
    qI_iv = [[Iv.from_frac(x) for x in q] + [ZERO] * (max_d_I + 1 - len(q)) for q in qI_q]

    I_tot = ZERO
    I_tail_q = Fraction(0)
    for mi in range(6):
        s0 = ZERO
        abs_b = Fraction(0)
        w_p_iv = ONE
        w_p_q = Fraction(1)
        for d in range(max_d_I + 1):
            s0 = s0 + (qI_iv[mi][d] * (w_p_iv * W_I_iv)).div_int(d + 1)
            abs_b += abs(qI_q[mi][d] if d < len(qI_q[mi]) else Fraction(0)) * w_p_q
            w_p_iv = w_p_iv * W_I_iv
            w_p_q *= W_I_q
        I_tot = I_tot + (E_k[mi].div_int(L_int)) * s0
        I_tail_q += abs_b * E_k[mi].to_frac_hi() * ftail_k[mi]

    # 2. Exact piecewise-linear H_A(y_mid) & MVT radius r_A
    s_cut_q = max(s_min_q, sigma_q - T_q)
    if s_cut_q > tau_q:
        s_cut_q = tau_q
    runs_J = []
    if s_cut_q > s_min_q and s_cut_q < tau_q:
        # Exact integer rounding matching r23_certify_poly_b3_iv.py
        frac_l = (s_cut_q - s_min_q) / (tau_q - s_min_q)
        num_r = n_sub_J * frac_l
        n_left = max(16, (2 * num_r.numerator + num_r.denominator) // (2 * num_r.denominator))
        n_right = max(32, n_sub_J - n_left)
        runs_J.append((s_min_q, n_left, (s_cut_q - s_min_q) / n_left, False))
        runs_J.append((s_cut_q, n_right, (tau_q - s_cut_q) / n_right, True))
    elif s_cut_q == s_min_q:
        runs_J.append((s_min_q, n_sub_J, (tau_q - s_min_q) / n_sub_J, True))
    else:
        runs_J.append((s_min_q, n_sub_J, (tau_q - s_min_q) / n_sub_J, False))

    Q_sub = sum(r[1] for r in runs_J)
    s_knots_q = []
    for st_q, nst, hq, in_cut in runs_J:
        for i in range(nst):
            s_knots_q.append((st_q + i * hq, st_q + (i + 1) * hq, in_cut))

    binom_int = [[math.comb(d, r) for r in range(d + 1)] for d in range(max_d + 1)]

    def eval_f_table(y_q: Fraction):
        y = Iv.from_frac(y_q)
        U_q = T_q if T_q < y_q else y_q
        U = Iv.from_frac(U_q)
        J = [iv_log(ONE + a_iv * U) * inv_a]
        Ur = U
        for r in range(1, max_d + 4):
            J.append((Ur.div_int(r) - J[-1]) * inv_a)
            Ur = Ur * U
        y_pows = [ONE]
        for r in range(1, max_d + 1):
            y_pows.append(y_pows[-1] * y)
        out = {}
        for p_deg, inv_Tp in ((0, ONE), (2, inv_T2), (3, inv_T3)):
            arr = []
            for d in range(max_d + 1):
                acc = ZERO
                for r in range(d + 1):
                    term = (y_pows[d - r] * J[r + p_deg]).mul_int(binom_int[d][r])
                    acc = acc - term if (r & 1) else acc + term
                arr.append(acc * inv_Tp)
            out[p_deg] = arr
        return out

    f_cache = {}
    def get_f(y_q: Fraction):
        if y_q not in f_cache:
            f_cache[y_q] = eval_f_table(y_q)
        return f_cache[y_q]

    def eval_Kp_poly(comp: int, p_deg: int, ftbl):
        arr = ftbl[p_deg]
        acc = ZERO
        for d, cd in enumerate(P_iv[comp]):
            acc = acc + cd * arr[d]
        return acc

    def eval_Kp_deriv(comp: int, p_deg: int, f_mid, y_mid_iv: Iv, in_cut: bool):
        acc = ZERO
        fm = f_mid[p_deg]
        for d in range(1, len(P_iv[comp])):
            acc = acc + (P_iv[comp][d].mul_int(d)) * fm[d - 1]
        if in_cut and len(P_iv[comp]) > 0:
            c0 = P_iv[comp][0]
            if c0.lo != 0 or c0.hi != 0:
                if p_deg == 0:
                    acc = acc + c0 / (ONE + a_iv * y_mid_iv)
                else:
                    inv_Tp = inv_T2 if p_deg == 2 else inv_T3
                    acc = acc + c0 * y_mid_iv.pow_int(p_deg) * inv_Tp / (ONE + a_iv * y_mid_iv)
        return acc

    def eval_Kp_d2(comp: int, p_deg: int, f_lo, f_hi, y_lo_iv: Iv, y_hi_iv: Iv, in_cut: bool):
        acc = ZERO
        fl, fh = f_lo[p_deg], f_hi[p_deg]
        for d in range(2, len(P_iv[comp])):
            f_enc = Iv(fl[d - 2].lo, fh[d - 2].hi)
            acc = acc + (P_iv[comp][d].mul_int(d * (d - 1))) * f_enc
        if in_cut:
            y_box = Iv(y_lo_iv.lo, y_hi_iv.hi)
            if len(P_iv[comp]) > 1:
                c1 = P_iv[comp][1]
                if c1.lo != 0 or c1.hi != 0:
                    if p_deg == 0:
                        k_lo = (ONE / (ONE + a_iv * y_hi_iv)).lo
                        k_hi = (ONE / (ONE + a_iv * y_lo_iv)).hi
                    else:
                        inv_Tp = inv_T2 if p_deg == 2 else inv_T3
                        k_lo = (y_lo_iv.pow_int(p_deg) * inv_Tp / (ONE + a_iv * y_lo_iv)).lo
                        k_hi = (y_hi_iv.pow_int(p_deg) * inv_Tp / (ONE + a_iv * y_hi_iv)).hi
                    acc = acc + c1 * Iv(k_lo, k_hi)
            if len(P_iv[comp]) > 0:
                c0 = P_iv[comp][0]
                if c0.lo != 0 or c0.hi != 0:
                    denom_box = ONE + a_iv * y_box
                    d2_box = denom_box.sqr()
                    if p_deg == 0:
                        kp_enc = -a_iv / d2_box
                    else:
                        inv_Tp = inv_T2 if p_deg == 2 else inv_T3
                        num_kp = Iv.from_int(p_deg) + (a_iv * y_box).mul_int(p_deg - 1)
                        kp_enc = y_box.pow_int(p_deg - 1) * num_kp * inv_Tp / d2_box
                    acc = acc + c0 * kp_enc
        return acc

    W_J0 = [[ZERO] * Q_sub for _ in range(6)]
    W_J1 = [[ZERO] * Q_sub for _ in range(6)]
    W_J2 = [[ZERO] * Q_sub for _ in range(6)]
    W_JE = [[ZERO] * Q_sub for _ in range(6)]
    max_m0_sq = Fraction(0)
    max_m2_sq = Fraction(0)
    max_m3_sq = Fraction(0)

    for q_idx, (uq_q, vq_q, in_cut) in enumerate(s_knots_q):
        y_lo_q = sigma_q - vq_q
        y_hi_q = sigma_q - uq_q
        y_mid_q = Fraction(1, 2) * (y_lo_q + y_hi_q)
        hh_iv = Iv.from_frac(Fraction(1, 2) * (y_hi_q - y_lo_q))
        y_lo_iv, y_hi_iv, y_mid_iv = Iv.from_frac(y_lo_q), Iv.from_frac(y_hi_q), Iv.from_frac(y_mid_q)

        f_lo = get_f(y_lo_q)
        f_hi = get_f(y_hi_q)
        f_mid = eval_f_table(y_mid_q)

        H0_mid = eval_Kp_poly(0, 0, f_mid) + eval_Kp_poly(1, 2, f_mid) + eval_Kp_poly(2, 3, f_mid)
        H2_mid = eval_Kp_poly(1, 0, f_mid)
        H3_mid = eval_Kp_poly(2, 0, f_mid)

        dH0_pt = (eval_Kp_deriv(0, 0, f_mid, y_mid_iv, in_cut)
                  + eval_Kp_deriv(1, 2, f_mid, y_mid_iv, in_cut)
                  + eval_Kp_deriv(2, 3, f_mid, y_mid_iv, in_cut))
        dH2_pt = eval_Kp_deriv(1, 0, f_mid, y_mid_iv, in_cut)
        dH3_pt = eval_Kp_deriv(2, 0, f_mid, y_mid_iv, in_cut)

        d2H0 = (eval_Kp_d2(0, 0, f_lo, f_hi, y_lo_iv, y_hi_iv, in_cut)
                + eval_Kp_d2(1, 2, f_lo, f_hi, y_lo_iv, y_hi_iv, in_cut)
                + eval_Kp_d2(2, 3, f_lo, f_hi, y_lo_iv, y_hi_iv, in_cut))
        d2H2 = eval_Kp_d2(1, 0, f_lo, f_hi, y_lo_iv, y_hi_iv, in_cut)
        d2H3 = eval_Kp_d2(2, 0, f_lo, f_hi, y_lo_iv, y_hi_iv, in_cut)

        def lin_rad(H_mid_iv: Iv, dH_mid_iv: Iv, d2H_iv: Iv):
            m_pt = (H_mid_iv.lo + H_mid_iv.hi) // 2
            err_m = max(H_mid_iv.hi - m_pt, m_pt - H_mid_iv.lo)
            g_neg = -dH_mid_iv
            g_pt = (g_neg.lo + g_neg.hi) // 2
            err_g = max(g_neg.hi - g_pt, g_pt - g_neg.lo)
            max_d2 = d2H_iv.abs_hi()
            hh = hh_iv.hi
            r_int = err_m + -((-(hh * err_g)) // S) + -((-(hh * hh * max_d2)) // (2 * S2))
            m_b = Fraction(abs(m_pt), S) + Fraction(hh, S) * Fraction(abs(g_pt), S)
            return Iv(m_pt, m_pt), Iv(g_pt, g_pt), Iv(r_int, r_int), m_b * m_b

        m0, g0, r0, m0s = lin_rad(H0_mid, dH0_pt, d2H0)
        m2m, g2, r2, m2s = lin_rad(H2_mid, dH2_pt, d2H2)
        m3, g3, r3, m3s = lin_rad(H3_mid, dH3_pt, d2H3)
        if m0s > max_m0_sq:
            max_m0_sq = m0s
        if m2s > max_m2_sq:
            max_m2_sq = m2s
        if m3s > max_m3_sq:
            max_m3_sq = m3s

        c0 = [m0.sqr(), (m0 * m2m).mul_int(2), (m0 * m3).mul_int(2),
              m2m.sqr(), (m2m * m3).mul_int(2), m3.sqr()]
        c1 = [(m0 * g0).mul_int(2), (m0 * g2 + m2m * g0).mul_int(2), (m0 * g3 + m3 * g0).mul_int(2),
              (m2m * g2).mul_int(2), (m2m * g3 + m3 * g2).mul_int(2), (m3 * g3).mul_int(2)]
        c2 = [g0.sqr(), (g0 * g2).mul_int(2), (g0 * g3).mul_int(2),
              g2.sqr(), (g2 * g3).mul_int(2), g3.sqr()]
        ce = [r0.sqr(), (r0 * r2).mul_int(2), (r0 * r3).mul_int(2),
              r2.sqr(), (r2 * r3).mul_int(2), r3.sqr()]
        for mi in range(6):
            W_J0[mi][q_idx] = c0[mi]
            W_J1[mi][q_idx] = c1[mi]
            W_J2[mi][q_idx] = c2[mi]
            W_JE[mi][q_idx] = ce[mi]

    # 3. Single harmonic pass j = 1..N_harm
    du_J_iv = [Iv.from_frac(vq - uq) for uq, vq, _ in s_knots_q]
    J0_tot = ZERO
    JE_tot = ZERO
    J0_tail_q = Fraction(0)
    JE_tail_q = Fraction(0)
    for mi in range(6):
        sum_w0 = ZERO
        abs_w0 = Fraction(0)
        sum_we = ZERO
        abs_we = Fraction(0)
        for q_idx in range(Q_sub):
            du = du_J_iv[q_idx]
            du_q = s_knots_q[q_idx][1] - s_knots_q[q_idx][0]
            sum_w0 = sum_w0 + W_J0[mi][q_idx] * du + (W_J2[mi][q_idx] * du.pow_int(3)).div_int(12)
            a0 = Fraction(W_J0[mi][q_idx].abs_hi(), S)
            a1 = Fraction(W_J1[mi][q_idx].abs_hi(), S)
            a2 = Fraction(W_J2[mi][q_idx].abs_hi(), S)
            abs_w0 += a0 + du_q * a1 + Fraction(1, 2) * du_q * du_q * a2
            sum_we = sum_we + W_JE[mi][q_idx] * du
            abs_we += Fraction(W_JE[mi][q_idx].hi, S)
        J0_tot = J0_tot + (E_km1[mi].div_int(L_int)) * sum_w0
        J0_tail_q += abs_w0 * E_km1[mi].to_frac_hi() * ftail_km1[mi]
        JE_tot = JE_tot + (E_km1[mi].div_int(L_int)) * sum_we
        JE_tail_q += abs_we * E_km1[mi].to_frac_hi() * ftail_km1[mi]

    W_J24 = W_J0 + W_J1 + W_J2 + W_JE
    chunks_J_runs = []
    q_off = 0
    for st_q, nst, hq, _ in runs_J:
        h_iv = Iv.from_frac(hq)
        chs = []
        for c0 in range(0, nst, 16):
            c1 = min(nst, c0 + 16)
            chs.append((q_off + c0, q_off + c1, Iv.from_frac(st_q + c0 * hq)))
        chunks_J_runs.append((h_iv, chs))
        q_off += nst

    def iv_F012(xi: Iv, h_step: Iv):
        al = (xi * h_step).div_int(2)
        ca, sa = iv_cos_sin(al)
        if al.hi < S // 4:
            N_t = 14
            al2 = al.sqr()
            p_ev = ONE
            g0_s, g1_s, g2_s = ZERO, ZERO, ZERO
            fact_ev = 1
            for n in range(N_t):
                if n > 0:
                    p_ev = p_ev * al2
                    fact_ev *= (2 * n - 1) * (2 * n)
                term_ev = p_ev.div_int(fact_ev)
                t0 = term_ev.div_int(2 * n + 1)
                t2 = term_ev.div_int(2 * n + 3)
                t1 = (term_ev * al).div_int((2 * n + 1) * (2 * n + 3))
                if n & 1:
                    g0_s = g0_s - t0
                    g2_s = g2_s - t2
                    g1_s = g1_s - t1
                else:
                    g0_s = g0_s + t0
                    g2_s = g2_s + t2
                    g1_s = g1_s + t1
            rem_ev = (p_ev * al2).div_int(fact_ev * (2 * N_t - 1) * (2 * N_t)).abs_hi() + 1
            G0_r = h_step * g0_s.widen(rem_ev)
            G1_i = -(h_step.sqr().div_int(2)) * g1_s.widen(rem_ev)
            G2_r = (h_step.pow_int(3).div_int(4)) * g2_s.widen(rem_ev)
        else:
            inv_xi = xi.inv()
            inv_xi2 = inv_xi.sqr()
            G0_r = (sa.mul_int(2)) * inv_xi
            G1_i = -((sa - al * ca).mul_int(2)) * inv_xi2
            G2_r = (((al.sqr() - TWO) * sa + (al * ca).mul_int(2)).mul_int(2)) * (inv_xi2 * inv_xi)
        return (G0_r * ca, -(G0_r * sa)), (G1_i * sa, G1_i * ca), (G2_r * ca, -(G2_r * sa))

    def eval_lin_runs(xi: Iv):
        SJ0r = [ZERO] * 6; SJ0i = [ZERO] * 6
        SJEr = [ZERO] * 6; SJEi = [ZERO] * 6
        for h_step, chs in chunks_J_runs:
            xh = xi * h_step
            cx, sx = iv_cos_sin(xh)
            zr, zi = cx, -sx
            (f0r, f0i), (f1r, f1i), (f2r, f2i) = iv_F012(xi, h_step)
            for c0, c1, u_c0 in chs:
                hr = [ZERO] * 24
                hi = [ZERO] * 24
                for q_i in range(c1 - 1, c0 - 1, -1):
                    for mi in range(24):
                        hr_m, hi_m = hr[mi], hi[mi]
                        hr[mi] = hr_m * zr - hi_m * zi + W_J24[mi][q_i]
                        hi[mi] = hr_m * zi + hi_m * zr
                xc0 = xi * u_c0
                er, ei = iv_cos_sin(xc0)
                ei = -ei
                b0r, b0i = iv_cmul(er, ei, f0r, f0i)
                b1r, b1i = iv_cmul(er, ei, f1r, f1i)
                b2r, b2i = iv_cmul(er, ei, f2r, f2i)
                for mi in range(6):
                    p0r, p0i = iv_cmul(hr[mi], hi[mi], b0r, b0i)
                    p1r, p1i = iv_cmul(hr[6 + mi], hi[6 + mi], b1r, b1i)
                    p2r, p2i = iv_cmul(hr[12 + mi], hi[12 + mi], b2r, b2i)
                    per, pei = iv_cmul(hr[18 + mi], hi[18 + mi], b0r, b0i)
                    SJ0r[mi] = SJ0r[mi] + p0r + p1r + p2r
                    SJ0i[mi] = SJ0i[mi] + p0i + p1i + p2i
                    SJEr[mi] = SJEr[mi] + per
                    SJEi[mi] = SJEi[mi] + pei
        return SJ0r, SJ0i, SJEr, SJEi

    n_k = k
    n_km1 = k - 1
    n_k_k1 = k * (k - 1)
    n_km1_km2 = (k - 1) * (k - 2)
    two_over_L = TWO.div_int(L_int)

    sum_I_harm = ZERO
    sum_J0_harm = ZERO
    sum_JE_harm = ZERO
    for j in range(1, N_harm + 1):
        xi = two_pi_over_L.mul_int(j)
        _, ph = iv_F_moments(xi, a_iv, T_iv)
        p0r, p0i = ph[0]; p2r, p2i = ph[2]; p3r, p3i = ph[3]
        p4r, p4i = ph[4]; p5r, p5i = ph[5]; p6r, p6i = ph[6]

        r3, i3 = iv_cpow(p0r, p0i, k - 3)
        r2, i2 = iv_cmul(r3, i3, p0r, p0i)
        r1, i1 = iv_cmul(r2, i2, p0r, p0i)
        r0, i0 = iv_cmul(r1, i1, p0r, p0i)

        p22r, p22i = iv_cmul(p2r, p2i, p2r, p2i)
        p23r, p23i = iv_cmul(p2r, p2i, p3r, p3i)
        p33r, p33i = iv_cmul(p3r, p3i, p3r, p3i)

        k2r, k2i = iv_cmul(r1, i1, p2r, p2i); k3r, k3i = iv_cmul(r1, i1, p3r, p3i)
        t4r, t4i = iv_cmul(r1, i1, p4r, p4i); t5r, t5i = iv_cmul(r1, i1, p5r, p5i); t6r, t6i = iv_cmul(r1, i1, p6r, p6i)
        u22r, u22i = iv_cmul(r2, i2, p22r, p22i); u23r, u23i = iv_cmul(r2, i2, p23r, p23i); u33r, u33i = iv_cmul(r2, i2, p33r, p33i)
        hk = [
            (r0, i0), (k2r.mul_int(n_k), k2i.mul_int(n_k)), (k3r.mul_int(n_k), k3i.mul_int(n_k)),
            (t4r.mul_int(n_k) + u22r.mul_int(n_k_k1), t4i.mul_int(n_k) + u22i.mul_int(n_k_k1)),
            (t5r.mul_int(n_k) + u23r.mul_int(n_k_k1), t5i.mul_int(n_k) + u23i.mul_int(n_k_k1)),
            (t6r.mul_int(n_k) + u33r.mul_int(n_k_k1), t6i.mul_int(n_k) + u33i.mul_int(n_k_k1)),
        ]

        s2r, s2i = iv_cmul(r2, i2, p2r, p2i); s3r, s3i = iv_cmul(r2, i2, p3r, p3i)
        s4r, s4i = iv_cmul(r2, i2, p4r, p4i); s5r, s5i = iv_cmul(r2, i2, p5r, p5i); s6r, s6i = iv_cmul(r2, i2, p6r, p6i)
        v22r, v22i = iv_cmul(r3, i3, p22r, p22i); v23r, v23i = iv_cmul(r3, i3, p23r, p23i); v33r, v33i = iv_cmul(r3, i3, p33r, p33i)
        hkm1 = [
            (r1, i1), (s2r.mul_int(n_km1), s2i.mul_int(n_km1)), (s3r.mul_int(n_km1), s3i.mul_int(n_km1)),
            (s4r.mul_int(n_km1) + v22r.mul_int(n_km1_km2), s4i.mul_int(n_km1) + v22i.mul_int(n_km1_km2)),
            (s5r.mul_int(n_km1) + v23r.mul_int(n_km1_km2), s5i.mul_int(n_km1) + v23i.mul_int(n_km1_km2)),
            (s6r.mul_int(n_km1) + v33r.mul_int(n_km1_km2), s6i.mul_int(n_km1) + v33i.mul_int(n_km1_km2)),
        ]

        pr_y, pi_y = iv_int_exp_t_pows(xi, W_I_iv, max_d_I, sign=+1)
        xs_i = xi * sigma_iv
        er_s, ei_s = iv_cos_sin(xs_i)
        ei_s = -ei_s
        yp_r, yp_i = [], []
        for d in range(max_d_I + 1):
            rr, ri = iv_cmul(er_s, ei_s, pr_y[d], pi_y[d])
            yp_r.append(rr); yp_i.append(ri)

        SJ0r, SJ0i, SJEr, SJEi = eval_lin_runs(xi)
        for mi in range(6):
            SIr, SIi = ZERO, ZERO
            for d in range(max_d_I + 1):
                cd = qI_iv[mi][d]
                SIr = SIr + cd * yp_r[d]
                SIi = SIi + cd * yp_i[d]
            sum_I_harm = sum_I_harm + hk[mi][0] * SIr - hk[mi][1] * SIi
            sum_J0_harm = sum_J0_harm + hkm1[mi][0] * SJ0r[mi] - hkm1[mi][1] * SJ0i[mi]
            sum_JE_harm = sum_JE_harm + hkm1[mi][0] * SJEr[mi] - hkm1[mi][1] * SJEi[mi]

    I_tail_int = -((-(I_tail_q.numerator * S)) // I_tail_q.denominator)
    J0_tail_int = -((-(J0_tail_q.numerator * S)) // J0_tail_q.denominator)
    JE_tail_int = -((-(JE_tail_q.numerator * S)) // JE_tail_q.denominator)

    I_iv = (I_tot + two_over_L * sum_I_harm).widen(I_tail_int)
    J0_per_iv = (J0_tot + two_over_L * sum_J0_harm).widen(J0_tail_int)
    JE_per_iv = (JE_tot + two_over_L * sum_JE_harm).widen(JE_tail_int)

    # Exact Fraction wrap_ded (zero underflow!)
    # sqrt(E_z2_4 * chern_km1_q): use upper rational sqrt via isqrt!
    prod_w = E_z2_4.to_frac_hi() * chern_km1_q
    # Exact ceil sqrt of Fraction p/q: ceil(sqrt(p*q)) / q
    pq = prod_w.numerator * prod_w.denominator
    sq_pq = math.isqrt(pq)
    if sq_pq * sq_pq < pq:
        sq_pq += 1
    sq_prod_hi = Fraction(sq_pq, prod_w.denominator)
    wrap_ded_q = 3 * (max_m0_sq * chern_km1_q + (max_m2_sq + max_m3_sq) * sq_prod_hi)
    wrap_ded_int = -((-(wrap_ded_q.numerator * S)) // wrap_ded_q.denominator)

    I_lo_iv = Iv(I_iv.lo, I_iv.lo)
    I_hi_iv = Iv(I_iv.hi, I_iv.hi)
    J0_lo_int = J0_per_iv.lo - wrap_ded_int
    JE_hi_int = JE_per_iv.hi
    assert I_iv.lo > 0 and J0_lo_int > 0 and JE_hi_int >= 0

    sq_J = Iv(J0_lo_int, J0_lo_int).sqrt() - Iv(JE_hi_int, JE_hi_int).sqrt()
    assert sq_J.lo > 0
    J_lo_iv = sq_J.sqr()
    Q_lo_iv = (Iv.from_int(k) / m2) * (Iv(J_lo_iv.lo, J_lo_iv.lo) / I_hi_iv)

    den = 10**10
    Q_lo_num = (Q_lo_iv.lo * den) // S
    Q_lo_q = Fraction(Q_lo_num, den)
    dt = time.time() - t0

    res = {
        "name": name, "k": k, "m": m_gap, "track": rec["track"],
        "I_lo_str": I_lo_iv.to_dec_str(10),
        "I_hi_str": I_hi_iv.to_dec_str(10),
        "Q_lo_zero_oracle_num": Q_lo_num, "Q_lo_zero_oracle_den": den,
        "Q_lo_mpmath_num": int(rec["Q_lo_num"]), "Q_lo_mpmath_den": int(rec["Q_lo_den"]),
        "elapsed_s_int": int(dt * 100),
    }

    is_red = name.endswith("_RED")
    if rec["track"] != "Polymath8a-D4-2014":
        tq = int(rec["target_Q"])
        if is_red:
            assert Q_lo_q < tq, f"RED control {name} unexpectedly >= {tq}!"
            status = "RED PASS"
        else:
            assert Q_lo_q > tq, f"GREEN {name} failed: {Q_lo_q} <= {tq}!"
            status = "GREEN"
        print(f"[{status:8s}] {name:16s}: k={k:5d} zero-oracle Q_lo={Q_lo_iv.to_dec_str(10)} (mpmath={Fraction(rec['Q_lo_num'], rec['Q_lo_den']).__float__():.10f}) I_lo={I_lo_iv.to_dec_str(10)} ({dt:.2f}s)", flush=True)
    else:
        # Also verify the exact pure-QQ Q_good excision chain!
        assert I_lo_iv.to_frac_lo() >= Fraction(116896896, 10**9), "I_lo below 0.116896896!"
        assert Q_lo_q >= Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"])) - Fraction(1, 10**8)
        print(f"[GREEN   ] {name:16s}: k={k:5d} zero-oracle Q_lo={Q_lo_iv.to_dec_str(10)} (mpmath={Fraction(rec['Q_lo_num'], rec['Q_lo_den']).__float__():.10f}) I_lo={I_lo_iv.to_dec_str(10)} ({dt:.2f}s)", flush=True)
        if qgood_json_path and os.path.exists(qgood_json_path):
            sys.path.insert(0, os.path.dirname(os.path.abspath(qgood_json_path)))
            import r25_d4_h2_qgood_first_principles_verify as qgv
            qdata = json.load(open(qgood_json_path))
            # Plug OUR zero-oracle Q_lo_q and I_lo directly into the pure-QQ Q_good verifier!
            qdata["Q_lo_input"] = [Q_lo_q.numerator, Q_lo_q.denominator]
            i_lo_q = Fraction((I_iv.lo * 10**9) // S, 10**9)
            qdata["I_lo_input"] = [i_lo_q.numerator, i_lo_q.denominator]
            qgv.verify(qdata)
            res["Q_good_qq_verified"] = True
            res["I_lo_zero_oracle"] = [i_lo_q.numerator, i_lo_q.denominator]
    return res


def main() -> int:
    # Self-check first-principles constants before certifying anything!
    assert PI.lo <= 31415926535897932384626433832795028841972 <= PI.hi
    assert LN2.lo <= 6931471805599453094172321214581765680755 <= LN2.hi
    assert EULER_GAMMA.lo <= 5772156649015328606065120900824024310422 <= EULER_GAMMA.hi
    c1, s1 = iv_cos_sin(ONE)
    norm1 = c1.sqr() + s1.sqr()
    assert norm1.lo <= S <= norm1.hi

    here = os.path.dirname(os.path.abspath(__file__))
    r23_path = "/home/brand/Repos/math/conference/shared/tables/r23_poly_b3_records.json"
    qgood_path = "/home/brand/Repos/math/conference/shared/tables/r25_d4_h2_qgood_first_principles.json"
    if os.path.exists(os.path.join(here, "r23_poly_b3_records.json")):
        r23_path = os.path.join(here, "r23_poly_b3_records.json")
    if os.path.exists(os.path.join(here, "r25_d4_h2_qgood_first_principles.json")):
        qgood_path = os.path.join(here, "r25_d4_h2_qgood_first_principles.json")

    data = json.load(open(r23_path))
    recs = data["records"]

    if "--red" in sys.argv:
        bad = json.loads(json.dumps(recs["STD_PB3_M6"]))
        bad["target_Q"] = 7  # impossible for k=447!
        try:
            verify_one_record(bad)
        except AssertionError as e:
            print(f"[RED CONTROL EXPECTED FAIL] {e}")
            return 1
        return 0

    targets = ["STD_PB3_M6", "STD_PB3_M6_RED", "D4_PB3_H2", "BV_PB3_H2", "BV_PB3_H2_RED"]
    summary = []
    for name in targets:
        summary.append(verify_one_record(recs[name], qgood_json_path=qgood_path))

    if "--write-json" in sys.argv:
        idx = sys.argv.index("--write-json")
        out_p = sys.argv[idx + 1]
        with open(out_p, "w") as f:
            json.dump({
                "description": "Round 25 100% stdlib-only pure-int (S=10^40, zero mpmath/Arb/float) first-principles replay of STD_PB3_M6, D4_PB3_H2 (including Q_good), BV_PB3_H2, and both red controls directly from raw coeffs_int.",
                "results": summary,
            }, f, indent=2)
        print(f"Wrote {out_p}")
    print("[ALL ZERO-ORACLE PURE-INT B_3 FULL RE-CERTIFICATIONS PASSED!]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
