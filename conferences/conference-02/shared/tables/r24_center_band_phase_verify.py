#!/usr/bin/env python3
"""Standalone zero-float pure-Fraction verifier for Round 24 Symmetric Center-Band Type II
Three-Way Phase Transition at n = 25, [12/25, 13/25] (middle-25th, delta = 1/50, BV m = 12):
  Arm 1 (CB25a): Primal prime-free witness (250 free parts, 195/195 BV rows == 0, a(25) == 0, 0 <= a <= 12).
  Arm 2 (CB25b): Zero-sign-flip M = 2 dual proving a(25) >= 1/5 (+0.21834).
  Arm 3 (CB25c): Unbounded (a >= 0) Pouly R(1) dual proving n * R(1) <= -3/5 (-0.63950).

Usage:
  python3 -I r24_center_band_phase_verify.py                     # full green check
  python3 -I r24_center_band_phase_verify.py --red cb25a         # red control 1 (exit 1)
  python3 -I r24_center_band_phase_verify.py --red cb25b         # red control 2 (exit 1)
  python3 -I r24_center_band_phase_verify.py --red cb25c         # red control 3 (exit 1)
"""
import json, math, os, sys
from collections import Counter
from fractions import Fraction


def partitions(n, max_v=None):
    if max_v is None: max_v = n
    if n == 0: yield (); return
    for v in range(min(n, max_v), 0, -1):
        for rest in partitions(n - v, v): yield (v,) + rest


def z_L(L):
    c = Counter(L); res = 1
    for k, m in c.items(): res *= (k ** m) * math.factorial(m)
    return res


def mult_B_in_L(B, L):
    cB = Counter(B); cL = Counter(L); res = 1
    for k, m in cB.items():
        if cL[k] < m: return 0
        for i in range(m): res *= (cL[k] - i)
    return res


def has_subset_in(L, lo, hi):
    s = {0}
    for x in L: s = s | {v + x for v in s if v + x <= hi}
    return any(lo <= v <= hi for v in s)


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    lo_n = (lo.numerator * scale) // lo.denominator
    hi_n = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    r_lo, r_hi = Fraction(lo_n, scale), Fraction(hi_n, scale)
    assert r_lo <= lo and hi <= r_hi
    return r_lo, r_hi


def atan_iv(q: Fraction, terms: int):
    s = Fraction(0); q2 = q * q; p = q
    for k in range(terms):
        term = p / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p *= q2
    nxt = p / (2 * terms + 1)
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pi_iv():
    a1_lo, a1_hi = atan_iv(Fraction(1, 5), 14)
    a2_lo, a2_hi = atan_iv(Fraction(1, 239), 6)
    return outward_round(16 * a1_lo - 4 * a2_hi, 16 * a1_hi - 4 * a2_lo, 10**18)


def sin_iv_point(x: Fraction, terms: int = 12):
    s = Fraction(0); x2 = x * x; p = x; fact = 1
    for k in range(terms):
        term = p / fact
        s = s + term if k % 2 == 0 else s - term
        p *= x2
        fact *= (2 * k + 2) * (2 * k + 3)
    nxt = p / fact
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pouly_iv_table(parts, n: int, j: int, pi_bounds):
    p_lo, p_hi = pi_bounds
    half_pi_lo, half_pi_hi = p_lo / 2, p_hi / 2
    s_cache = {}
    for x in range(1, n + 1):
        a_lo = Fraction(j * x, 4 * n) * p_lo
        a_hi = Fraction(j * x, 4 * n) * p_hi
        slo1, shi1 = sin_iv_point(a_lo, 12)
        slo2, shi2 = sin_iv_point(a_hi, 12)
        lo, hi = min(slo1, slo2), max(shi1, shi2)
        if a_lo <= half_pi_hi and a_hi >= half_pi_lo:
            hi = Fraction(1)
        lo, hi = outward_round(lo, hi, 10**18)
        assert lo >= 0
        s_cache[x] = (lo, hi)
    out = []
    for L in parts:
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
            continue
        m = len(L) // 2
        plo, phi = Fraction(1), Fraction(1)
        for x in L:
            slo, shi = s_cache[x]
            plo, phi = outward_round(plo * slo, phi * shi, 10**18)
        scale = Fraction(n, z_L(L)) * ((-4) ** m)
        out.append((scale * plo, scale * phi) if scale >= 0 else (scale * phi, scale * plo))
    return out


