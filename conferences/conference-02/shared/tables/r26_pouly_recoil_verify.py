#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for the Round 26 Track (1)
8-arm Odd-Pouly Spectral Recoil certificate (r26_pouly_recoil_exact.json):

  - Arm 1 (n=25, m=12 strict-half, UNBOUNDED a >= 0, BV=0 + Chowla=0 + R(1)=0):
      exact 1,957/1,957 QQ dual proving 25*R(3) <= -0.04277 < -1/25 (shifting the
      unbounded strict-half crossing from n=25 up to n=27!).
  - Arm 2 (n=27, m=13 strict-half, M = 6):
      exact box-cap QQ dual over 3,010 partitions proving 27*R(3) <= -0.07038 < -7/100.
  - Arm 3a (n=29, m=14 strict-half, M = 5):
      exact box-cap QQ dual over 4,565 partitions proving 29*R(3) <= -0.04765 < -9/200.
  - Arm 3b (n=29, m=14 strict-half, M = 6729/2000 = 3.3645 [Lichtman 2025 cap]):
      exact box-cap QQ dual over 4,565 partitions proving 29*R(3) <= -0.59934 < -11/20.
  - Arm 3c (n=31, m=15 strict-half, M = 4):
      exact box-cap QQ dual over 6,842 partitions proving 31*R(3) <= -0.14316 < -1/10.
  - Arm 3d (n=31, m=15 strict-half, M = 6729/2000 = 3.3645 [Lichtman 2025 cap]):
      exact box-cap QQ dual over 6,842 partitions proving 31*R(3) <= -0.4571 < -9/20.
  - Arm 4a & 4b (n=29, m=13 sub-half gamma=13/29=0.4483, M = 2):
      exact box-cap QQ duals over 4,565 partitions proving
      29*R(3) <= -1.197 < -11/10 AND 29*R(5) <= -6.334 < -63/10.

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


def verify_unb_arm(arm: dict, pi_b):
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
    assert len(y_bv) == len(prefs)

    rem_cache = {rem: [(R, z_L(R)) for R in partitions(rem)] for rem in range(n - m, n)}
    base_ow = [y_bv[0] + y_ch * lam[i] for i in range(len(parts))]
    for r in range(1, len(prefs)):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        zB = z_prefs[r]
        rem = n - sum(B)
        for R, zR in rem_cache[rem]:
            L = tuple(sorted(B + R, reverse=True))
            idx = p_idx[L]
            if idx > 0:
                base_ow[idx] += yr * (z_parts[idx] // (zB * zR))

    c1_iv = pouly_iv_table(parts, n, 1, pi_b)
    c3_iv = pouly_iv_table(parts, n, 3, pi_b)
    ub = (y_bv[0] - y_ch) * Fraction(1, n)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_parts[i])
        c1_lo, c1_hi = c1_iv[i]
        r1_lo = y_r1 * c1_lo if y_r1 >= 0 else y_r1 * c1_hi
        r1_hi = y_r1 * c1_hi if y_r1 >= 0 else y_r1 * c1_lo
        lhs_lo = wi * base_ow[i] + r1_lo
        lhs_hi = wi * base_ow[i] + r1_hi
        assert lhs_lo >= c3_iv[i][1], f"Arm 1 unbounded dual violated at partition {parts[i]}"
        ub += lhs_hi - c3_iv[i][0]
    tgt = Fraction(*arm["target_ub"])
    assert ub < tgt, f"Arm 1 ub {float(ub):.10f} >= {tgt}"
    print(f"[GREEN] arm1_n{n}_m{m}_unb_R3 ({len(parts)-1}/{len(parts)-1} duals >= 0): {n}*R(3) <= {float(ub):+.10f} < {tgt}")


