#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction CONTINUUM verifier for the Round 27
Rough-7 3-Mode Odd-Pouly Unbounded Prime-Forcing Theorem (r27_rough7_3mode_unbounded_exact.json).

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


def isqrt_iv(k: int, scale: int = 10**18):
    r = math.isqrt(k * scale * scale)
    assert r * r <= k * scale * scale < (r + 1) * (r + 1)
    return (Fraction(r, scale), Fraction(r + 1, scale))


PI = pi_iv()
COS_CACHE = {}
SIN_CACHE = {}


def cos_point_iv(t: Fraction):
    if t in COS_CACHE:
        return COS_CACHE[t]
    assert Fraction(0) <= t <= Fraction(5, 4) * PI[1] + Fraction(1, 100), f"cos arg out of range: {float(t)}"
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


def sin_point_iv(t: Fraction):
    if t in SIN_CACHE:
        return SIN_CACHE[t]
    assert Fraction(0) <= t <= Fraction(5, 4) * PI[1] + Fraction(1, 100), f"sin arg out of range: {float(t)}"
    t2 = t * t
    term = t
    s = Fraction(0)
    for j in range(14):
        s = s + term if (j % 2 == 0) else s - term
        term = term * t2 / ((2 * j + 2) * (2 * j + 3))
    rem = abs(term)
    res = outward_round(s - rem, s + rem, 10**14)
    SIN_CACHE[t] = res
    return res


def cos_iv(a_lo: Fraction, a_hi: Fraction):
    assert Fraction(0) <= a_lo <= a_hi <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    c1 = cos_point_iv(a_lo)
    c2 = cos_point_iv(a_hi)
    lo = min(c1[0], c2[0])
    hi = max(c1[1], c2[1])
    # Only interior critical point of cos on (0, 5*pi/4] is t = pi (cos = -1)
    if a_lo <= PI[1] and a_hi >= PI[0]:
        lo = Fraction(-1)
    return (lo, hi)


def sin_iv(a_lo: Fraction, a_hi: Fraction):
    assert Fraction(0) <= a_lo <= a_hi <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    s1 = sin_point_iv(a_lo)
    s2 = sin_point_iv(a_hi)
    lo = min(s1[0], s2[0])
    hi = max(s1[1], s2[1])
    hp_lo, hp_hi = PI[0] / 2, PI[1] / 2
    if a_lo <= hp_hi and a_hi >= hp_lo:
        hi = Fraction(1)
    return (lo, hi)


def g_iv(s_lo: Fraction, s_hi: Fraction, coeffs):
    """Exact enclosure of g_+(s) = 1_{s < 1/2} * sum_j c_j cos((2j+1)*pi*(1-2s)/4)."""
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
    """Sound interval enclosure of Q_g(x_1, ..., x_k) where x_1 = 1 - sum_{i>=2} x_i
    and x_2..x_k lie in ind_box. Eliminates x_1 dependency via complement sums."""
    m = len(ind_box)
    q_lo = Fraction(0)
    q_hi = Fraction(0)
    for mask in range(1 << m):
        # Case A: 1 not in S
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
        # Case B: 1 in S -> sum_S = 1 - sum_{j not in S} x_j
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


