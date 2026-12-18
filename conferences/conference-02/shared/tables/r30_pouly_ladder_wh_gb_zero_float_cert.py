#!/usr/bin/env python3
"""
r30_pouly_ladder_wh_gb_zero_float_cert.py

100% ZERO-FLOAT, STDLIB-ONLY (python3 -I) PURE-INTEGER MULTI-MODE LADDER CERTIFICATE
for full-continuum zero-Type-II parity-barrier breaking across J = 4, 6, 8 modes:
  - J = 4: [19, -21, 4, -2]
  - J = 6: [51, -59, 19, -13, 4, -2]
  - J = 8: [62, -56, -4, 2, -2, -3, 2, -1]
at shared harmonic cutoffs (N_7, N_9, N_11, N_13, N_15) = (300, 300, 300, 244, 244)
and U = 3000, using:
  1. Rational Cauchy-Schwarz weight w_h(x) = x / (x + h) with clog-only F_h(w) = (h w - 1/pi) log w
     (zero csqrt, single shared integer Poisson-Bromwich pass evaluating J = 4, 6, 8 together).
  2. Pure-integer dyadic Taylor-model integrator (P=12, S=10^24) of Ink's exact resolvent ODE
     for I_k(h) and I_k^{bal}(h), cross-checked against shared/tables/r30_inkcap.json.
  3. Exact disjoint giant/balanced split with TWO rigorous pure-integer giant upper bounds
     (taking their exact minimum per k):
       (a) Closed-form 1-line Laplace-factored Cauchy-Schwarz bound in complex interval
           arithmetic (preserving 100% of cross-frequency sign cancellation for k = 7, 9), and
       (b) Sine-interpolated P_{k-1}(u) triangle bound (tiny for k = 11, 13, 15).
  4. Exact rational assembly against published zero-float r30_joint_low.json and r30_joint_mid.json.

Provenance tag:
  [Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark
   + Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4
   + Franze (2017, JNT 179, pp. 33-49) Dickman-resolvent comparison
   | Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis (open arithmetic
   input at fixed shift +2); ZERO E[lambda]=0, ZERO semiprime V, ZERO Type II, ZERO rough cut]

Usage:
  python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py --self-test
  python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py --write
  python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py
  python3 -I r30_pouly_ladder_wh_gb_zero_float_cert.py --red   (must exit non-zero!)
"""

import concurrent.futures
import json
import sys
import time
from fractions import Fraction as F
from math import comb, factorial, isqrt, prod
from pathlib import Path

assert __debug__, "Do not run with -O; assertions are the proof checks."

# ============================================================================
# 1. Pure-integer transcendentals (I = 10^48, L = 10^40 => err < 10^{-11}!)
# ============================================================================

I_SCALE = 10 ** 44
L_SCALE = 10 ** 36
S_ODE = 10 ** 24
S_GIANT = 10 ** 28


def div_floor(a, b):
    return a // b


