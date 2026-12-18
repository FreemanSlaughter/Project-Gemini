#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for the Round 26
5-Arm 3-Mode Odd-Pouly R(5) Ladder & n=33 Lichtman 2-Mode certificate
(r26_3mode_R5_ladder_exact.json):
  - Arm 1 (n=27, m=13, UNBOUNDED M=inf, 3,009/3,009 duals >= 0): 27*R(5) <= -1.04 < -1
  - Arm 2 (n=29, m=14, M=20, 4,565 parts, 3-mode): 29*R(5) <= -0.76 < -3/4
  - Arm 3 (n=31, m=15, M=20, 6,842 parts, 3-mode): 31*R(5) <= -0.54 < -1/2
  - Arm 4 (n=33, m=16, M=20, 10,143 parts, 3-mode): 33*R(5) <= -0.33 < -3/10
  - Arm 5 (n=33, m=16, M=6729/2000=3.3645 Lichtman, 10,143 parts, 2-mode): 33*R(3) <= -0.32 < -3/10
Built-in failing red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def partitions(n: int, max_part: int = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_L(L):
    c = {}
    p = 1
    for x in L:
        p *= x
        c[x] = c.get(x, 0) + 1
    for v in c.values():
        p *= math.factorial(v)
    return p


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def pi_iv(n_terms: int = 24):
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
    a5_lo, a5_hi = atan_iv(5, n_terms)
    a239_lo, a239_hi = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10**24)


def sin_iv_point(x: Fraction, n_terms: int = 22):
    x2 = x * x
    term = x
    s = Fraction(0)
    for k in range(n_terms):
        s = s + term if (k % 2 == 0) else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    rem = abs(term)
    return s - rem, s + rem


def pouly_iv_table(parts, n: int, j: int, pi_b):
    p_lo, p_hi = pi_b
    hp_lo, hp_hi = p_lo / 2, p_hi / 2
    s_cache = {}
    for x in range(1, n + 1):
        a_lo = Fraction(j * x, 4 * n) * p_lo
        a_hi = Fraction(j * x, 4 * n) * p_hi
        s1_lo, s1_hi = sin_iv_point(a_lo, 22)
        s2_lo, s2_hi = sin_iv_point(a_hi, 22)
        lo = min(s1_lo, s2_lo)
        hi = max(s1_hi, s2_hi)
        if a_lo <= hp_hi and a_hi >= hp_lo:
            hi = Fraction(1)
        s_cache[x] = outward_round(lo, hi, 10**18)
    out = []
    for L in parts:
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
            continue
        m = len(L) // 2
        plo, phi = Fraction(1), Fraction(1)
        for x in L:
            slo, shi = s_cache[x]
            cands = (plo * slo, plo * shi, phi * slo, phi * shi)
            plo, phi = outward_round(min(cands), max(cands), 10**18)
        scale = Fraction(n, z_L(L)) * ((-4) ** m)
        out.append((scale * plo, scale * phi) if scale >= 0 else (scale * phi, scale * plo))
    return out


def verify_arm1_unb(arm, pi_b):
    n, m = arm["n"], arm["m"]
    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    z_parts = [z_L(L) for L in parts]
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    z_prefs = [z_L(B) for B in prefs]
    y_bv = [Fraction(*q) for q in arm["y_bv_unsc"]]
    y_ch = Fraction(*arm["y_ch_unsc"])
    y_r1 = Fraction(*arm["y_r1"])
    y_r3 = Fraction(*arm["y_r3"])
    rem_cache = {rem: [(R, z_L(R)) for R in partitions(rem)] for rem in range(n - m, n)}
    base_ow = [y_bv[0] + y_ch * lam[i] for i in range(len(parts))]
    for r in range(1, len(prefs)):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]; zB = z_prefs[r]; rem = n - sum(B)
        for R, zR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                base_ow[idx] += yr * (z_parts[idx] // (zB * zR))
    c1_iv = pouly_iv_table(parts, n, 1, pi_b)
    c3_iv = pouly_iv_table(parts, n, 3, pi_b)
    c5_iv = pouly_iv_table(parts, n, 5, pi_b)
    ub = (y_bv[0] - y_ch) * Fraction(1, n)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_parts[i])
        r1_lo = y_r1 * (c1_iv[i][0] if y_r1 >= 0 else c1_iv[i][1])
        r1_hi = y_r1 * (c1_iv[i][1] if y_r1 >= 0 else c1_iv[i][0])
        r3_lo = y_r3 * (c3_iv[i][0] if y_r3 >= 0 else c3_iv[i][1])
        r3_hi = y_r3 * (c3_iv[i][1] if y_r3 >= 0 else c3_iv[i][0])
        lhs_lo = wi * base_ow[i] + r1_lo + r3_lo
        lhs_hi = wi * base_ow[i] + r1_hi + r3_hi
        assert lhs_lo >= c5_iv[i][1], f"Arm 1 unbounded dual violated at {parts[i]}"
        ub += lhs_hi - c5_iv[i][0]
    tgt = Fraction(*arm["target_ub"])
    assert ub < tgt, f"Arm 1 ub {float(ub)} >= {tgt}"
    print(f"[GREEN] arm1_n27_m13_unb_3mode_R5 ({len(parts)-1}/{len(parts)-1} duals >= 0, M=inf): 27*R(5) <= {float(ub):+.10f} < {tgt}")