def certify_rough_k(k: int, t_frac: Fraction, coeffs, target_hi: Fraction, max_leaf_w: Fraction, min_stop_w: Fraction):
    t0 = time.time()
    inv_t = Fraction(1) / t_frac
    root = [(inv_t, (Fraction(1) - (k - 1 - j) * inv_t) / (j + 2)) for j in range(k - 1)]
    stack = [root]
    leaves = 0
    pruned = 0
    max_q_hi = Fraction(-10**9)
    E_lo = Fraction(0)
    E_hi = Fraction(0)
    while stack:
        box = stack.pop()
        sum_a = sum(b[0] for b in box)
        sum_b = sum(b[1] for b in box)
        x1_lo = Fraction(1) - sum_b
        x1_hi = Fraction(1) - sum_a
        # Prune boxes disjoint from ordered simplex x_1 >= x_2 >= ... >= x_k >= inv_t
        if x1_hi < box[0][0] or x1_hi < inv_t or x1_hi < Fraction(1, k):
            pruned += 1
            continue
        if any(box[j][1] < box[j + 1][0] for j in range(k - 2)):
            pruned += 1
            continue
        q_lo, q_hi = eval_Q_box(box, coeffs)
        wid = max(b[1] - b[0] for b in box)
        if q_hi <= target_hi and wid <= max_leaf_w:
            leaves += 1
            if q_hi > max_q_hi:
                max_q_hi = q_hi
            vol = Fraction(1)
            x1_min = max(Fraction(1, k), box[0][0], x1_lo)
            den_min = x1_min
            for a, b in box:
                vol *= (b - a)
                den_min *= a
            if q_lo < 0:
                E_lo += vol * q_lo / den_min
            inside = (x1_lo >= box[0][1]) and all(box[j][0] >= box[j + 1][1] for j in range(k - 2))
            if inside and q_hi < 0:
                den_max = min(Fraction(1), x1_hi)
                for a, b in box:
                    den_max *= b
                E_hi += vol * q_hi / den_max
        else:
            if wid <= min_stop_w:
                raise AssertionError(f"Continuum negativity FAILED on k={k}, t={t_frac} at box={[tuple(float(v) for v in iv) for iv in box]}: q_hi={float(q_hi):+.6f} > {float(target_hi):+.6f}")
            bi = max(range(k - 1), key=lambda j: box[j][1] - box[j][0])
            a, b = box[bi]
            mid = (a + b) / 2
            b1 = list(box)
            b1[bi] = (a, mid)
            b2 = list(box)
            b2[bi] = (mid, b)
            stack.append(b1)
            stack.append(b2)
    return leaves, pruned, max_q_hi, E_lo, E_hi, time.time() - t0


def partitions_min(n: int, min_part: int, max_part: int = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), min_part - 1, -1):
        for rest in partitions_min(n - first, min_part, first):
            yield (first,) + rest


def iv_mul(a, b, scale=10**14):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return outward_round(min(c), max(c), scale)


