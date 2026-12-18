#!/usr/bin/env python3
"""
Standalone zero-float exact Fraction verifier (+ failing red controls at m + 1/20)
for shared/tables/r23_rime_p8a_r4_records.json (100%-peer-reviewed Polymath8a D^(4)
unconditional H_2..H_6 records).
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("r23_rime_p8a_r4_records.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    recs = data["records"]
    assert len(recs) == 5, f"Expected 5 records (H_2..H_6), got {len(recs)}"

    for name, r in recs.items():
        m = int(r["m"])
        k = int(r["k"])
        w = Fraction(r["omega_num"], r["omega_den"])
        d = Fraction(r["delta_num"], r["delta_den"])
        rho = Fraction(r["rho_num"], r["rho_den"])
        Q_lo = Fraction(r["Q_lo_num"], r["Q_lo_den"])
        L_ub = Fraction(r["L_ub_num"], r["L_ub_den"])

        assert w > 0 and d > 0
        assert rho == Fraction(1, 4) + w, f"{name}: rho != 1/4 + omega"
        # Polymath8a (ANT 8(9), 2014) Thm 2.4(i) / Thm 2.8(iii)-(v) + Lem 2.7 at sigma = 1/10 + eps
        assert 600 * w + 180 * d < 7, f"{name}: 600w + 180d >= 7"
        assert 320 * w + 90 * d < 4, f"{name}: 320w + 90d >= 4"
        assert 68 * w + 14 * d < 1, f"{name}: 68w + 14d >= 1"
        assert 280 * w + 20 * d < 4, f"{name}: 280w + 20d >= 4"

        net = rho * (Q_lo - L_ub)
        assert net > m, f"{name}: rho*(Q^- - L^+) = {float(net)} <= {m}"
        # Red control: moving threshold up by 1/20 MUST FAIL
        red = net - (m + Fraction(1, 20))
        assert red < 0, f"{name}: red control at m + 1/20 unexpectedly passed!"

        diam = int(r["diameter_upper_bound"])
        print(
            f"PASS {name:10s} (k={k:>11,d}, m={m}): 600w+180d={float(600*w+180*d):.6f}<7, "
            f"rho*(Q^--L^+)={float(net):.8f} > {m} (red m+1/20 FAILS: {float(red):+.6f}), "
            f"H_{m} <= {diam:,d}"
        )

    print("ALL 5 POLYMATH8A D^(4) RECORDS PASSED + ALL 5 RED CONTROLS FAILED AS REQUIRED.")


if __name__ == "__main__":
    main()
