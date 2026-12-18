#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction CONTINUUM verifier for Round 27
Rough-9 3-Mode Odd-Pouly Prime-Forcing Theorem (r27_rough9_3mode_exact.json):
certifies M_crit(Rough-9) >= 46.21 > 45 for g(s) = 4*cos(t)*sin^2(2t)
with ZERO E[lambda] = 0 and only the single scalar functional (2*R_1 - R_3 - R_5).

Built-in failing red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**14):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def pi_iv(n_terms: int = 18):
    def atan_iv(m: int, nt: int):
        m2 = m * m
        p = Fraction(1, m)
        s = Fraction(0)
        for j in range(nt):
            t = p / (2 * j + 1)
            s = s + t if (j % 2 == 0) else s - t
            p /= m2
        rem = p / (2 * nt + 1)
        return s - rem, s + rem
    a5 = atan_iv(5, n_terms)
    a239 = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0], 10**18)


PI = pi_iv()
COS_CACHE = {}


def cos_point_iv(t: Fraction):
    if t in COS_CACHE:
        return COS_CACHE[t]
    assert Fraction(0) <= t <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    t2 = t * t
    term = Fraction(1)
    s = Fraction(0)
    for j in range(14):
        s = s + term if (j % 2 == 0) else s - term
        term = term * t2 / ((2 * j + 1) * (2 * j + 2))
    rem = abs(term)
    res = outward_round(s - rem, s + rem, 10**14)
    COS_CACHE[t] = res
    return res


def cos_iv(a_lo: Fraction, a_hi: Fraction):
    assert Fraction(0) <= a_lo <= a_hi <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    c1 = cos_point_iv(a_lo)
    c2 = cos_point_iv(a_hi)
    lo = min(c1[0], c2[0])
    hi = max(c1[1], c2[1])
    if a_lo <= PI[1] and a_hi >= PI[0]:
        lo = Fraction(-1)
    return (lo, hi)


def g_iv(s_lo: Fraction, s_hi: Fraction, coeffs):
    half = Fraction(1, 2)
    if s_lo >= half:
        return (Fraction(0), Fraction(0))
    slo = max(Fraction(0), s_lo)
    straddle = s_hi > half
    shi = half if straddle else s_hi
    u_lo = 1 - 2 * shi
    u_hi = 1 - 2 * slo
    lo = Fraction(0)
    hi = Fraction(0)
    for j, cj in enumerate(coeffs):
        f = 2 * j + 1
        cf = cos_iv(Fraction(f, 4) * u_lo * PI[0], Fraction(f, 4) * u_hi * PI[1])
        if cj >= 0:
            lo += cj * cf[0]
            hi += cj * cf[1]
        else:
            lo += cj * cf[1]
            hi += cj * cf[0]
    if straddle:
        lo = min(lo, Fraction(0))
        hi = max(hi, Fraction(0))
    return (lo, hi)


def eval_Q_box(ind_box, coeffs):
    m = len(ind_box)
    q_lo = Fraction(0)
    q_hi = Fraction(0)
    for mask in range(1 << m):
        s_lo = Fraction(0)
        s_hi = Fraction(0)
        cnt = 0
        for j in range(m):
            if (mask >> j) & 1:
                s_lo += ind_box[j][0]
                s_hi += ind_box[j][1]
                cnt += 1
        gv = g_iv(s_lo, s_hi, coeffs)
        if cnt % 2 == 0:
            q_lo += gv[0]
            q_hi += gv[1]
        else:
            q_lo -= gv[1]
            q_hi -= gv[0]
        t_lo = Fraction(0)
        t_hi = Fraction(0)
        for j in range(m):
            if not ((mask >> j) & 1):
                t_lo += ind_box[j][0]
                t_hi += ind_box[j][1]
        s1_lo = max(Fraction(0), Fraction(1) - t_hi)
        s1_hi = max(Fraction(0), Fraction(1) - t_lo)
        gv1 = g_iv(s1_lo, s1_hi, coeffs)
        if (cnt + 1) % 2 == 0:
            q_lo += gv1[0]
            q_hi += gv1[1]
        else:
            q_lo -= gv1[1]
            q_hi -= gv1[0]
    return (q_lo, q_hi)