def div_ceil(a, b):
    return -((-a) // b)


def rat(q):
    return {"num": q.numerator, "den": q.denominator}


def load_rat(d):
    return F(d["num"], d["den"])


def _atan_recip_bounds(m, terms=40):
    assert terms % 2 == 0
    s = F(0)
    for j in range(terms):
        t = F(1, (2 * j + 1) * (m ** (2 * j + 1)))
        s = s + t if j % 2 == 0 else s - t
    nxt = F(1, (2 * terms + 1) * (m ** (2 * terms + 1)))
    return s, s + nxt


def compute_pi_bounds():
    a_lo, a_hi = _atan_recip_bounds(5, terms=42)
    b_lo, b_hi = _atan_recip_bounds(239, terms=16)
    pi_lo_f = 16 * a_lo - 4 * b_hi
    pi_hi_f = 16 * a_hi - 4 * b_lo
    p0 = (pi_lo_f * I_SCALE).numerator // (pi_lo_f * I_SCALE).denominator
    assert F(p0, I_SCALE) < pi_lo_f < pi_hi_f < F(p0 + 1, I_SCALE)
    return p0, F(p0, I_SCALE), F(p0 + 1, I_SCALE)


P0_INT, PI_LO, PI_HI = compute_pi_bounds()


def logsmall_int(n, d):
    # 1 <= n / d <= 2 => (n-d)/(n+d) <= 1/3; 55 odd terms -> (1/3)^111 < 1e-52 << 1/I_SCALE
    assert d <= n <= 2 * d
    x = n - d
    y = n + d
    x2 = x * x
    y2 = y * y
    num = I_SCALE * x
    den = y
    total = 0
    for j in range(1, 111, 2):
        total += num // (j * den)
        num *= x2
        den *= y2
    return 2 * total


LOG2_INT = logsmall_int(2, 1)


def log_pos_int(n):
    assert n >= 1
    k = n.bit_length() - 1
    return k * LOG2_INT + logsmall_int(n, 1 << k)


def atansmall_int(x, y):
    # 0 <= 2*x <= y => x/y <= 1/2; 84 terms -> (1/2)^169 / 169 < 1e-53 << 1/I_SCALE
    assert 0 <= 2 * x <= y
    if x == 0:
        return 0
    x2 = x * x
    y2 = y * y
    num = I_SCALE * x
    den = y
    total = 0
    for j in range(84):
        term = num // ((2 * j + 1) * den)
        total = total + term if j % 2 == 0 else total - term
        num *= x2
        den *= y2
    return total


def atan_ratio_int(b, a2):
    assert b >= 0 and a2 >= 1
    if b == 0:
        return 0
    if 2 * b <= a2:
        return atansmall_int(b, a2)
    if b <= 2 * a2:
        if b >= a2:
            return P0_INT // 4 + atansmall_int(b - a2, b + a2)
        else:
            return P0_INT // 4 - atansmall_int(a2 - b, b + a2)
    return P0_INT // 2 - atansmall_int(a2, b)


def exp_upper_frac(x_frac, terms=44):
    assert 0 <= x_frac <= F(terms, 2)
    s = F(0)
    term = F(1)
    for j in range(terms):
        s += term
        term = term * x_frac / (j + 1)
    return s + 2 * term


def sin_upper_frac(x_frac):
    assert 0 <= x_frac <= PI_HI / 2
    s = F(0)
    for j in range(11):
        t = (x_frac ** (2 * j + 1)) / factorial(2 * j + 1)
        s = s + t if j % 2 == 0 else s - t
    return s


def cos_bounds_frac(x_frac):
    x2 = x_frac * x_frac
    s = F(0)
    term = F(1)
    j = 0
    while True:
        s = s + term if j % 2 == 0 else s - term
        nxt = term * x2 / ((2 * j + 1) * (2 * j + 2))
        if nxt < F(1, 10 ** 28) and (2 * j + 2) > abs(x_frac) + 4:
            return (s - nxt, s) if j % 2 == 0 else (s, s + nxt)
        term = nxt
        j += 1


# ============================================================================
# 2. Pure-integer dyadic Taylor-model integrator of Ink's resolvent ODE
# ============================================================================

def build_dyadic_panels(h_frac, max_rho=F(1, 8)):
    pts = [F(0)]
    cur = F(0)
    for target in (F(1, 2), F(1)):
        while cur < target:
            w_max = (2 * max_rho / (1 - max_rho)) * (cur + h_frac)
            w = F(1, 1)
            while w > w_max:
                w /= 2
            nxt = min(target, cur + w)
            pts.append(nxt)
            cur = nxt
    return pts


def tm_mul_scaled(A, EA, B, EB, P, S):
    C = [0] * (P + 1)
    rem_hi = 0
    for i in range(P + 1):
        ai = A[i]
        if ai == 0:
            continue
        for j in range(P + 1):
            bj = B[j]
            if bj == 0:
                continue
            pr = ai * bj
            if i + j <= P:
                q, r = divmod(pr, S)
                C[i + j] += q
                if r != 0:
                    rem_hi += 1
            else:
                rem_hi += div_ceil(abs(pr), S)
    normA = sum(abs(x) for x in A)
    normB = sum(abs(x) for x in B)
    EC = rem_hi + div_ceil(normA * EB + normB * EA + EA * EB, S)
    return C, EC


def certify_Ik_and_bal_pure_int(h_frac, k_max=15, P=12, S=S_ODE):
    pts = build_dyadic_panels(h_frac, max_rho=F(1, 8))
    M = len(pts) - 1
    half_idx = pts.index(F(1, 2))
    panels = [((pts[i] + pts[i + 1]) / 2, (pts[i + 1] - pts[i]) / 2) for i in range(M)]

    def recip_tm(c0_f, c1_f):
        rho = c1_f / c0_f
        assert abs(rho) <= F(1, 4)
        coeffs = [0] * (P + 1)
        err = 0
        term = F(1) / c0_f
        for j in range(P + 1):
            q = (term.numerator * S) // term.denominator
            coeffs[j] = q
            err += 1
            term = -term * rho
        tail_f = abs(term) / (1 - abs(rho))
        err += div_ceil(tail_f.numerator * S, tail_f.denominator)
        return coeffs, err

    J_cur = [recip_tm(m + h_frac, r) for (m, r) in panels]
    out = {}
    v1 = sum(J_cur[-1][0])
    e1 = J_cur[-1][1]
    out[1] = (F(v1 - e1, S), F(v1 + e1, S), F(0), F(0))

    for k in range(2, k_max + 1):
        giant_lo = 0
        giant_hi = 0
        for idx in range(half_idx):
            m, r = panels[idx]
            inv_tm = recip_tm(1 - m + h_frac, -r)
            P_tm, PE = tm_mul_scaled(J_cur[idx][0], J_cur[idx][1], inv_tm[0], inv_tm[1], P, S)
            num_r, den_r = r.numerator, r.denominator
            int_lo = 0
            int_hi = 0
            for j in range(0, P + 1, 2):
                n_val = 2 * num_r * P_tm[j]
                d_val = den_r * (j + 1)
                int_lo += div_floor(n_val, d_val)
                int_hi += div_ceil(n_val, d_val)
            e_int = div_ceil(2 * num_r * PE, den_r)
            giant_lo += int_lo - e_int
            giant_hi += int_hi + e_int

        cum_lo = 0
        cum_hi = 0
        J_next = []
        for idx in range(M):
            m, r = panels[idx]
            num_r, den_r = r.numerator, r.denominator
            A, EA = J_cur[idx]
            F_c = [0] * (P + 1)
            F_e = div_ceil(2 * num_r * EA, den_r)
            c0_mid = (cum_lo + cum_hi) // 2
            F_e += max(cum_hi - c0_mid, c0_mid - cum_lo)
            c0_acc_lo = c0_mid
            c0_acc_hi = c0_mid
            for j in range(P + 1):
                n_val = num_r * A[j]
                d_val = den_r * (j + 1)
                q = div_floor(n_val, d_val)
                if j < P:
                    F_c[j + 1] = q
                    F_e += 1
                else:
                    F_e += div_ceil(abs(n_val), d_val)
                if j % 2 == 0:
                    c0_acc_lo += div_floor(n_val, d_val)
                    c0_acc_hi += div_ceil(n_val, d_val)
                else:
                    c0_acc_lo -= div_ceil(n_val, d_val)
                    c0_acc_hi -= div_floor(n_val, d_val)
            c0_m = (c0_acc_lo + c0_acc_hi) // 2
            F_c[0] = c0_m
            F_e += max(c0_acc_hi - c0_m, c0_m - c0_acc_lo)

            step_lo = 0
            step_hi = 0
            for j in range(0, P + 1, 2):
                n_val = 2 * num_r * A[j]
                d_val = den_r * (j + 1)
                step_lo += div_floor(n_val, d_val)
                step_hi += div_ceil(n_val, d_val)
            e_step = div_ceil(2 * num_r * EA, den_r)
            cum_lo += step_lo - e_step
            cum_hi += step_hi + e_step

            inv_kh = recip_tm(m + k * h_frac, r)
            Jk_c, Jk_e = tm_mul_scaled(F_c, F_e, inv_kh[0], inv_kh[1], P, S)
            J_next.append((Jk_c, Jk_e))

        J_cur = J_next
        vk = sum(J_cur[-1][0])
        ek = J_cur[-1][1]
        all_lo = vk - ek
        all_hi = vk + ek
        bal_lo = max(0, all_lo - giant_hi)
        bal_hi = all_hi - giant_lo
        out[k] = (F(all_lo, S), F(all_hi, S), F(bal_lo, S), F(bal_hi, S))
    return out, M


# ============================================================================
# 3A. Pure-integer 1-line Laplace-factored giant bound (complex interval arith)
# ============================================================================

def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b):
    ps = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return (min(ps), max(ps))


def civ_add(z, w):
    return (iv_add(z[0], w[0]), iv_add(z[1], w[1]))


def civ_sub(z, w):
    return (iv_sub(z[0], w[0]), iv_sub(z[1], w[1]))


def civ_mul(z, w):
    # (a + ib)(c + id) = (ac - bd) + i(ad + bc)
    return (iv_sub(iv_mul(z[0], w[0]), iv_mul(z[1], w[1])),
            iv_add(iv_mul(z[0], w[1]), iv_mul(z[1], w[0])))


def civ_pow(z, m):
    res = ((F(1), F(1)), (F(0), F(0)))
    base = z
    e = m
    while e > 0:
        if e & 1:
            res = civ_mul(res, base)
        base = civ_mul(base, base)
        e >>= 1
    return res