def main():
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "r24_center_band_phase.json")) as fh:
        data = json.load(fh)

    n = int(data["n"])
    lo, hi = int(data["lo"]), int(data["hi"])
    all_parts = list(partitions(n))
    assert len(all_parts) == int(data["num_total_partitions"])
    free_parts = [L for L in all_parts if not has_subset_in(L, lo, hi)]
    Nf = len(free_parts)
    assert Nf == int(data["num_free_partitions"])
    w = [Fraction(1, z_L(L)) for L in free_parts]
    idx_p = free_parts.index((n,))
    prefs_set = {()}
    for L in free_parts:
        def gen_sub(idx, cur, s):
            prefs_set.add(tuple(sorted(cur, reverse=True)))
            for j in range(idx, len(L)):
                if s + L[j] < lo:
                    gen_sub(j + 1, cur + [L[j]], s + L[j])
        gen_sub(0, [], 0)
    prefs = sorted(prefs_set)
    R = len(prefs)
    assert R == int(data["num_bv_rows"])

    # Arm 1 (CB25a): exact primal a(25) == 0, 0 <= a <= 12, 195/195 BV rows == 0
    arm1 = data["arm1_cb25a_primal"]
    f1 = [Fraction(v) for v in arm1["nonbasic_vals"]]
    for col, num_s, den_s in arm1["basic_entries"]:
        f1[int(col)] = Fraction(int(num_s), int(den_s))
    if red_mode == "cb25a":
        f1[1] = f1[1] + Fraction(1, 50)
    assert f1[idx_p] == Fraction(-1), "CB25a: prime entry f(25) != -1"
    cap = Fraction(int(arm1["max_a_cap"]))
    for i, val in enumerate(f1):
        a_i = Fraction(1) + val
        assert Fraction(0) <= a_i <= cap, f"CB25a: a[{free_parts[i]}] = {a_i} out of [0, {cap}]"
    for B in prefs:
        s = sum(w[i] * mult_B_in_L(B, free_parts[i]) * f1[i] for i in range(Nf))
        assert s == Fraction(0), f"CB25a: BV prefix {B} nonzero: {s}"
    print(f"[GREEN] Arm 1 (CB25a primal, n={n}, [{lo},{hi}], {Nf} free parts): "
          f"a(25)==0, a in [0, {float(max(1+x for x in f1)):.6f}] <= {cap}, {R}/{R} BV eqs == 0!")

    # Arm 2 (CB25b): exact zero-sign-flip M = 2 dual proving a(25) >= 1/5
    arm2 = data["arm2_cb25b_m2_dual"]
    y2 = [Fraction(int(ns), int(ds)) for ns, ds in zip(arm2["y_num"], arm2["y_den"])]
    assert len(y2) == R
    s2 = [Fraction(0)] * Nf
    for r_i, B in enumerate(prefs):
        if y2[r_i] == 0:
            continue
        for c_i, L in enumerate(free_parts):
            m = mult_B_in_L(B, L)
            if m:
                s2[c_i] += y2[r_i] * w[c_i] * m
    assert s2[idx_p] > 0, "CB25b: s_p must be > 0"
    lb2 = Fraction(1) - sum(abs(s2[i]) for i in range(Nf) if i != idx_p) / s2[idx_p]
    target2 = Fraction(1, 4) if red_mode == "cb25b" else Fraction(*arm2["target_lb"])
    assert lb2 >= target2, f"CB25b: dual LB a(25) >= {float(lb2):.8f} < claimed target {target2}"
    print(f"[GREEN] Arm 2 (CB25b M=2 dual): exact a(25) >= {float(lb2):.8f} >= {target2}!")

    # Arm 3 (CB25c): exact unbounded (a >= 0) Pouly R(1) dual proving n*R(1) <= -3/5
    arm3 = data["arm3_cb25c_unb_pouly_dual"]
    y3 = [Fraction(int(ns), int(ds)) for ns, ds in zip(arm3["y_num"], arm3["y_den"])]
    assert len(y3) == R
    if red_mode == "cb25c":
        y3[0] = y3[0] - Fraction(1, 10)
    p_iv = pi_iv()
    c1_iv = pouly_iv_table(free_parts, n, 1, p_iv)
    s3 = [Fraction(0)] * Nf
    for r_i, B in enumerate(prefs):
        if y3[r_i] == 0:
            continue
        for c_i, L in enumerate(free_parts):
            m = mult_B_in_L(B, L)
            if m:
                s3[c_i] += y3[r_i] * w[c_i] * m
    ub3 = Fraction(0)
    for i in range(Nf):
        if i != idx_p:
            assert s3[i] >= c1_iv[i][1], (
                f"CB25c: dual feasibility violated at {free_parts[i]}: s={float(s3[i]):.8f} < c_hi={float(c1_iv[i][1]):.8f}"
            )
        ub3 += s3[i] - c1_iv[i][0]
    target3 = Fraction(*arm3["target_ub"])
    assert ub3 <= target3, f"CB25c: dual UB n*R(1) <= {float(ub3):+.8f} > claimed target {target3}"
    print(f"[GREEN] Arm 3 (CB25c unbounded Pouly R(1) dual): {Nf-1}/{Nf-1} inequalities >= c_hi, exact n*R(1) <= {float(ub3):+.8f} <= {target3}!")

    if red_mode is not None:
        raise AssertionError(f"RED mode {red_mode} unexpectedly passed!")
    print("ALL ZERO-FLOAT PURE-FRACTION CHECKS PASSED.")


if __name__ == "__main__":
    main()
