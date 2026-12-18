#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for Round 27 Track (1B)
6-arm Zero-Chowla Unbounded (M = infinity) & n = 35 3-Mode Odd-Pouly R(5) Ladder
(r27_pouly_noch_n35_exact.json).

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


def verify_unb_arm(name: str, arm: dict, pi_b, corrupt_dual: bool = False):
    n, m = arm["n"], arm["m"]
    use_ch = arm["use_chowla"]
    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    z_parts = [z_L(L) for L in parts]
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    z_prefs = [z_L(B) for B in prefs]
    nbv = len(prefs)

    y_bv = [Fraction(*q) for q in arm["y_bv_unsc"]]
    y_ch = Fraction(*arm["y_ch_unsc"])
    y_r1 = Fraction(*arm["y_r1"])
    y_r3 = Fraction(*arm["y_r3"])
    if not use_ch and y_ch != 0:
        raise AssertionError(f"{name}: ZERO-CHOWLA arm has nonzero y_ch={y_ch}!")
    if corrupt_dual:
        y_bv[0] -= Fraction(1, 2)

    base_ow = [y_bv[0] + y_ch * lam[i] for i in range(len(parts))]
    rem_cache = {rem: [(R, z_L(R)) for R in partitions(rem)] for rem in range(n - m, n)}
    for r in range(1, nbv):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        zB = z_prefs[r]
        rem = n - sum(B)
        for R, zR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                base_ow[idx] += yr * (z_parts[idx] // (zB * zR))

    c1_iv = pouly_iv_table(parts, n, 1, pi_b)
    c3_iv = pouly_iv_table(parts, n, 3, pi_b)
    c5_iv = pouly_iv_table(parts, n, 5, pi_b)

    ub_qq = (y_bv[0] - y_ch) * Fraction(1, n)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_parts[i])
        r1_lo = y_r1 * (c1_iv[i][0] if y_r1 >= 0 else c1_iv[i][1])
        r1_hi = y_r1 * (c1_iv[i][1] if y_r1 >= 0 else c1_iv[i][0])
        r3_lo = y_r3 * (c3_iv[i][0] if y_r3 >= 0 else c3_iv[i][1])
        r3_hi = y_r3 * (c3_iv[i][1] if y_r3 >= 0 else c3_iv[i][0])
        lhs_lo = wi * base_ow[i] + r1_lo + r3_lo
        lhs_hi = wi * base_ow[i] + r1_hi + r3_hi
        if lhs_lo < c5_iv[i][1]:
            raise AssertionError(f"{name}: UNBOUNDED dual inequality violated at L={parts[i]}")
        ub_qq += lhs_hi - c5_iv[i][0]

    tgt = Fraction(*arm["target_ub"])
    if ub_qq >= tgt:
        raise AssertionError(f"{name}: ub_qq={float(ub_qq):+.10f} not < target {tgt}")
    tag = "+Ch" if use_ch else "NO-Chowla"
    print(f"  [PASS] {name} (n={n}, m={m}, {tag}, M=INF, {len(parts)-1}/{len(parts)-1} duals >= 0): {n}*R(5) <= {float(ub_qq):+.8f} < {tgt}")


def verify_box_arm(name: str, arm: dict, pi_b, flip_r3: bool = False):
    n, m = arm["n"], arm["m"]
    use_ch = arm["use_chowla"]
    M = Fraction(*arm["M"])
    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    nbv = len(prefs)

    y_bv = [Fraction(*q) for q in arm["y_bv_scaled"]]
    y_ch = Fraction(*arm["y_ch_scaled"])
    y_r1 = Fraction(*arm["y_r1"])
    y_r3 = Fraction(*arm["y_r3"])
    if not use_ch and y_ch != 0:
        raise AssertionError(f"{name}: ZERO-CHOWLA arm has nonzero y_ch={y_ch}!")
    if flip_r3:
        y_r3 = -y_r3

    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_L(parts[i]))
        at_y[i] = wi * y_bv[0] + (n * wi * lam[i]) * y_ch
    rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
    for r in range(1, nbv):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                at_y[idx] += yr * wR

    c1_iv = pouly_iv_table(parts, n, 1, pi_b)
    c3_iv = pouly_iv_table(parts, n, 3, pi_b)
    c5_iv = pouly_iv_table(parts, n, 5, pi_b)
    ub_qq = y_bv[0] * Fraction(1, n) - y_ch
    Mm1 = M - Fraction(1)
    for i in range(1, len(parts)):
        r1_lo = y_r1 * (c1_iv[i][0] if y_r1 >= 0 else c1_iv[i][1])
        r1_hi = y_r1 * (c1_iv[i][1] if y_r1 >= 0 else c1_iv[i][0])
        r3_lo = y_r3 * (c3_iv[i][0] if y_r3 >= 0 else c3_iv[i][1])
        r3_hi = y_r3 * (c3_iv[i][1] if y_r3 >= 0 else c3_iv[i][0])
        rc_lo = c5_iv[i][0] - (at_y[i] + r1_hi + r3_hi)
        rc_hi = c5_iv[i][1] - (at_y[i] + r1_lo + r3_lo)
        v1 = Mm1 * rc_hi if rc_hi > 0 else Fraction(0)
        v2 = -rc_lo if rc_lo < 0 else Fraction(0)
        ub_qq += v1 if v1 >= v2 else v2

    tgt = Fraction(*arm["target_ub"])
    if ub_qq >= tgt:
        raise AssertionError(f"{name}: ub_qq={float(ub_qq):+.10f} not < target {tgt}")
    tag = "+Ch" if use_ch else "NO-Chowla"
    print(f"  [PASS] {name} (n={n}, m={m}, {tag}, M={M}, {len(parts)} parts): {n}*R(5) <= {float(ub_qq):+.8f} < {tgt}")


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r27_pouly_noch_n35_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    pi_b = pi_iv(24)
    print("=== r27_pouly_noch_n35_exact verifier (STDLIB-ONLY, ZERO-FLOAT) ===")
    keys = list(data.keys())
    for idx, k in enumerate(keys):
        arm = dict(data[k])
        if red3 and idx == len(keys) - 1:
            arm["target_ub"] = [-10, 1]  # impossible bound -10 -> MUST FAIL!
        if arm["kind"] == "unb_3mode":
            verify_unb_arm(k, arm, pi_b, corrupt_dual=(red1 and idx == 0))
            if red2 and idx == 1:
                # Corrupt y_r3 sign on Arm 2 -> violates unbounded dual!
                arm2 = dict(arm)
                arm2["y_r3"] = [-arm["y_r3"][0], arm["y_r3"][1]]
                verify_unb_arm(k + "_red2", arm2, pi_b)
        else:
            verify_box_arm(k, arm, pi_b, flip_r3=(red2 and idx == len(keys) - 1))
    print(f"ALL {len(keys)} ARMS CERTIFIED ZERO-FLOAT IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"VERIFICATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