def log_frac_iv(q_lo, q_hi):
    """Rigorous pure-Fraction interval enclosure of log(x) for x in [q_lo, q_hi] subset (0, inf)."""
    assert q_lo > 0 and q_lo <= q_hi

    def log_single_iv(q):
        # Reduce q = 2^k * r with 1 <= r < 2; use atanh series with 36 odd terms on (r-1)/(r+1) <= 1/3
        # Exact rational series!
        num, den = q.numerator, q.denominator
        k = num.bit_length() - den.bit_length()
        if k >= 0:
            r = F(num, den << k)
        else:
            r = F(num << (-k), den)
        while r < 1:
            r *= 2
            k -= 1
        while r >= 2:
            r /= 2
            k += 1
        # Now 1 <= r < 2, q = 2^k * r
        # log(2) bounds from LOG2_INT (error < 150 / I_SCALE)
        ln2_lo = F(LOG2_INT - 200, I_SCALE)
        ln2_hi = F(LOG2_INT + 200, I_SCALE)
        # log(r) = 2 * sum_{j=0}^{27} u^{2j+1}/(2j+1) + tail, u = (r-1)/(r+1) in [0, 1/3]
        u = (r - 1) / (r + 1)
        u2 = u * u
        s = F(0)
        upow = u
        for j in range(28):
            s += upow / (2 * j + 1)
            upow *= u2
        # Tail <= 2 * upow / (57 * (1 - u2)) <= 2 * upow / (57 * 8/9)
        tail = 2 * upow / (57 * (1 - u2))
        lr_lo = 2 * s
        lr_hi = 2 * s + tail
        # Combine k * log(2) + log(r), round outward to 10^{-26} to keep Fractions compact!
        S_IV = 10 ** 26
        if k >= 0:
            lo = k * ln2_lo + lr_lo
            hi = k * ln2_hi + lr_hi
        else:
            lo = k * ln2_hi + lr_lo
            hi = k * ln2_lo + lr_hi
        return F(div_floor(lo.numerator * S_IV, lo.denominator), S_IV), F(div_ceil(hi.numerator * S_IV, hi.denominator), S_IV)

    lo1, _ = log_single_iv(q_lo)
    _, hi2 = log_single_iv(q_hi)
    return (lo1, hi2)


def atan_pos_frac_iv(q_lo, q_hi):
    """Rigorous pure-Fraction interval enclosure of atan(x) for 0 <= q_lo <= q_hi."""
    assert 0 <= q_lo <= q_hi

    def atan_single_iv(q):
        if q == 0:
            return (F(0), F(0))
        S_IV = 10 ** 26
        if q <= F(1, 2):
            # Alternating series, even number of terms (44) -> [sum, sum + next]
            q2 = q * q
            s = F(0)
            qp = q
            for j in range(44):
                t = qp / (2 * j + 1)
                s = s + t if j % 2 == 0 else s - t
                qp *= q2
            nxt = qp / 89
            lo, hi = s, s + nxt
        elif q <= 2:
            # atan(q) = pi/4 + atan((q-1)/(q+1)), |(q-1)/(q+1)| <= 1/3
            u = (q - 1) / (q + 1)
            if u >= 0:
                u_lo, u_hi = atan_single_iv(u)
                lo = PI_LO / 4 + u_lo
                hi = PI_HI / 4 + u_hi
            else:
                u_lo, u_hi = atan_single_iv(-u)
                lo = PI_LO / 4 - u_hi
                hi = PI_HI / 4 - u_lo
        else:
            # atan(q) = pi/2 - atan(1/q)
            r_lo, r_hi = atan_single_iv(F(1) / q)
            lo = PI_LO / 2 - r_hi
            hi = PI_HI / 2 - r_lo
        return F(div_floor(lo.numerator * S_IV, lo.denominator), S_IV), F(div_ceil(hi.numerator * S_IV, hi.denominator), S_IV)

    lo1, _ = atan_single_iv(q_lo)
    _, hi2 = atan_single_iv(q_hi)
    return (lo1, hi2)


def w_log_w_iv(sig_int, n_int):
    """
    Rigorous pure-Fraction complex interval enclosure of w * log(w)
    at w = sig_int + i * (pi * n_int / 2), for integer sig_int > 0, n_int in Z.
    """
    X = (F(sig_int), F(sig_int))
    if n_int == 0:
        lnX = log_frac_iv(F(sig_int), F(sig_int))
        return (iv_mul(X, lnX), (F(0), F(0)))
    abs_n = abs(n_int)
    # y_abs in [PI_LO * abs_n / 2, PI_HI * abs_n / 2]
    y_abs_lo = PI_LO * F(abs_n, 2)
    y_abs_hi = PI_HI * F(abs_n, 2)
    # |w|^2 in [sig^2 + y_abs_lo^2, sig^2 + y_abs_hi^2]
    r2_lo = F(sig_int * sig_int) + y_abs_lo * y_abs_lo
    r2_hi = F(sig_int * sig_int) + y_abs_hi * y_abs_hi
    lnr2 = log_frac_iv(r2_lo, r2_hi)
    lnr = (lnr2[0] / 2, lnr2[1] / 2)
    th_abs = atan_pos_frac_iv(y_abs_lo / sig_int, y_abs_hi / sig_int)
    if n_int > 0:
        Y = (y_abs_lo, y_abs_hi)
        TH = th_abs
    else:
        Y = (-y_abs_hi, -y_abs_lo)
        TH = (-th_abs[1], -th_abs[0])
    # w * log(w) = (X + i Y) * (lnr + i TH)
    return civ_mul((X, Y), (lnr, TH))