def verify_box_arm(name, arm, pi_b, is_3mode, cache):
    n, m = arm["n"], arm["m"]
    M_frac = Fraction(*arm["M"])
    if (n, m) not in cache:
        parts = list(partitions(n))
        p_idx = {L: i for i, L in enumerate(parts)}
        w = [Fraction(1, z_L(L)) for L in parts]
        lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
        prefs = [()]
        for s in range(1, m + 1):
            prefs.extend(partitions(s))
        rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
        c1 = pouly_iv_table(parts, n, 1, pi_b)
        c3 = pouly_iv_table(parts, n, 3, pi_b)
        cache[(n, m)] = (parts, p_idx, w, lam, prefs, rem_cache, c1, c3, None)
    parts, p_idx, w, lam, prefs, rem_cache, c1_iv, c3_iv, c5_iv = cache[(n, m)]
    if is_3mode and c5_iv is None:
        c5_iv = pouly_iv_table(parts, n, 5, pi_b)
        cache[(n, m)] = (parts, p_idx, w, lam, prefs, rem_cache, c1_iv, c3_iv, c5_iv)

    y_bv = [Fraction(*q) for q in arm["y_bv_scaled"]]
    y_ch = Fraction(*arm["y_ch_scaled"])
    y_r1 = Fraction(*arm["y_r1"])
    y_r3 = Fraction(*arm["y_r3"]) if is_3mode else Fraction(0)
    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        at_y[i] = w[i] * y_bv[0] + (n * w[i] * lam[i]) * y_ch
    for r in range(1, len(prefs)):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]; rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                at_y[idx] += yr * wR

    c_obj = c5_iv if is_3mode else c3_iv
    ub = y_bv[0] * Fraction(1, n) - y_ch
    Mm1 = M_frac - Fraction(1)
    for i in range(1, len(parts)):
        r1_lo = y_r1 * (c1_iv[i][0] if y_r1 >= 0 else c1_iv[i][1])
        r1_hi = y_r1 * (c1_iv[i][1] if y_r1 >= 0 else c1_iv[i][0])
        r3_lo = y_r3 * (c3_iv[i][0] if y_r3 >= 0 else c3_iv[i][1]) if is_3mode else Fraction(0)
        r3_hi = y_r3 * (c3_iv[i][1] if y_r3 >= 0 else c3_iv[i][0]) if is_3mode else Fraction(0)
        rc_lo = c_obj[i][0] - (at_y[i] + r1_hi + r3_hi)
        rc_hi = c_obj[i][1] - (at_y[i] + r1_lo + r3_lo)
        v1 = Mm1 * rc_hi if rc_hi > 0 else Fraction(0)
        v2 = -rc_lo if rc_lo < 0 else Fraction(0)
        ub += v1 if v1 >= v2 else v2
    tgt = Fraction(*arm["target_ub"])
    assert ub < tgt, f"{name} ub {float(ub):.10f} >= {tgt}"
    lbl = "R(5)" if is_3mode else "R(3)"
    print(f"[GREEN] {name} (p={len(parts)}, M={M_frac}): {n}*{lbl} <= {float(ub):+.10f} < {tgt}")


def verify_all(data):
    pi_b = pi_iv(24)
    verify_arm1_unb(data["arm1_n27_m13_unb_3mode_R5"], pi_b)
    cache = {}
    verify_box_arm("arm2_n29_m14_M20_3mode_R5", data["arm2_n29_m14_M20_3mode_R5"], pi_b, True, cache)
    verify_box_arm("arm3_n31_m15_M20_3mode_R5", data["arm3_n31_m15_M20_3mode_R5"], pi_b, True, cache)
    verify_box_arm("arm4_n33_m16_M20_3mode_R5", data["arm4_n33_m16_M20_3mode_R5"], pi_b, True, cache)
    verify_box_arm("arm5_n33_m16_M33645_2mode_R3", data["arm5_n33_m16_M33645_2mode_R3"], pi_b, False, cache)


def main() -> int:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r26_3mode_R5_ladder_exact.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))
    if "--red1" in sys.argv:
        data["arm1_n27_m13_unb_3mode_R5"]["y_bv_unsc"][0][0] -= data["arm1_n27_m13_unb_3mode_R5"]["y_bv_unsc"][0][1]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        data["arm4_n33_m16_M20_3mode_R5"]["target_ub"] = [-7, 20]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red3" in sys.argv:
        data["arm5_n33_m16_M33645_2mode_R3"]["target_ub"] = [-7, 20]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED3 EXPECTED FAIL] {e}")
            return 1
        return 0
    verify_all(data)
    print(f"[ALL 5 3-MODE R(5) LADDER + n=33 LICHTMAN ARMS PASSED IN {time.time()-t0:.2f}s!]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
