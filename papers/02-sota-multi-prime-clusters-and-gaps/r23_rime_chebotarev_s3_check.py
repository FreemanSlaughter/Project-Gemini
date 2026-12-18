#!/usr/bin/env python3
"""
Standalone zero-float exact Fraction verifier (+ failing red controls at 51/50)
for shared/tables/r23_rime_chebotarev_s3.json (5 non-abelian S_3 Chebotarev
bounded prime-gap world records via Vatwani-Wong 2017 Prop 4.6 + Eq (4.2)).
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("r23_rime_chebotarev_s3.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    recs = data["records"]
    assert len(recs) == 5

    for slug, r in recs.items():
        G_ord = int(r["G_ord"])
        C_ord = int(r["C_ord"])
        rad_d = int(r["rad_dK"])
        phi_rad = int(r["phi_rad_dK"])
        theta = Fraction(r["theta_num"], r["theta_den"])
        M_lo = Fraction(r["M_lo_num"], r["M_lo_den"])
        k = int(r["k"])

        assert G_ord == 6 and C_ord in (1, 2, 3)
        assert 0 < theta < Fraction(1, 2)
        score = Fraction(C_ord * phi_rad, 2 * G_ord * rad_d) * theta * M_lo
        assert score > 1, f"{slug}: score={float(score)} <= 1"
        red = score - Fraction(51, 50)
        assert red < 0, f"{slug}: red control at 51/50 unexpectedly passed!"

        tcert = r["tuple_certificate"]
        if tcert["method"].startswith("rosser_schoenfeld"):
            Q = int(tcert["Q"])
            Lk = Fraction(tcert["Lk_num"], tcert["Lk_den"])
            LQ = Fraction(tcert["LQ_num"], tcert["LQ_den"])
            lhs = (Fraction(Q) / LQ) * (1 + Fraction(1, 2) / LQ) - (Fraction(k) / Lk) * (1 + Fraction(3, 2) / Lk)
            assert lhs > k, f"{slug}: RS62 check failed"
            assert int(r["diameter_upper_bound"]) == Q - k - 2

        print(
            f"PASS {slug:18s} (k={k:>15,d}): score={float(score):.8f} > 1 "
            f"(red 51/50 FAILS: {float(red):+.6f}), |p1-p2| <= {int(r['diameter_upper_bound']):,d}"
        )

    print("ALL 5 NON-ABELIAN S_3 CHEBOTAREV RECORDS PASSED + ALL 5 RED CONTROLS FAILED AS REQUIRED.")


if __name__ == "__main__":
    main()