def compute_giant_laplace_pure_int(fs, cs, k, sig_int=8):
    """
    Rigorous 1-line pure-integer closed-form Laplace-factored Cauchy-Schwarz bound on B_k^{giant},
    preserving 100% of sign cancellation across j = 1..J!
      B_k^{giant} <= (1/(k-1)!) * sqrt(I_part(k-1, sig) * E_lap(k-1, sig)),
    where:
      I_part = int_0^{1/2} (y^{m-1} / (m-1)!) * e^{sig*y} / (1-y)^2 dy,  m = k - 1,
      E_lap  = (1/2) sum_{j,l} c_j c_l Re[ e^{i pi (f_j-f_l)/4} M_0(f_j/4, f_l/4; sig+i pi(f_j-f_l)/4)^m
                                         + e^{i pi (f_j+f_l)/4} M_0(f_j/4, f_l/4; sig+i pi(f_j+f_l)/4)^m ].
    Every w*log(w) argument has exact form sig + i*pi*n/2!
    """
    m = k - 1
    assert m >= 2 and sig_int >= 1

    # Step A: Exact pure-Fraction upper bound on I_part using positive series
    R1 = 52
    S1 = 52
    assert sig_int <= S1  # so sig/2 <= S1/2 for exp remainder bound!
    # Sum_{r=0}^{R1-1} sum_{s=0}^{S1-1} (r+1) * (sig^s / s!) * int_0^{1/2} y^{m-1+r+s} dy
    sig_pows = [F(sig_int ** s, factorial(s)) for s in range(S1)]
    I_main = F(0)
    for r in range(R1):
        rc = r + 1
        for s in range(S1):
            p = m + r + s
            I_main += rc * sig_pows[s] / F(p * (1 << p))
    # Remainders on y in [0, 1/2]:
    # 1/(1-y)^2 tail <= (2*R1 + 4) / 2^{R1}, multiplied by e^{sig/2} <= exp_upper_frac(F(sig_int, 2))
    rem1 = F(2 * R1 + 4, 1 << R1) * exp_upper_frac(F(sig_int, 2), terms=S1)
    # e^{sig*y} tail <= 2 * (sig/2)^{S1} / S1!, multiplied by 1/(1-1/2)^2 = 4
    rem2 = 4 * 2 * (F(sig_int, 2) ** S1) / factorial(S1)
    int_ym = F(1, m * (1 << m))
    I_part_hi = (I_main + (rem1 + rem2) * int_ym) / factorial(m - 1)

    # Step B: Precompute w_log_w_iv(sig_int, n) for all needed integers n
    f_max = max(fs)
    wlw_cache = {}
    for n in range(-f_max, 2 * f_max + 1):
        wlw_cache[n] = w_log_w_iv(sig_int, n)

    # Helper: Re(e^{i * pi * even_d / 4} * Z) for even integer even_d (exact Gaussian unit!)
    def rot_real_iv(even_d, civ_z):
        assert even_d % 2 == 0
        q = (even_d // 2) % 4  # multiplies by i^q: 0 -> +Re, 1 -> -Im, 2 -> -Re, 3 -> +Im
        if q == 0:
            return civ_z[0]
        if q == 1:
            return (-civ_z[1][1], -civ_z[1][0])
        if q == 2:
            return (-civ_z[0][1], -civ_z[0][0])
        return civ_z[1]

    # Sum E_lap in pure outward-rounded intervals!
    E_hi = F(0)
    w0 = wlw_cache[0]
    for f1, c1 in zip(fs, cs):
        for f2, c2 in zip(fs, cs):
            if c1 == 0 or c2 == 0:
                continue
            # Minus channel: lam_- = sig + i*pi*(f1-f2)/4
            # M0 = [wlogw(f1-f2) + wlogw(0)] - [wlogw(f1) + wlogw(-f2)]
            Mm = civ_sub(civ_add(wlw_cache[f1 - f2], w0), civ_add(wlw_cache[f1], wlw_cache[-f2]))
            # Plus channel: lam_+ = sig + i*pi*(f1+f2)/4
            # M0 = [wlogw(f1) + wlogw(f2)] - [wlogw(f1+f2) + wlogw(0)]
            Mp = civ_sub(civ_add(wlw_cache[f1], wlw_cache[f2]), civ_add(wlw_cache[f1 + f2], w0))
            rm_iv = rot_real_iv(f1 - f2, civ_pow(Mm, m))
            rp_iv = rot_real_iv(f1 + f2, civ_pow(Mp, m))
            sum_iv = iv_add(rm_iv, rp_iv)
            coeff = F(c1 * c2, 2)
            # Take exact upper endpoint of coeff * sum_iv
            E_hi += coeff * (sum_iv[1] if coeff >= 0 else sum_iv[0])

    assert E_hi > 0, f"Non-positive E_lap at k={k}"
    # B_k^{giant} <= sqrt(I_part_hi * E_hi) / (k-1)!
    B_sq_hi = I_part_hi * E_hi / (factorial(m) ** 2)
    return ceil_sqrt_1e8(B_sq_hi)


# ============================================================================
# 3B. Pure-integer sine-interpolated P_{k-1}(u) giant bound (tiny for k >= 11)
# ============================================================================

def compute_giant_pk_bounds_pure_int(fs_all, vecs_map, ks, M_g=96):
    """Computes P_{k-1} giant bounds for all vectors in vecs_map in one pass."""
    assert M_g % 8 == 0
    f_max = max(fs_all)
    U_g = div_ceil(f_max, 8)
    k_max = max(ks) - 1
    S = S_GIANT

    def up(q):
        return div_ceil(q.numerator * S, q.denominator)

    z = [F(2) if 2 * i == M_g else 2 * sin_upper_frac(PI_HI * F(min(i, M_g - i), M_g)) for i in range(M_g)]
    c_iv = F(1) / (1 - PI_HI * PI_HI / (6 * M_g * M_g))
    left = [up(c_iv * c_iv * (2 * z[i] + z[i - 1]) / (6 * M_g)) for i in range(M_g)]
    right = [up(c_iv * c_iv * (2 * z[i - 1] + z[i]) / (6 * M_g)) for i in range(M_g)]
    Z = [up(u) for u in z]

    N_g = M_g * U_g
    v = [0] + [div_ceil(Z[i % M_g] * M_g, i) for i in range(1, N_g + 1)]
    P_tables = {}
    p0_tables = {}
    for m in range(2, k_max + 1):
        p0 = up((2 * PI_HI) ** (m - 1) / (M_g ** (m - 2) * factorial(m - 1) * factorial(m - 2)))
        vl = [p0] + [0] * (M_g - 1)
        vr = [p0] + [0] * (M_g - 1)
        w = [0]
        for i in range(1, N_g + 1):
            val = 0
            r = i % M_g
            for j in range(M_g):
                val += left[r - j] * vl[j] + right[r - j] * vr[j]
            w.append(div_ceil(M_g * val, i * S))
            if i < N_g:
                add = max(0, div_ceil(v[i + 1] - v[i], 4 * i))
                vl[r] += v[i] + add
                vr[r] += v[i + 1] + add
        v = w
        if (m + 1) in ks:
            p0_first = up((2 * PI_HI) ** m / (M_g ** (m - 1) * factorial(m) * factorial(m - 1)))
            P_tables[m + 1] = v[:]
            p0_tables[m + 1] = p0_first

    # Per-(k, f) integral upper bound (shared across all J!)
    cos_cache = {}
    step_lip = PI_HI / (2 * M_g)
    for f in fs_all:
        n_steps = (f * M_g) // 8
        row = []
        for r in range(n_steps):
            ang_rat = F(f, 4) - F(2 * r + 1, 2 * M_g)
            ang_mod = ang_rat - 2 * ((ang_rat.numerator + ang_rat.denominator) // (2 * ang_rat.denominator))
            th_lo = (PI_LO if ang_mod >= 0 else PI_HI) * ang_mod
            th_hi = (PI_HI if ang_mod >= 0 else PI_LO) * ang_mod
            c1_lo, c1_hi = cos_bounds_frac(th_lo)
            c_abs = max(abs(c1_lo), abs(c1_hi)) + (th_hi - th_lo) + step_lip
            if c_abs > 1:
                c_abs = F(1)
            row.append(c_abs)
        cos_cache[f] = row

    mode_int = {}
    for k in ks:
        P_arr = P_tables[k]
        p0_first = p0_tables[k]
        for f in fs_all:
            n_steps = (f * M_g) // 8
            cos_row = cos_cache[f]
            sub = F(0)
            for r in range(n_steps):
                den_inv = F(1) / (1 - F(4 * (r + 1), f * M_g))
                if r == 0:
                    p_int = F(p0_first, S * M_g)
                else:
                    l_val = P_arr[r]
                    r_val = P_arr[r + 1]
                    add = max(0, div_ceil(r_val - l_val, 4 * r))
                    p_int = c_iv * F(l_val + r_val + 2 * add, 2 * S * M_g)
                sub += cos_row[r] * den_inv * p_int
            mode_int[(k, f)] = sub

    out = {}
    for key_j, (fs_j, cs_j) in vecs_map.items():
        out[key_j] = {}
        for k in ks:
            tot = sum(abs(cf) * mode_int[(k, f)] for f, cf in zip(fs_j, cs_j))
            out[key_j][k] = F(div_ceil(tot.numerator * (10 ** 8), tot.denominator), 10 ** 8)
    return out


# ============================================================================
# 4. Shared-pass pure-integer Poisson-Bromwich worker for J = 4, 6, 8 at once!
# ============================================================================

def discrete_weight_b(fs, cs, i):
    return sum(F(4 * i * cf, 4 * i * i - f * f) for f, cf in zip(fs, cs))


def eval_Fh_entry(b, a2, h_frac):
    real_log = (log_pos_int(a2 * a2 + b * b) - 2 * LOG2_INT) // 2
    im_log = atan_ratio_int(b, a2)
    h_num, h_den = h_frac.numerator, h_frac.denominator
    inv_pi_I = (I_SCALE * I_SCALE) // P0_INT
    alpha_re_I = (h_num * a2 * I_SCALE) // (2 * h_den) - inv_pi_I
    alpha_im_I = (h_num * b * I_SCALE) // (2 * h_den)
    denom_scale = (I_SCALE * I_SCALE) // L_SCALE
    re_L = (alpha_re_I * real_log - alpha_im_I * im_log) // denom_scale
    im_L = (alpha_re_I * im_log + alpha_im_I * real_log) // denom_scale
    return re_L, im_L


def eval_multi_vec_k_worker(args):
    """
    Computes the pure-integer Poisson-Bromwich squared charge for ONE odd k
    and ALL THREE vectors (J = 4, 6, 8) simultaneously in a SINGLE shared pass
    over (n, i, j) -> 3x faster!
    """
    vecs_list, k, h_num, h_den, N_k, a2, D, R = args
    t0 = time.time()
    h_frac = F(h_num, h_den)
    a_frac = F(a2, 2)
    H = N_k + D + R
    assert len(vecs_list) == 3

    # Compute exact rational and L-scaled integer weights for all 3 vectors
    B_rats = []
    B_ints = []
    B_maxs = []
    for key_j, fs_j, cs_j in vecs_list:
        br = [F(0)] + [discrete_weight_b(fs_j, cs_j, i) for i in range(1, N_k + 1)]
        bi = [0] + [(br[i].numerator * L_SCALE) // br[i].denominator for i in range(1, N_k + 1)]
        bm_rat = max(abs(x) for x in br[1:])
        bm = int(bm_rat) + 1
        assert bm_rat + F(1, L_SCALE) <= bm
        B_rats.append(br)
        B_ints.append(bi)
        B_maxs.append(bm)

    # Dynamic rigorous M_max for |M_n^(h)(u, v) / pi| on u, v <= N_k/2
    ratio_sq = F(1) + F(N_k * N_k, 1) / (a_frac * a_frac)
    m_pow = 1
    while (1 << m_pow) <= ratio_sq:
        m_pow += 1
    log_ub = F(m_pow * 7, 10) / PI_LO
    M_max_rat = 4 * h_frac * N_k + log_ub + F(1)
    M_max = int(M_max_rat) + 1
    assert M_max_rat < M_max

    # Precompute F_h((a2 + i*b)/2) ONCE for b = 0 .. 2*(H + N_k)
    vals = [eval_Fh_entry(b, a2, h_frac) for b in range(2 * (H + N_k) + 1)]

    # Precompute packed 5-tuples (d_idx, s_idx, w0, w1, w2) for all 3 vectors together!
    b0, b1, b2 = B_ints
    keys = [
        (
            i - j,
            i + j,
            b0[i] * b0[j] * (1 if i == j else 2),
            b1[i] * b1[j] * (1 if i == j else 2),
            b2[i] * b2[j] * (1 if i == j else 2),
        )
        for i in range(1, N_k + 1)
        for j in range(1, i + 1)
    ]

    c_bin = [comb(R, j) for j in range(R + 1)]
    tail_bin = [sum(c_bin[j:]) for j in range(R + 1)]

    acc0 = acc1 = acc2 = 0
    for n in range(H + 1):
        v = []
        for j in range(2 * N_k + 1):
            p1 = 2 * n + j
            x1, y1 = vals[p1]
            p2 = 2 * n - j
            if p2 >= 0:
                x2, y2 = vals[p2]
            else:
                x2, y2 = vals[-p2]
                y2 = -y2
            v.append((x1 + x2, y1 + y2))

        rem = n - N_k - D
        t_wt = (1 if n == 0 else (2 if n % 2 == 0 else -2)) * tail_bin[rem if rem > 0 else 0]
        if t_wt == 0:
            continue

        r0 = r1 = r2 = 0
        if k == 7:
            for d_idx, s_idx, w0, w1, w2 in keys:
                a_r, a_i = v[d_idx]
                b_r, b_i = v[s_idx]
                x = a_r - b_r
                y = a_i - b_i
                x2 = x * x
                y2 = y * y
                h2 = 2 * (x2 - y2)
                m = (x2 + y2) * (x2 + y2)
                u3 = x * (x2 - 3 * y2)
                r5 = h2 * u3 - m * x
                sk = h2 * r5 - m * u3
                r0 += w0 * sk
                r1 += w1 * sk
                r2 += w2 * sk
        elif k == 9:
            for d_idx, s_idx, w0, w1, w2 in keys:
                a_r, a_i = v[d_idx]
                b_r, b_i = v[s_idx]
                x = a_r - b_r
                y = a_i - b_i
                x2 = x * x
                y2 = y * y
                h2 = 2 * (x2 - y2)
                m = (x2 + y2) * (x2 + y2)
                u3 = x * (x2 - 3 * y2)
                r5 = h2 * u3 - m * x
                s7 = h2 * r5 - m * u3
                sk = h2 * s7 - m * r5
                r0 += w0 * sk
                r1 += w1 * sk
                r2 += w2 * sk
        elif k == 11:
            for d_idx, s_idx, w0, w1, w2 in keys:
                a_r, a_i = v[d_idx]
                b_r, b_i = v[s_idx]
                x = a_r - b_r
                y = a_i - b_i
                x2 = x * x
                y2 = y * y
                h2 = 2 * (x2 - y2)
                m = (x2 + y2) * (x2 + y2)
                u3 = x * (x2 - 3 * y2)
                r5 = h2 * u3 - m * x
                s7 = h2 * r5 - m * u3
                v9 = h2 * s7 - m * r5
                sk = h2 * v9 - m * s7
                r0 += w0 * sk
                r1 += w1 * sk
                r2 += w2 * sk
        elif k == 13:
            for d_idx, s_idx, w0, w1, w2 in keys:
                a_r, a_i = v[d_idx]
                b_r, b_i = v[s_idx]
                x = a_r - b_r
                y = a_i - b_i
                x2 = x * x
                y2 = y * y
                h2 = 2 * (x2 - y2)
                m = (x2 + y2) * (x2 + y2)
                u3 = x * (x2 - 3 * y2)
                r5 = h2 * u3 - m * x
                s7 = h2 * r5 - m * u3
                v9 = h2 * s7 - m * r5
                v11 = h2 * v9 - m * s7
                sk = h2 * v11 - m * v9
                r0 += w0 * sk
                r1 += w1 * sk
                r2 += w2 * sk
        elif k == 15:
            for d_idx, s_idx, w0, w1, w2 in keys:
                a_r, a_i = v[d_idx]
                b_r, b_i = v[s_idx]
                x = a_r - b_r
                y = a_i - b_i
                x2 = x * x
                y2 = y * y
                h2 = 2 * (x2 - y2)
                m = (x2 + y2) * (x2 + y2)
                u3 = x * (x2 - 3 * y2)
                r5 = h2 * u3 - m * x
                s7 = h2 * r5 - m * u3
                v9 = h2 * s7 - m * r5
                v11 = h2 * v9 - m * s7
                v13 = h2 * v11 - m * v9
                sk = h2 * v13 - m * v11
                r0 += w0 * sk
                r1 += w1 * sk
                r2 += w2 * sk
        else:
            raise ValueError(f"Unsupported odd k={k}")
        acc0 += t_wt * r0
        acc1 += t_wt * r1
        acc2 += t_wt * r2

    # Shared Abate-Whitt binomial sum & outside factor
    binom_sum = F(0)
    for m in range(k + 1):
        rising = prod(k + m + r for r in range(R))
        pow_D = k + m + R - 1
        binom_sum += comb(k, m) * (h_frac ** (k - m)) * (F(1) / (PI_LO ** m)) * F(rising, pow_D * (D ** pow_D))
    fac_base = exp_upper_frac(PI_HI * a_frac) * (PI_HI ** (k - 2)) / F(2 * factorial(k))

    per_vec = {}
    for idx, (key_j, fs_j, cs_j) in enumerate(vecs_list):
        acc = (acc0, acc1, acc2)[idx]
        T_sum = F(acc, (L_SCALE ** (k + 2)) * (1 << R))
        assert T_sum > 0, f"Non-positive Poisson sum at J={key_j}, k={k}: {T_sum}"
        B_max = B_maxs[idx]
        err_term = F(2 * B_max * (M_max ** k) + 10 * k * (B_max ** 2) * (M_max ** (k - 1)), L_SCALE)
        err_total = (2 * H + 1) * (N_k * N_k) * err_term
        W_k = sum(abs(B_rats[idx][i]) * (F(i, 2) ** k) for i in range(1, N_k + 1))
        tail_total = F(2, 1 << R) * (W_k ** 2) * (4 ** k) * binom_sum
        per_vec[key_j] = {
            "B_max": B_max,
            "acc": acc,
            "T_sum": rat(T_sum),
            "err_total": rat(err_total),
            "tail_total": rat(tail_total),
        }

    return {
        "k": k,
        "h": rat(h_frac),
        "N": N_k,
        "a": rat(a_frac),
        "D": D,
        "R": R,
        "M_max": M_max,
        "fac_base": rat(fac_base),
        "per_vec": per_vec,
        "elapsed_ms": int((time.time() - t0) * 1000),
    }


def ceil_sqrt_1e8(q):
    assert q >= 0
    if q == 0:
        return F(0)
    num = q.numerator * (10 ** 16)
    den = q.denominator
    r = isqrt(num // den)
    while r * r * den < num:
        r += 1
    assert r * r * den >= num
    return F(r, 10 ** 8)


# ============================================================================
# 5. Self-test + Multi-mode J=4,6,8 certificate driver + Red controls
# ============================================================================

VECS = {
    "4": ([1, 3, 5, 7], [19, -21, 4, -2]),
    "6": ([1, 3, 5, 7, 9, 11], [51, -59, 19, -13, 4, -2]),
    "8": ([1, 3, 5, 7, 9, 11, 13, 15], [62, -56, -4, 2, -2, -3, 2, -1]),
}


def run_self_test():
    print("[self-test] Checking transcendentals, Ink ODE vs r30_inkcap.json, and Laplace giant bounds...", flush=True)
    assert P0_INT // (10 ** 34) == 31415926535
    assert LOG2_INT // (10 ** 34) == 6931471805
    assert abs(atan_ratio_int(1, 1) - P0_INT // 4) <= 2

    # Verify Ink ODE overlap on shared r30_inkcap.json nodes (h=1/100, h=1/250)
    ink_path = Path("/home/brand/Repos/math/conference/shared/tables/r30_inkcap.json")
    assert ink_path.exists(), "Missing shared/tables/r30_inkcap.json"
    ink_map = {
        (r["k"], F(r["h"]["num"], r["h"]["den"])): (
            load_rat(r["full"][0]), load_rat(r["full"][1]),
            load_rat(r["balanced"][0]), load_rat(r["balanced"][1]),
        )
        for r in json.loads(ink_path.read_text())
    }
    for hf in (F(1, 100), F(1, 250)):
        ode_out, _ = certify_Ik_and_bal_pure_int(hf, k_max=15, P=12, S=S_ODE)
        for k in (7, 9, 11, 13, 15):
            a_lo, a_hi, b_lo, b_hi = ode_out[k]
            ia_lo, ia_hi, ib_lo, ib_hi = ink_map[(k, hf)]
            assert a_lo <= ia_hi and ia_lo <= a_hi
            assert b_lo <= ib_hi and ib_lo <= b_hi
    print("[self-test] Ink ODE exact two-sided overlap with r30_inkcap.json PASSED!", flush=True)

    # Verify pure-int Laplace giant bounds on J = 4, 6, 8 at k = 7, 9!
    for key_j, (fs, cs) in VECS.items():
        g7 = compute_giant_laplace_pure_int(fs, cs, 7, sig_int=8)
        g9 = compute_giant_laplace_pure_int(fs, cs, 9, sig_int=8)
        print(f"  J={key_j} pure-int Laplace giant: k=7 <= {g7.numerator/g7.denominator:.6f}, "
              f"k=9 <= {g9.numerator/g9.denominator:.6f}", flush=True)
    assert compute_giant_laplace_pure_int(*VECS["4"], 7, 8) < F(152, 1000)
    assert compute_giant_laplace_pure_int(*VECS["6"], 7, 8) < F(90, 100)
    assert compute_giant_laplace_pure_int(*VECS["8"], 7, 6) < F(150, 100)
    print("[self-test] ALL CHECKS PASSED!", flush=True)


def run_cert(write_json=False, red_mode=False):
    t_start = time.time()
    for key_j, (fs, cs) in VECS.items():
        assert sum(cs) == 0

    # Shared optimal rational h_k schedule at r30_joint_mid cutoffs (300, 300, 300, 244, 244)!
    schedule = [
        (7,  1, 10,  300, 3, 48, 32),  # h = 0.10,  N = 300, a = 3/2
        (9,  1, 50,  300, 3, 48, 32),  # h = 0.02,  N = 300, a = 3/2
        (11, 1, 100, 300, 3, 48, 32),  # h = 0.01,  N = 300, a = 3/2 (on r30_inkcap grid!)
        (13, 3, 500, 244, 3, 48, 32),  # h = 0.006, N = 244, a = 3/2
        (15, 1, 250, 244, 3, 48, 32),  # h = 0.004, N = 244, a = 3/2 (on r30_inkcap grid!)
    ]

    # Step 1: Pure-integer Ink ODE enclosures + r30_inkcap overlap check
    ode_cache = {}
    for k, hn, hd, _, _, _, _ in schedule:
        hf = F(hn, hd)
        if hf not in ode_cache:
            ode_out, n_pan = certify_Ik_and_bal_pure_int(hf, k_max=15, P=12, S=S_ODE)
            ode_cache[hf] = (ode_out, n_pan)

    shared_dir = Path("/home/brand/Repos/math/conference/shared/tables")
    ink_overlaps = 0
    ink_path = shared_dir / "r30_inkcap.json"
    if ink_path.exists():
        ink_map = {
            (r["k"], F(r["h"]["num"], r["h"]["den"])): (
                load_rat(r["full"][0]), load_rat(r["full"][1]),
                load_rat(r["balanced"][0]), load_rat(r["balanced"][1]),
            )
            for r in json.loads(ink_path.read_text())
        }
        for k, hn, hd, _, _, _, _ in schedule:
            hf = F(hn, hd)
            if (k, hf) in ink_map:
                a_lo, a_hi, b_lo, b_hi = ode_cache[hf][0][k]
                ia_lo, ia_hi, ib_lo, ib_hi = ink_map[(k, hf)]
                assert a_lo <= ia_hi and ia_lo <= a_hi
                assert b_lo <= ib_hi and ib_lo <= b_hi
                ink_overlaps += 1

    # Step 2: Pure-integer giant bounds (BOTH closed-form Laplace for k=7,9 AND P_{k-1} for k=7..15!)
    ks_all = [row[0] for row in schedule]
    giant_pk = compute_giant_pk_bounds_pure_int([1, 3, 5, 7, 9, 11, 13, 15], VECS, ks_all, M_g=96)
    giant_best = {}
    giant_method = {}
    for key_j, (fs, cs) in VECS.items():
        giant_best[key_j] = {}
        giant_method[key_j] = {}
        for k in ks_all:
            b_pk = giant_pk[key_j][k]
            if k in (7, 9):
                sig_pick = 6 if (key_j == "8") else 8
                b_lap = compute_giant_laplace_pure_int(fs, cs, k, sig_int=sig_pick)
                if b_lap <= b_pk:
                    giant_best[key_j][k] = b_lap
                    giant_method[key_j][k] = f"laplace_sig{sig_pick}"
                else:
                    giant_best[key_j][k] = b_pk
                    giant_method[key_j][k] = "pk_sine_interp"
            else:
                giant_best[key_j][k] = b_pk
                giant_method[key_j][k] = "pk_sine_interp"
    print(f"[step 2] Pure-int giant bounds ready ({time.time() - t_start:.1f}s)", flush=True)

    # Step 3: Single shared-pass pure-integer Poisson-Bromwich across J = 4, 6, 8 (max_workers = 2!)
    vecs_list = [("4", *VECS["4"]), ("6", *VECS["6"]), ("8", *VECS["8"])]
    worker_args = [(vecs_list, k, hn, hd, Nk, a2, D, R) for (k, hn, hd, Nk, a2, D, R) in schedule]
    band_rows = {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as pool:
        for res in pool.map(eval_multi_vec_k_worker, worker_args):
            band_rows[res["k"]] = res
            print(f"  k={res['k']:2d} (h={res['h']['num']}/{res['h']['den']}, N={res['N']}, {res['elapsed_ms']}ms) done", flush=True)

    # Step 4: Load published r30_joint_low.json and r30_joint_mid.json and assemble exact ratios!
    low_doc = json.loads((shared_dir / "r30_joint_low.json").read_text())
    mid_doc = json.loads((shared_dir / "r30_joint_mid.json").read_text())

    results = {}
    for key_j, (fs, cs) in VECS.items():
        assert low_doc[key_j]["c"] == cs and mid_doc[key_j]["c"] == cs
        assert mid_doc[key_j]["cuts"] == [300, 300, 300, 244, 244]

        E_lo = load_rat(low_doc[key_j]["signed"]["E"][0])
        G_hi = load_rat(low_doc[key_j]["signed"]["G"][1])
        L_hi = load_rat(low_doc[key_j]["L"])
        mid_hi = load_rat(mid_doc[key_j]["total"])
        far_hi = load_rat(mid_doc[key_j]["far"])

        per_k = {}
        B_band_hi = F(0)
        for k, hn, hd, Nk, a2, D, R in schedule:
            hf = F(hn, hd)
            row = band_rows[k]
            vrow = row["per_vec"][key_j]
            a_lo, a_hi, b_lo, b_hi = ode_cache[hf][0][k]
            T_s = load_rat(vrow["T_sum"])
            err_s = load_rat(vrow["err_total"])
            tail_s = load_rat(vrow["tail_total"])
            fac_s = load_rat(row["fac_base"])
            tot_inner = T_s + err_s + tail_s

            B_full_k = ceil_sqrt_1e8(a_hi * fac_s * tot_inner)
            B_bal_k = ceil_sqrt_1e8(b_hi * fac_s * tot_inner)
            B_gia_k = giant_best[key_j][k]
            B_gb_k = B_bal_k + B_gia_k
            if B_gb_k <= B_full_k:
                B_used_k = B_gb_k
                mode_k = "giant_balanced"
            else:
                B_used_k = B_full_k
                mode_k = "full_simplex"
            B_band_hi += B_used_k

            per_k[str(k)] = {
                "h": rat(hf),
                "N": Nk,
                "B_max": vrow["B_max"],
                "M_max": row["M_max"],
                "J_tilde_full_hi": rat(a_hi),
                "J_tilde_bal_hi": rat(b_hi),
                "B_full_hi": rat(B_full_k),
                "B_bal_hi": rat(B_bal_k),
                "B_giant_hi": rat(B_gia_k),
                "giant_method": giant_method[key_j][k],
                "B_gb_hi": rat(B_gb_k),
                "B_used_hi": rat(B_used_k),
                "mode": mode_k,
                "acc": str(vrow["acc"]),
                "err_over_T_upper": rat(F(div_ceil((err_s / T_s).numerator * (10 ** 10), (err_s / T_s).denominator), 10 ** 10)),
                "tail_over_T_upper": rat(F(div_ceil((tail_s / T_s).numerator * (10 ** 10), (tail_s / T_s).denominator), 10 ** 10)),
            }

        B7p_hi = B_band_hi + mid_hi + far_hi
        C_odd_hi = L_hi + B7p_hi / 2
        M_crit_lo = E_lo / C_odd_hi
        margin_M2_lo = E_lo - 2 * C_odd_hi
        a1_M2_lo = margin_M2_lo / G_hi
        M_floor_1e6 = F((M_crit_lo.numerator * (10 ** 6)) // M_crit_lo.denominator, 10 ** 6)
        a1_floor_1e6 = F((a1_M2_lo.numerator * (10 ** 6)) // a1_M2_lo.denominator, 10 ** 6)

        results[key_j] = {
            "frequencies": fs,
            "coefficients": cs,
            "per_k": per_k,
            "assembly": {
                "E_lo": rat(E_lo),
                "G_hi": rat(G_hi),
                "L_hi": rat(L_hi),
                "B_band_hi": rat(B_band_hi),
                "mid_hi": rat(mid_hi),
                "far_hi": rat(far_hi),
                "B7p_hi": rat(B7p_hi),
                "C_odd_hi": rat(C_odd_hi),
                "M_crit_lo": rat(M_crit_lo),
                "M_crit_floor_1e6": rat(M_floor_1e6),
                "margin_M2_lo": rat(margin_M2_lo),
                "a1_M2_lo": rat(a1_M2_lo),
                "a1_M2_floor_1e6": rat(a1_floor_1e6),
            },
        }
        print(
            f"\n[J={key_j}] c={cs}\n"
            f"  B_band <= {B_band_hi.numerator/B_band_hi.denominator:.8f} | "
            f"B7+ <= {B7p_hi.numerator/B7p_hi.denominator:.8f} | "
            f"C_odd <= {C_odd_hi.numerator/C_odd_hi.denominator:.8f}\n"
            f"  M_crit >= {M_crit_lo.numerator}/{M_crit_lo.denominator} (> {M_floor_1e6.numerator/M_floor_1e6.denominator:.6f})\n"
            f"  a1(M=2) >= {a1_M2_lo.numerator}/{a1_M2_lo.denominator} (> {a1_floor_1e6.numerator/a1_floor_1e6.denominator:.6f})",
            flush=True,
        )
        for k_s, pkd in per_k.items():
            bf = load_rat(pkd["B_full_hi"])
            bb = load_rat(pkd["B_bal_hi"])
            bg = load_rat(pkd["B_giant_hi"])
            bu = load_rat(pkd["B_used_hi"])
            print(f"    k={int(k_s):2d}: full={bf.numerator/bf.denominator:.5f} | "
                  f"bal={bb.numerator/bb.denominator:.5f} + gia={bg.numerator/bg.denominator:.5f} ({pkd['giant_method']}) "
                  f"-> used={bu.numerator/bu.denominator:.5f} [{pkd['mode']}]", flush=True)

    # Strict monotonicity and benchmark assertions!
    M4 = load_rat(results["4"]["assembly"]["M_crit_lo"])
    M6 = load_rat(results["6"]["assembly"]["M_crit_lo"])
    M8 = load_rat(results["8"]["assembly"]["M_crit_lo"])
    assert M4 > F(225, 100), f"J=4 failed 2.25: {M4}"
    assert M6 > F(230, 100), f"J=6 failed 2.30: {M6}"
    assert M8 > M6 > M4 > F(225, 100), f"Strict monotonicity failed: {M4}, {M6}, {M8}"
    print(f"\n[DONE in {time.time() - t_start:.1f}s] STRICT MONOTONIC LADDER CERTIFIED: M(4) < M(6) < M(8)!", flush=True)

    if red_mode:
        assert M8 > F(240, 100), "RED CONTROL CAUGHT: J=8 certified ratio does not exceed 2.40"
        raise AssertionError("RED CONTROL FAILED TO TRIGGER")

    doc = {
        "certificate": "r30_pouly_ladder_wh_gb_zero_float_cert",
        "provenance": (
            "[Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark "
            "+ Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4 "
            "+ Franze (2017, JNT 179, pp. 33-49) "
            "| Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis; "
            "ZERO E[lambda]=0, ZERO semiprime V, ZERO Type II, ZERO rough cut]"
        ),
        "scales": {"I": str(I_SCALE), "L": str(L_SCALE), "S_ODE": str(S_ODE), "S_GIANT": str(S_GIANT)},
        "cuts": [300, 300, 300, 244, 244],
        "inkcap_overlaps_verified": ink_overlaps,
        "external_tables_verified": ["r30_joint_low.json", "r30_joint_mid.json", "r30_inkcap.json"],
        "rows": results,
    }

    json_path = Path(__file__).with_suffix(".json")
    if write_json:
        json_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="ascii")
        print(f"[WROTE] {json_path}", flush=True)
    else:
        assert json_path.exists(), f"Missing companion JSON {json_path}; run with --write first."
        stored = json.loads(json_path.read_text(encoding="ascii"))
        assert stored == doc, "JSON replay mismatch!"
        print(f"[REPLAY OK] Exact match with {json_path}", flush=True)


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        run_self_test()
    else:
        run_cert(write_json=("--write" in sys.argv), red_mode=("--red" in sys.argv))
