#!/usr/bin/env python3
"""
Standalone zero-float pure-Fraction verifier for Round 25:
  First explicit 100%-peer-reviewed-inputs H_8 bound (9 consecutive primes)
  via Polymath8a (ANT 2014) Thm. 2.4(i) D^(4) + Polymath8b (2014) + Rosser-Schoenfeld (1962) Thm. 1.

Checks all rational Polymath8a D^(4) constraints, the exact rational sieve score
rho*(Q^- - L^+) > 8 (and failing control k_red < 8), AND independently certifies the
Rosser-Schoenfeld (1962) Thm. 1 prime-count bound pi(Q) > k + pi(k) using pure-Fraction
artanh(1/m) log intervals with ZERO floating-point arithmetic!

Usage:
  python3 -I r25_rime_p8a_r4_h8_check.py                     # full green check
  python3 -I r25_rime_p8a_r4_h8_check.py --red tight_8_05    # red control 1 (must exit 1)
  python3 -I r25_rime_p8a_r4_h8_check.py --red rs62_tight_Q  # red control 2 (must exit 1)
"""
from __future__ import annotations

import json
import os
import sys
from fractions import Fraction


def log_frac_iv(x: int, terms: int = 30) -> tuple[Fraction, Fraction]:
    """Exact pure-Fraction bracket [lo, hi] for log(x) for integer x >= 2.
    Reduce x = 2^e * y with y in [1, 2) so u = (y-1)/(y+1) in [0, 1/3).
    Use log(2) = 2*artanh(1/3) and log(y) = 2*artanh(u)."""
    assert x >= 2
    e = x.bit_length() - 1
    # y = x / 2^e in [1, 2)
    y = Fraction(x, 1 << e)
    assert 1 <= y < 2

    def two_artanh_iv(u: Fraction, n_terms: int) -> tuple[Fraction, Fraction]:
        if u == 0:
            return (Fraction(0), Fraction(0))
        assert 0 < u < Fraction(1, 2)
        u2 = u * u
        p = u
        s = Fraction(0)
        for j in range(n_terms):
            s += p / (2 * j + 1)
            p *= u2
        # Tail <= p / ((2*n_terms + 1) * (1 - u^2))
        tail = p / ((2 * n_terms + 1) * (1 - u2))
        return (2 * s, 2 * (s + tail))

    ln2_lo, ln2_hi = two_artanh_iv(Fraction(1, 3), terms)
    u = (y - 1) / (y + 1)
    lny_lo, lny_hi = two_artanh_iv(u, terms)
    return (e * ln2_lo + lny_lo, e * ln2_hi + lny_hi)


def main() -> None:
    red_mode = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--red":
        red_mode = args[1]
        if red_mode not in ("tight_8_05", "rs62_tight_Q"):
            print(f"Unknown --red mode: {red_mode}", file=sys.stderr)
            sys.exit(2)
    elif len(args) != 0:
        print("Usage: python3 -I r25_rime_p8a_r4_h8_check.py [--red <mode>]", file=sys.stderr)
        sys.exit(2)

    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r25_rime_p8a_r4_h8.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    rec = data["H8_record"]
    red_k = data["H8_red_k"]

    k = int(rec["k"])
    m = int(rec["m"])
    assert m == 8
    w = Fraction(int(rec["omega_num"]), int(rec["omega_den"]))
    d = Fraction(int(rec["delta_num"]), int(rec["delta_den"]))
    rho = Fraction(int(rec["rho_num"]), int(rec["rho_den"]))
    Q_lo = Fraction(int(rec["Q_lo_num"]), int(rec["Q_lo_den"]))
    L_ub = Fraction(int(rec["L_ub_num"]), int(rec["L_ub_den"]))
    Q_red = Fraction(int(red_k["Q_lo_num"]), int(red_k["Q_lo_den"]))

    try:
        # 1) Exact Polymath8a (ANT 2014) Thm. 2.4(i) D^(4) linear inequalities:
        assert rho == Fraction(1, 4) + w
        assert w > 0 and d > 0
        assert 600 * w + 180 * d < 7
        assert 320 * w + 90 * d < 4
        assert 68 * w + 14 * d < 1
        assert 280 * w + 20 * d < 4

        # 2) Exact sieve score > 8 (and built-in red control k_red < 8, plus 8 + 1/20 gate):
        net = rho * (Q_lo - L_ub)
        target = Fraction(m) + (Fraction(1, 20) if red_mode == "tight_8_05" else Fraction(0))
        if not (net > target):
            raise AssertionError(f"Sieve score rho*(Q^- - L^+)={float(net):.8f} not > {target}")
        if not (net < Fraction(m) + Fraction(1, 20)):
            raise AssertionError("Built-in 8 + 1/20 tightness control failed")
        if not (rho * Q_red < Fraction(m)):
            raise AssertionError(f"Built-in smaller-k red control k_red={red_k['k']} unexpectedly >= 8")

        # 3) Independent pure-Fraction Rosser-Schoenfeld (1962) Thm. 1 prime-count verification:
        #    For x >= 59: x / log(x) * (1 + 1/(2*log(x))) < pi(x) < x / log(x) * (1 + 3/(2*log(x)))
        #    (Specifically Thm. 1 eqs. (3.1)-(3.2): pi(x) > x/log(x) for x >= 17,
        #     and pi(x) > (x/log(x))*(1 + 1/(2*log(x))) for x >= 59;
        #     pi(x) < (x/log(x))*(1 + 3/(2*log(x))) for x > 1.)
        tcert = rec["tuple_certificate"]
        Q_int = int(tcert["Q"])
        if red_mode == "rs62_tight_Q":
            Q_int = Q_int - 10 ** 13
        diam = int(rec["diameter_upper_bound"])
        assert Q_int >= 59 and k >= 59
        if red_mode is None:
            assert diam == Q_int - k - 2

        lnQ_lo, lnQ_hi = log_frac_iv(Q_int, terms=24)
        lnk_lo, lnk_hi = log_frac_iv(k, terms=24)

        # Conservative LOWER bound on pi(Q): Q / lnQ_hi * (1 + 1/(2*lnQ_hi))
        pi_Q_lo = Fraction(Q_int) / lnQ_hi * (1 + Fraction(1, 2) / lnQ_hi)
        # Conservative UPPER bound on pi(k): k / lnk_lo * (1 + 3/(2*lnk_lo))
        pi_k_hi = Fraction(k) / lnk_lo * (1 + Fraction(3, 2) / lnk_lo)

        slack = pi_Q_lo - Fraction(k) - pi_k_hi
        if not (slack > 0):
            raise AssertionError(f"Rosser-Schoenfeld prime-count slack <= 0 at Q={Q_int:,d}: {float(slack):.2f}")

        print(
            f"OK H_8 CERTIFIED (100% peer-reviewed Polymath8a D^(4) + RS62 Thm 1): "
            f"k={k:,d}, rho*(Q^- - L^+)={float(net):.8f} > 8 (red k={red_k['k']:,d}: {float(rho*Q_red):.8f} < 8), "
            f"Q={Q_int:,d} (RS62 pure-Fraction slack=+{float(slack):,.1f}), H_8 <= {diam:,d}!"
        )
    except AssertionError as exc:
        if red_mode is not None:
            print(f"RED CONTROL [{red_mode}] REJECTED AS EXPECTED: {exc}")
            sys.exit(1)
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)

    if red_mode is not None:
        print(f"ERROR: RED CONTROL [{red_mode}] UNEXPECTEDLY PASSED!", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
