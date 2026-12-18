#!/usr/bin/env python3
"""Stdlib-only exact-rational verifier for Round 23 Smooth Polynomial B_3 Polymath8a D^(4) H_4..H_7 records.

Verifies with ZERO floating point and ZERO external libraries:
1. All four Polymath8a (ANT 2014) Theorem 2.4(i) linear inequalities:
   600*omega + 180*delta < 7, 320*omega + 90*delta < 4,
   68*omega + 14*delta < 1, 280*omega + 20*delta < 4,
   plus rho = 1/4 + omega and 2*rho*(1+eps) < 1.
2. Exact subtraction Q_good = Q_lo - loss_Q and strict inequality rho * Q_good > m,
   plus failing red control rho * Q_good < m + 1/20.
3. Exact pure-rational Rosser-Schoenfeld (1962) Theorem 1 prime-count certificates for
   H_5 (k=256M), H_6 (k=12.4B), and H_7 (k=605B), using the exact rational artanh log bracket
   (L1, proved in Lean 4 in Conf2Round23/Island1AllMLog.lean) with 2^e scaling into [1, 2]:
     pi(Q) > Q / log_hi(Q) * (1 + 1 / (2 * log_hi(Q)))
     pi(k) < k / log_lo(k) * (1 + 3 / (2 * log_lo(k)))
   proving pi(Q) - pi(k) > k and standalone H_m <= Q - k - 2!
4. Red-witness tampering tests (`--red`).
"""
import json
import os
import sys
from fractions import Fraction


def log_bracket_small(u: Fraction, n_terms: int = 10) -> tuple:
    """Exact rational bracket [lo, hi] for log(u) when u > 1 (uses artanh series L1)."""
    assert u > 1
    w = (u - 1) / (u + 1)
    w2 = w * w
    s = Fraction(0)
    wp = w
    for j in range(n_terms):
        s += wp / (2 * j + 1)
        wp *= w2
    lo = 2 * s
    tail = (2 * wp) / ((2 * n_terms + 1) * (1 - w2))
    hi = lo + tail
    return lo, hi


def log_bracket_int(n: int) -> tuple:
    """Exact rational bracket [lo, hi] for log(n) for integer n >= 2 via n = 2^e * r, r in [1, 2)."""
    e = n.bit_length() - 1
    r = Fraction(n, 1 << e)
    l2_lo, l2_hi = log_bracket_small(Fraction(2), n_terms=16)
    if r == 1:
        return e * l2_lo, e * l2_hi
    lr_lo, lr_hi = log_bracket_small(r, n_terms=12)
    return e * l2_lo + lr_lo, e * l2_hi + lr_hi


def check_rs62_pure_rat(name: str, k: int, Q: int) -> None:
    """Pure-rational Rosser-Schoenfeld (1962) Theorem 1 check: pi(Q) > k + pi(k)."""
    assert k >= 59 and Q > k
    lk_lo, _ = log_bracket_int(k)
    _, lQ_hi = log_bracket_int(Q)
    # pi(k) < (k / lk_lo) * (1 + 3 / (2 * lk_lo))   [since x/log x * (1 + 3/(2 log x)) decreases with log x]
    pi_k_ub = (Fraction(k) / lk_lo) * (1 + Fraction(3, 2) / lk_lo)
    # pi(Q) > (Q / lQ_hi) * (1 + 1 / (2 * lQ_hi))   [since x/log x * (1 + 1/(2 log x)) decreases with log x]
    pi_Q_lb = (Fraction(Q) / lQ_hi) * (1 + Fraction(1, 2) / lQ_hi)
    slack = pi_Q_lb - Fraction(k) - pi_k_ub
    assert slack > 0, f"{name}: RS62 check failed: slack={float(slack)}"
    # Red control: dropping Q by 10,000,000 (or 5,000,000 for H5) must fail!
    step = 5_000_000 if k < 10**9 else 50_000_000
    Q_red = Q - step
    _, lQr_hi = log_bracket_int(Q_red)
    pi_Qr_lb = (Fraction(Q_red) / lQr_hi) * (1 + Fraction(1, 2) / lQr_hi)
    assert pi_Qr_lb - Fraction(k) - pi_k_ub < 0, f"{name}: RS62 red control at Q-{step} passed unexpectedly!"
    print(f"[RS62 RAT] {name:12s}: k={k:>14,d} Q={Q:>17,d} slack=+{float(slack):,.2f} -> diam <= {Q-k-2:,d} (red Q-{step:,d} fails)")