def verify_finite_grids(ns, coeffs):
    for n in ns:
        min_p = n // 7 + 1
        parts = list(partitions_min(n, min_p))
        n_odd = 0
        n_even = 0
        max_odd_hi = Fraction(-10**9)
        for L in parts:
            k = len(L)
            if k == 1:
                continue
            ind_box = [(Fraction(x, n), Fraction(x, n)) for x in L[1:]]
            q_lo, q_hi = eval_Q_box(ind_box, coeffs)
            if k % 2 == 1:
                n_odd += 1
                if q_hi > Fraction(-1, 20):
                    raise AssertionError(f"Finite rough-7 FAIL at n={n}, L={L}: q_hi={float(q_hi)}")
                if q_hi > max_odd_hi:
                    max_odd_hi = q_hi
            else:
                n_even += 1
                # Compare against (1/2) * sum_j c_j R_{2j+1}(L)
                m = k // 2
                scale_e = Fraction((-4) ** m, 2)
                rhs_lo, rhs_hi = Fraction(0), Fraction(0)
                for j, cj in enumerate(coeffs):
                    f = 2 * j + 1
                    prod = (Fraction(1), Fraction(1))
                    for x in L:
                        s_iv = sin_iv(Fraction(f * x, 4 * n) * PI[0], Fraction(f * x, 4 * n) * PI[1])
                        prod = iv_mul(prod, s_iv)
                    c_eff = cj * scale_e
                    if c_eff >= 0:
                        rhs_lo += c_eff * prod[0]
                        rhs_hi += c_eff * prod[1]
                    else:
                        rhs_lo += c_eff * prod[1]
                        rhs_hi += c_eff * prod[0]
                if not (q_lo <= rhs_hi and rhs_lo <= q_hi):
                    raise AssertionError(f"Even identity FAIL at n={n}, L={L}")
        print(f"  [PASS] Arm 4 (n={n}, min_p={min_p}): {n_odd} odd rough-7 comp (max Q <= {float(max_odd_hi):+.6f} < -1/20), {n_even} even (exact (2R1-R3-R5)/2 match)")


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r27_rough7_3mode_unbounded_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    coeffs = [Fraction(c) for c in data["coeffs"]]
    if red2:
        coeffs[1] = -coeffs[1]  # corrupt (2, -1, -1) -> (2, +1, -1), breaks g(1/2) = 0!
    if sum(coeffs) != Fraction(0):
        raise AssertionError(f"g(1/2) = sum(coeffs) = {sum(coeffs)} != 0 (breaks even-length cancellation!)")

    t_frac = Fraction(15, 2) if red1 else Fraction(*data["t_rough"])
    target_a1 = Fraction(4, 5) if red3 else Fraction(*data["target_a1_lb"])

    print(f"=== r27_rough7_3mode_unbounded_exact verifier (STDLIB-ONLY, ZERO-FLOAT CONTINUUM) ===")
    # Center point exact check: Q_g(1/3, 1/3, 1/3) = (5*sqrt(2) - 3*sqrt(6))/4 < -69/1000
    sq2 = isqrt_iv(2)
    sq6 = isqrt_iv(6)
    ctr_lo = (5 * sq2[0] - 3 * sq6[1]) / 4
    ctr_hi = (5 * sq2[1] - 3 * sq6[0]) / 4
    q_ctr = eval_Q_box([(Fraction(1, 3), Fraction(1, 3)), (Fraction(1, 3), Fraction(1, 3))], coeffs)
    assert q_ctr[0] <= ctr_hi and ctr_lo <= q_ctr[1] and ctr_hi < Fraction(-69, 1000)

    # Arm 1: Continuum Delta_3^(t)
    l3, p3, m3, e3_lo, e3_hi, dt3 = certify_rough_k(
        3, t_frac, coeffs, Fraction(*data["arm1_target_hi"]), Fraction(*data["arm1_max_leaf_w"]), Fraction(1, 512)
    )
    print(f"  [PASS] Arm 1 (Continuum Delta_3^({t_frac}), {l3} leaves/{p3} pruned, {dt3:.2f}s): "
          f"sup Q_3 <= {float(m3):+.6f} < {data['arm1_target_hi'][0]}/{data['arm1_target_hi'][1]}, "
          f"E_3 in [{float(e3_lo):+.5f}, {float(e3_hi):+.5f}], Q(1/3,1/3,1/3)=(5*sqrt2-3*sqrt6)/4 in [{float(ctr_lo):+.6f},{float(ctr_hi):+.6f}]")

    # Arm 2: Continuum Delta_5^(t)
    l5, p5, m5, e5_lo, e5_hi, dt5 = certify_rough_k(
        5, t_frac, coeffs, Fraction(*data["arm2_target_hi"]), Fraction(*data["arm2_max_leaf_w"]), Fraction(1, 2048)
    )
    print(f"  [PASS] Arm 2 (Continuum Delta_5^({t_frac}), {l5} leaves/{p5} pruned, {dt5:.2f}s): "
          f"sup Q_5 <= {float(m5):+.6f} < {data['arm2_target_hi'][0]}/{data['arm2_target_hi'][1]}, "
          f"E_5 in [{float(e5_lo):+.5f}, {float(e5_hi):+.5f}]")

    # Arm 3: Unbounded Continuum Prime-Density Lower Bound (M = infinity!)
    g0_lo, g0_hi = g_iv(Fraction(0), Fraction(0), coeffs)
    num_lo = g0_lo + e3_lo + e5_lo
    a1_lb = num_lo / g0_hi
    if a1_lb <= target_a1:
        raise AssertionError(f"Arm 3 FAIL: certified a((1,)) >= {float(a1_lb):.6f} does not beat target {target_a1}")
    print(f"  [PASS] Arm 3 (UNBOUNDED M = inf, ZERO E[lambda]=0): g(0)+E_3+E_5 >= {float(num_lo):+.6f} ==> a((1,)) >= {float(a1_lb):.6f} > {target_a1}!")

    # Arm 4: Finite Rough-7 grids
    verify_finite_grids(data["arm4_ns"], coeffs)
    print(f"ALL 4 CONTINUUM + FINITE-GRID ARMS CERTIFIED ZERO-FLOAT IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"VERIFICATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