def verify_box_arm(name: str, arm: dict, pi_b, grid_cache: dict):
    n, m, j_obj = arm["n"], arm["m"], arm["j"]
    M_frac = Fraction(*arm["M"])
    if (n, m) not in grid_cache:
        parts = list(partitions(n))
        p_idx = {L: i for i, L in enumerate(parts)}
        w = [Fraction(1, z_L(L)) for L in parts]
        lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
        prefs = [()]
        for s in range(1, m + 1):
            prefs.extend(partitions(s))
        rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
        c1_iv = pouly_iv_table(parts, n, 1, pi_b)
        grid_cache[(n, m)] = (parts, p_idx, w, lam, prefs, rem_cache, c1_iv, {})
    parts, p_idx, w, lam, prefs, rem_cache, c1_iv, cj_cache = grid_cache[(n, m)]
    if j_obj not in cj_cache:
        cj_cache[j_obj] = pouly_iv_table(parts, n, j_obj, pi_b)
    cj_iv = cj_cache[j_obj]

    y_bv = [Fraction(*q) for q in arm["y_bv_scaled"]]
    y_ch = Fraction(*arm["y_ch_scaled"])
    y_r1 = Fraction(*arm["y_r1"])
    assert len(y_bv) == len(prefs)

    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        at_y[i] = w[i] * y_bv[0] + (n * w[i] * lam[i]) * y_ch
    for r in range(1, len(prefs)):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            L = tuple(sorted(B + R, reverse=True))
            idx = p_idx[L]
            if idx > 0:
                at_y[idx] += yr * wR

    ub = y_bv[0] * Fraction(1, n) - y_ch
    Mm1 = M_frac - Fraction(1)
    for i in range(1, len(parts)):
        c1_lo, c1_hi = c1_iv[i]
        r1_lo = y_r1 * c1_lo if y_r1 >= 0 else y_r1 * c1_hi
        r1_hi = y_r1 * c1_hi if y_r1 >= 0 else y_r1 * c1_lo
        rc_lo = cj_iv[i][0] - (at_y[i] + r1_hi)
        rc_hi = cj_iv[i][1] - (at_y[i] + r1_lo)
        v1 = Mm1 * rc_hi if rc_hi > 0 else Fraction(0)
        v2 = -rc_lo if rc_lo < 0 else Fraction(0)
        ub += v1 if v1 >= v2 else v2
    tgt = Fraction(*arm["target_ub"])
    assert ub < tgt, f"{name} ub {float(ub):.10f} >= {tgt}"
    print(f"[GREEN] {name} (p={len(parts)}, M={M_frac}): {n}*R({j_obj}) <= {float(ub):+.10f} < {tgt}")


def verify_all(data: dict):
    pi_b = pi_iv(24)
    verify_unb_arm(data["arm1_n25_m12_unb_R3_dual"], pi_b)
    grid_cache = {}
    for key in (
        "arm2_n27_m13_M6_R3_dual",
        "arm3a_n29_m14_M5_R3_dual",
        "arm3b_n29_m14_M33645_R3_dual",
        "arm3c_n31_m15_M4_R3_dual",
        "arm3d_n31_m15_M33645_R3_dual",
        "arm4a_n29_m13_M2_R3_dual",
        "arm4b_n29_m13_M2_R5_dual",
    ):
        verify_box_arm(key, data[key], pi_b, grid_cache)


def main() -> int:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r26_pouly_recoil_exact.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))

    if "--red1" in sys.argv:
        data["arm1_n25_m12_unb_R3_dual"]["y_bv_unsc"][0][0] -= data["arm1_n25_m12_unb_R3_dual"]["y_bv_unsc"][0][1]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        data["arm3d_n31_m15_M33645_R3_dual"]["target_ub"] = [-1, 2]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red3" in sys.argv:
        data["arm4b_n29_m13_M2_R5_dual"]["target_ub"] = [-64, 10]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED3 EXPECTED FAIL] {e}")
            return 1
        return 0

    verify_all(data)
    print(f"[ALL 8 ZERO-FLOAT POULY RECOIL ARMS PASSED IN {time.time()-t0:.2f}s!]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