def check_all(data: dict) -> None:
    recs = data["records"]
    for name, r in recs.items():
        m = int(r["m"])
        k = int(r["k"])
        om = Fraction(*r["omega"])
        de = Fraction(*r["delta"])
        rho = Fraction(*r["rho"])
        eps = Fraction(*r["eps"])
        assert om > 0 and de > 0
        assert rho == Fraction(1, 4) + om, f"{name}: rho mismatch"
        assert 600 * om + 180 * de < 7, f"{name}: 600w+180d >= 7"
        assert 320 * om + 90 * de < 4, f"{name}: 320w+90d >= 4"
        assert 68 * om + 14 * de < 1, f"{name}: 68w+14d >= 1"
        assert 280 * om + 20 * de < 4, f"{name}: 280w+20d >= 4"
        assert 2 * rho * (1 + eps) < 1, f"{name}: 2*rho*(1+eps) >= 1"
        q_lo = Fraction(int(r["Q_lo_num"]), int(r["Q_lo_den"]))
        loss_q = Fraction(int(r["loss_Q_num"]), int(r["loss_Q_den"]))
        q_good = Fraction(int(r["Q_good_num"]), int(r["Q_good_den"]))
        assert q_good == q_lo - loss_q, f"{name}: Q_good mismatch"
        net = rho * q_good
        assert net > m, f"{name}: rho*Q_good={float(net)} <= {m}"
        assert net < m + Fraction(1, 20), f"{name}: red control m+1/20 passed unexpectedly!"
        print(f"[GREEN]    {name:12s}: k={k:>14,d} 600w+180d={float(600*om+180*de):.5f}<7 rho*Q_good={float(net):.9f} > {m} (margin +{float(net-m):.9f}, red <{m}+1/20)")
        if "rs62_Q" in r:
            check_rs62_pure_rat(name, k, int(r["rs62_Q"]))
        elif "wheel_diam" in r:
            assert int(r["wheel_right"]) - int(r["wheel_left"]) == int(r["wheel_diam"])
            assert int(r["standalone_last_p"]) - int(r["standalone_first_p"]) == int(r["standalone_diam"])
            print(f"[SPAN OK]  {name:12s}: standalone={int(r['standalone_diam']):,d}, wheel={int(r['wheel_diam']):,d} [{r['wheel_left']}..{r['wheel_right']}]")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r23_poly_b3_h4567_records.json")
    for arg in sys.argv[1:]:
        if not arg.startswith("--"):
            jpath = arg
            break
    with open(jpath) as f:
        data = json.load(f)

    if "--red" in sys.argv:
        # Red witness 1: violate 600*omega+180*delta < 7 on D4_PB3_H4
        bad1 = json.loads(json.dumps(data))
        bad1["records"]["D4_PB3_H4"]["omega"] = [12, 1000]
        bad1["records"]["D4_PB3_H4"]["rho"] = [262, 1000]
        try:
            check_all(bad1)
        except AssertionError as e:
            print(f"[RED WITNESS 1 PASSED] Violated 600w+180d<7 rejected: {e}")
        else:
            return 1
        # Red witness 2: shrink RS62 Q on D4_PB3_H7 below threshold
        bad2 = json.loads(json.dumps(data))
        bad2["records"]["D4_PB3_H7"]["rs62_Q"] -= 100_000_000
        try:
            check_all(bad2)
        except AssertionError as e:
            print(f"[RED WITNESS 2 PASSED] Shrunk RS62 Q rejected: {e}")
            return 0
        return 1

    check_all(data)
    print("[ALL POLY B_3 H_4..H_7 EXACT-RATIONAL CHECKS PASSED]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
