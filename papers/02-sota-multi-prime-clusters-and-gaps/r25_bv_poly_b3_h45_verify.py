#!/usr/bin/env python3
"""Standalone stdlib-only pure-rational verifier for Round 25 Smooth Polynomial B_3
Pure-1965-BV H_4 and H_5 world records (r25_bv_poly_b3_h45_records.json).

Checks (zero mpmath, zero floats):
1. Pure-1965-BV enlarged-simplex inequalities (Polymath8b Thm. 3.12, rho = 1/4):
   - 2 * rho * (1 + eps) < 1
   - Q_lo > 4 * m (strictly < 4 * m on _RED control)
2. Pure-rational artanh Rosser-Schoenfeld (1962) Theorem 1 prime-count bounds:
   - pi(Q) > Q / (log(Q) - 1/2) (Q >= 67)
   - pi(k) < k / (log(k) - 3/2) (k >= 67)
   - pi(Q) - pi(k) > k, with even k and even Q giving standalone diameter <= Q - k - 2.
3. Built-in `--red1` (tighten Q downward by step -> RS62 fails) and `--red2` (inflate target -> Q_lo fails).
"""
import json
import os
import sys
from fractions import Fraction


def artanh_bounds(z: Fraction, n_terms: int = 24):
    assert 0 <= z < 1
    z2 = z * z
    zp = z
    lo = Fraction(0)
    for j in range(n_terms):
        lo += zp / (2 * j + 1)
        zp *= z2
    hi = lo + zp / ((2 * n_terms + 1) * (1 - z2))
    return lo, hi


def log_bounds_int(n: int):
    assert n >= 2
    e = n.bit_length() - 1
    while 3 * n < 2 * (1 << e):
        e -= 1
    while 3 * n > 4 * (1 << e):
        e += 1
    ln2_lo, ln2_hi = artanh_bounds(Fraction(1, 3), 24)
    ln2_lo *= 2
    ln2_hi *= 2
    num = n - (1 << e)
    den = n + (1 << e)
    if num >= 0:
        r_lo, r_hi = artanh_bounds(Fraction(num, den), 20)
        return e * ln2_lo + 2 * r_lo, e * ln2_hi + 2 * r_hi
    r_lo, r_hi = artanh_bounds(Fraction(-num, den), 20)
    return e * ln2_lo - 2 * r_hi, e * ln2_hi - 2 * r_lo


def check_rs62(k: int, Q: int) -> Fraction:
    assert k >= 67 and Q > k
    assert k % 2 == 0 and Q % 2 == 0
    lk_lo, _ = log_bounds_int(k)
    _, lq_hi = log_bounds_int(Q)
    assert lk_lo > Fraction(3, 2) and lq_hi > Fraction(1, 2)
    pi_k_ub = Fraction(k) / (lk_lo - Fraction(3, 2))
    pi_Q_lb = Fraction(Q) / (lq_hi - Fraction(1, 2))
    slack = pi_Q_lb - pi_k_ub - Fraction(k)
    return slack


def verify(data: dict) -> None:
    recs = data["records"]
    n_red = 0
    for name, rec in recs.items():
        k = int(rec["k"])
        m = int(rec["m"])
        eps = Fraction(*rec["eps"])
        rho = Fraction(*rec["rho"])
        assert rho == Fraction(1, 4)
        assert 2 * rho * (1 + eps) < 1
        tq = Fraction(int(rec["target_Q"]))
        assert tq == 4 * m
        q_lo = Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"]))
        is_red = name.endswith("_RED")
        if is_red:
            n_red += 1
            assert q_lo < tq, f"RED control {name} passed unexpectedly: {q_lo} >= {tq}"
            print(f"[RED PASS] {name:14s}: k={k:10d} Q_lo={q_lo} < {tq}")
        else:
            assert q_lo > tq, f"{name} failed: {q_lo} <= {tq}"
            Q = int(rec["rs62_Q"])
            diam = int(rec["standalone_diam"])
            assert diam == Q - k - 2
            slack = check_rs62(k, Q)
            assert slack > 0, f"{name}: RS62 failed at Q={Q}: slack={slack}"
            print(f"[GREEN]    {name:14s}: k={k:10d} Q_lo={float(q_lo):.10f} > {tq} | RS62 Q={Q:,} diam={diam:,} (slack +{float(slack):.1f})")
    assert n_red >= 1


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r25_bv_poly_b3_h45_records.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))

    if "--red1" in sys.argv:
        # Tightening Q by -500,000 on BV_PB3_H4 must fail RS62!
        data["records"]["BV_PB3_H4"]["rs62_Q"] -= 500000
        data["records"]["BV_PB3_H4"]["standalone_diam"] -= 500000
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        # Dropping Q_lo by -1/100 on BV_PB3_H5 must fail Q_lo > 20!
        data["records"]["BV_PB3_H5"]["Q_lo_num"] -= 10**8
        try:
            verify(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0

    verify(data)
    print("[ALL PURE-1965-BV H4/H5 B_3 CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