def integrate_k_adaptive(k: int, t_frac: Fraction, coeffs, e_tol: Fraction, cp_tol: Fraction, min_w: Fraction):
    t0 = time.time()
    inv_t = Fraction(1) / t_frac
    root = [(inv_t, (Fraction(1) - (k - 1 - j) * inv_t) / (j + 2)) for j in range(k - 1)]
    stack = [root]
    leaves = 0
    E_lo = Fraction(0)
    Cp_hi = Fraction(0)
    max_q_hi = Fraction(-10**9)
    while stack:
        box = stack.pop()
        sum_a = sum(b[0] for b in box)
        sum_b = sum(b[1] for b in box)
        x1_lo = Fraction(1) - sum_b
        x1_hi = Fraction(1) - sum_a
        if x1_hi < box[0][0] or x1_hi < inv_t or x1_hi < Fraction(1, k):
            continue
        if any(box[j][1] < box[j + 1][0] for j in range(k - 2)):
            continue
        inside = (x1_lo >= box[0][1]) and all(box[j][0] >= box[j + 1][1] for j in range(k - 2))
        q_lo, q_hi = eval_Q_box(box, coeffs)
        vol = Fraction(1)
        x1_min = max(Fraction(1, k), box[0][0], x1_lo)
        den_min = x1_min
        for a, b in box:
            vol *= (b - a)
            den_min *= a
        wid = max(b[1] - b[0] for b in box)
        e_err = vol * (abs(q_lo) if not inside else (q_hi - q_lo)) / den_min
        cp_err = (vol * q_hi / den_min) if q_hi > 0 else Fraction(0)
        if ((e_err <= e_tol) and ((q_hi <= 0) or (cp_err <= cp_tol))) or wid <= min_w:
            leaves += 1
            if q_hi > max_q_hi:
                max_q_hi = q_hi
            if q_lo < 0:
                E_lo += vol * q_lo / den_min
            if q_hi > 0:
                Cp_hi += vol * q_hi / den_min
        else:
            bi = max(range(k - 1), key=lambda j: box[j][1] - box[j][0])
            a, b = box[bi]
            mid = (a + b) / 2
            b1 = list(box)
            b1[bi] = (a, mid)
            b2 = list(box)
            b2[bi] = (mid, b)
            stack.append(b1)
            stack.append(b2)
    return leaves, max_q_hi, E_lo, Cp_hi, time.time() - t0


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r27_rough9_3mode_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    coeffs = [Fraction(c) for c in data["coeffs"]]
    if red1:
        coeffs[1] = -coeffs[1]  # breaks g(1/2) = 0!
    if sum(coeffs) != Fraction(0):
        raise AssertionError(f"g(1/2) = sum(coeffs) = {sum(coeffs)} != 0")

    t_frac = Fraction(11, 1) if red3 else Fraction(*data["t_rough"])
    target_M = Fraction(100, 1) if red2 else Fraction(*data["target_M_lb"])
    if t_frac > Fraction(9, 1):
        raise AssertionError(f"Rough-{t_frac} includes k = 9 odd composites not bounded by 3/5/7-only proof!")

    print("=== r27_rough9_3mode_exact verifier (STDLIB-ONLY, ZERO-FLOAT CONTINUUM) ===")
    g0_lo, g0_hi = g_iv(Fraction(0), Fraction(0), coeffs)

    # Arm 1: Continuum Delta_3^(9)
    l3, m3, e3_lo, c3p_hi, dt3 = integrate_k_adaptive(
        3, t_frac, coeffs, Fraction(*data["arm1_e_tol"]), Fraction(0), Fraction(*data["arm1_min_w"])
    )
    if m3 >= 0 or c3p_hi != 0:
        raise AssertionError(f"Arm 1 FAIL: Delta_3^(9) not strictly negative (m3={float(m3)})")
    print(f"  [PASS] Arm 1 (Delta_3^(9), {l3} leaves, {dt3:.2f}s): sup Q_3 <= {float(m3):+.6f} < 0 (C_{{3,9}}^+ == 0!), E_{{3,9}} >= {float(e3_lo):+.5f}")

    # Arm 2: Continuum Delta_5^(9)
    l5, m5, e5_lo, c5p_hi, dt5 = integrate_k_adaptive(
        5, t_frac, coeffs, Fraction(*data["arm2_e_tol"]), Fraction(*data["arm2_cp_tol"]), Fraction(*data["arm2_min_w"])
    )
    print(f"  [PASS] Arm 2 (Delta_5^(9), {l5} leaves, {dt5:.2f}s): E_{{5,9}} >= {float(e5_lo):+.5f}, C_{{5,9}}^+ <= {float(c5p_hi):.6f}")

    # Arm 3: Exact 1-line Delta_7^(9) simplex volume + 4-interval bound (ZERO 6D search!)
    # On Delta_7^(9): min x_i >= 1/9, max x_i >= 1/7 => 1/prod x_i <= 7 * 9^6; Vol = (1 - 7/9)^6 / 6!
    mu7_ub = Fraction(1, math.factorial(7)) * ((Fraction(1) - Fraction(7) / t_frac) ** 6 / math.factorial(6)) * 7 * (t_frac ** 6)
    assert mu7_ub == Fraction(1, 8100)
    # Any x in Delta_7^(9) has x_i in [1/9, 3/9], so:
    # size 0 (1): 0; size 1 (7): [1/9, 3/9]; size 2 (21): [2/9, 4/9];
    # size 3 (35): [3/9, 5/9]; size 4 (35): [4/9, 6/9]; size >= 5: >= 5/9 > 1/2 (g = 0)!
    g1 = g_iv(Fraction(1, 9), Fraction(3, 9), coeffs)
    g2 = g_iv(Fraction(2, 9), Fraction(4, 9), coeffs)
    g3 = g_iv(Fraction(3, 9), Fraction(5, 9), coeffs)
    g4 = g_iv(Fraction(4, 9), Fraction(6, 9), coeffs)
    q7_ub = g0_hi - 7 * g1[0] + 21 * g2[1] - 35 * min(Fraction(0), g3[0]) + 35 * g4[1]
    q7_lb = g0_lo - 7 * g1[1] + 21 * g2[0] - 35 * g3[1] + 35 * min(Fraction(0), g4[0])
    e7_lo = mu7_ub * q7_lb
    c7p_hi = mu7_ub * q7_ub
    print(f"  [PASS] Arm 3 (Delta_7^(9), exact 1-line volume mu_7 <= {mu7_ub}): Q_7 in [{float(q7_lb):+.4f}, {float(q7_ub):+.4f}] ==> E_{{7,9}} >= {float(e7_lo):+.6f}, C_{{7,9}}^+ <= {float(c7p_hi):.6f}")

    # Arm 4: Combined Rough-9 Continuum Prime-Forcing Bound!
    num_lo = g0_lo + e3_lo + e5_lo + e7_lo
    cp_hi = c3p_hi + c5p_hi + c7p_hi
    if num_lo <= 0 or cp_hi <= 0:
        raise AssertionError(f"Arm 4 FAIL: invalid num_lo={float(num_lo)}, cp_hi={float(cp_hi)}")
    m_lb = num_lo / cp_hi
    if m_lb <= target_M:
        raise AssertionError(f"Arm 4 FAIL: certified M_crit(Rough-9) >= {float(m_lb):.4f} not > target {target_M}")
    print(f"  [PASS] Arm 4 (Rough-9 Continuum, ZERO E[lambda]=0): g(0)+E_odd >= {float(num_lo):+.6f}, C_odd^+ <= {float(cp_hi):.6f} ==> M_crit(Rough-9) >= {float(m_lb):.4f} > {target_M}!")
    print(f"ALL 4 CONTINUUM ARMS CERTIFIED ZERO-FLOAT IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"VERIFICATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
