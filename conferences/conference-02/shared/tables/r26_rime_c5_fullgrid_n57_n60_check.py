#!/usr/bin/env python3
"""
Standalone zero-dependency, zero-float, pure-Fraction verifier for Round 26 Suite 2:
  r26_rime_c5_fullgrid_n57_n60.json

Independently certifies 4 EXACT FULL-GRID (zero quotient loss!) middle-band Type II + Pouly R(1)=0
dual exclusion certificates using ONLY Python stdlib (fractions.Fraction, json, math.factorial):
  Arm 1 (C5C_N60_CLOSED): Full P_60 (p(60)=966,467), m=30, [15,21] ([1/4,7/20] closed), R1 <= -2/5.
  Arm 2 (C5C_N60_OPEN):   Full P_60 (p(60)=966,467), m=30, [16,20] (strict open (1/4,7/20)), R1 <= -3/10.
  Arm 3 (C5C_N57_CLOSED): Full P_57 (p(57)=614,154), m=28, [15,21] ([5/19,7/19] closed), R1 <= -9/20.
  Arm 4 (C5C_N57_OPEN):   Full P_57 (p(57)=614,154), m=28, [16,20] (strict open (5/19,7/19)), R1 <= -1/3.

Usage:
  python3 -I r26_rime_c5_fullgrid_n57_n60_check.py
  python3 -I r26_rime_c5_fullgrid_n57_n60_check.py --red arm1|arm2|arm3|arm4
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from fractions import Fraction


def atan_bracket(x: Fraction, n_odd_terms: int = 14) -> tuple[Fraction, Fraction]:
    s = Fraction(0); x2 = x * x; p = x
    for k in range(2 * n_odd_terms):
        term = p / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p *= x2
    return s, s + p / (4 * n_odd_terms + 1)


def round_outward(lo: Fraction, hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    q_lo = (lo.numerator * scale) // lo.denominator
    q_hi = -((-hi.numerator * scale) // hi.denominator)
    r_lo = Fraction(q_lo, scale); r_hi = Fraction(q_hi, scale)
    assert r_lo <= lo <= hi <= r_hi
    return r_lo, r_hi


def pi_bracket() -> tuple[Fraction, Fraction]:
    a5_lo, a5_hi = atan_bracket(Fraction(1, 5), 14)
    a239_lo, a239_hi = atan_bracket(Fraction(1, 239), 6)
    return round_outward(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10 ** 14)


def sin_bracket_point(x: Fraction, n_pairs: int = 8) -> tuple[Fraction, Fraction]:
    assert Fraction(0) <= x <= Fraction(2)
    if x == 0: return Fraction(0), Fraction(0)
    s = Fraction(0); x2 = x * x; term = x
    for k in range(2 * n_pairs):
        s = s + term if k % 2 == 0 else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    return s, s + term


def sin_iv(x_lo: Fraction, x_hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    lo, _ = sin_bracket_point(x_lo)
    _, hi = sin_bracket_point(x_hi)
    return round_outward(lo, hi, scale)


def mul_iv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction], scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return round_outward(min(p), max(p), scale)


def cycle_weight_frac(L: tuple[int, ...]) -> Fraction:
    c = Counter(L)
    d = 1
    for p, cnt in c.items():
        d *= (p ** cnt) * math.factorial(cnt)
    return Fraction(1, d)


def sub_multiset_counts(part: tuple[int, ...], max_sum: int) -> dict[tuple[int, ...], int]:
    items = sorted(Counter(part).items(), reverse=True)
    res: dict[tuple[int, ...], int] = {}
    def rec(idx: int, cur_sum: int, cur_tuple: tuple[int, ...], mult: int) -> None:
        if idx == len(items):
            res[cur_tuple] = mult
            return
        val, cnt = items[idx]
        max_k = min(cnt, (max_sum - cur_sum) // val)
        comb = 1
        for k in range(max_k + 1):
            if k > 0:
                comb = comb * (cnt - k + 1) // k
            rec(idx + 1, cur_sum + k * val, cur_tuple + (val,) * k, mult * comb)
    rec(0, 0, (), 1)
    return res


def exact_R1_intervals(parts, w, n: int, pi_iv):
    s_iv = {p: sin_iv(pi_iv[0] * Fraction(p, 4 * n), pi_iv[1] * Fraction(p, 4 * n)) for p in range(1, n + 1)}
    out = []
    for i, L in enumerate(parts):
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
        else:
            m = len(L) // 2
            prod = (Fraction(1), Fraction(1))
            for p in L:
                prod = mul_iv(prod, s_iv[p])
            coeff = Fraction(n) * w[i] * Fraction((-4) ** m)
            out.append((coeff * prod[0], coeff * prod[1]) if coeff >= 0 else (coeff * prod[1], coeff * prod[0]))
    return out


def verify_c5_arm(arm: dict, pi_iv, red: bool = False) -> None:
    label = str(arm["label"])
    n, m, lo, hi = int(arm["n"]), int(arm["m"]), int(arm["lo"]), int(arm["hi"])
    mask = (1 << (hi + 1)) - 1
    target_mask = ((1 << (hi - lo + 1)) - 1) << lo

    free_parts: list[tuple[int, ...]] = []
    def dfs(rem: int, max_p: int, bits: int, cur: tuple[int, ...]) -> None:
        if rem == 0:
            free_parts.append(cur)
            return
        for p in range(min(rem, max_p), 0, -1):
            if p <= hi:
                nbits = (bits | (bits << p)) & mask
                if nbits & target_mask:
                    continue
            else:
                nbits = bits
            dfs(rem - p, p, nbits, cur + (p,))
    dfs(n, n, 1, ())

    prefs: list[tuple[int, ...]] = [()]
    def dfs_b(cur_sum: int, max_p: int, bits: int, cur: tuple[int, ...]) -> None:
        for p in range(min(m - cur_sum, max_p), 0, -1):
            if p <= hi:
                nbits = (bits | (bits << p)) & mask
                if nbits & target_mask:
                    continue
            else:
                nbits = bits
            nxt = cur + (p,)
            prefs.append(nxt)
            if cur_sum + p < m:
                dfs_b(cur_sum + p, p, nbits, nxt)
    dfs_b(0, m, 1, ())

    assert len(free_parts) == int(arm["num_free_parts"])
    assert len(prefs) == int(arm["num_active_prefs"])
    w = [cycle_weight_frac(L) for L in free_parts]
    pref_idx = {b: i for i, b in enumerate(prefs)}
    idx_prime = free_parts.index((n,))
    R1_iv = exact_R1_intervals(free_parts, w, n, pi_iv)
    assert R1_iv[idx_prime] == (Fraction(0), Fraction(0))

    y = [Fraction(int(v[0]), int(v[1])) for v in arm["y_exact"]]
    assert len(y) == len(prefs)
    if red:
        y[0] -= Fraction(1, 10)

    ub = w[idx_prime] * y[pref_idx[()]]
    for j in range(len(free_parts)):
        if j == idx_prime:
            continue
        sub = sub_multiset_counts(free_parts[j], m)
        aty = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items() if b in pref_idx)
        c_lo, c_hi = R1_iv[j]
        assert c_hi <= aty, f"{label} FAIL: dual violated at {free_parts[j]}: c_hi={float(c_hi):+.8f} > aty={float(aty):+.8f}"
        ub += aty - c_lo

    target_ub = Fraction(int(arm["target_ub"][0]), int(arm["target_ub"][1]))
    assert ub < target_ub, f"{label} FAIL: UB={float(ub):+.8f} not < {target_ub}"
    print(f"{label:15s} PASS (EXACT FULL P_{n}): {len(free_parts)-1}/{len(free_parts)-1} dual ineqs verified "
          f"(Type II [{lo},{hi}]) => R1 <= {float(ub):+.8f} < {target_ub} (ZERO upper cap!).")


def main() -> None:
    red_mode = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--red":
        red_mode = args[1].lower()
        if red_mode not in ("arm1", "arm2", "arm3", "arm4"):
            print("Usage: python3 -I r26_rime_c5_fullgrid_n57_n60_check.py [--red arm1|arm2|arm3|arm4]", file=sys.stderr)
            sys.exit(2)
    elif len(args) != 0:
        print("Usage: python3 -I r26_rime_c5_fullgrid_n57_n60_check.py [--red arm1|arm2|arm3|arm4]", file=sys.stderr)
        sys.exit(2)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "r26_rime_c5_fullgrid_n57_n60.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    pi_iv = pi_bracket()
    arm_keys = {
        "arm1": "arm1_n60_closed",
        "arm2": "arm2_n60_open",
        "arm3": "arm3_n57_closed",
        "arm4": "arm4_n57_open",
    }
    try:
        if red_mode is not None:
            verify_c5_arm(data[arm_keys[red_mode]], pi_iv, red=True)
        else:
            for k in ("arm1", "arm2", "arm3", "arm4"):
                verify_c5_arm(data[arm_keys[k]], pi_iv, red=False)
            print("\nALL FOUR EXACT FULL-GRID C5 ARMS (n=57, n=60 CLOSED & OPEN) VERIFIED GREEN.")
    except AssertionError as e:
        print(f"VERIFICATION FAILED (expected under --red): {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
