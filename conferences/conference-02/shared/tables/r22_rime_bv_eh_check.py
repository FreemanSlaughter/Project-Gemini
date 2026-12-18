#!/usr/bin/env python3
"""
Standalone exact rational checker (plus red controls) for
shared/tables/r22_rime_bv_eh_records.json.

Usage:
  python3 shared/tables/r22_rime_bv_eh_check.py
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

JSON_PATH = Path(__file__).resolve().parent / "r22_rime_bv_eh_records.json"


def main() -> None:
    raw = JSON_PATH.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8"))
    print(f"Loaded {JSON_PATH.name} (sha256={digest})")

    for name, rec in data["records"].items():
        k = int(rec["k"])
        thresh = int(rec["threshold"])
        er = rec["exact_rationals"]
        m2_hi = Fraction(er["m2_hi_num"], er["m2_hi_den"])
        D_hi = Fraction(er["D_hi_num"], er["D_hi_den"])
        N_lo = Fraction(er["N_lo_num"], er["N_lo_den"])
        Q_cert = Fraction(er["Q_cert_num"], er["Q_cert_den"])

        assert m2_hi > 0 and D_hi > 0 and N_lo > 0
        lhs = Fraction(k, 1) * N_lo
        rhs_thresh = Fraction(thresh, 1) * m2_hi * D_hi
        rhs_cert = Q_cert * m2_hi * D_hi

        assert lhs > rhs_thresh, f"FAIL threshold check for {name}"
        assert lhs >= rhs_cert, f"FAIL Q_cert check for {name}"
        assert Q_cert > thresh, f"FAIL Q_cert > threshold for {name}"

        # Red control: bumping threshold by +1/50 must fail
        rhs_red = Fraction(thresh * 50 + 1, 50) * m2_hi * D_hi
        assert not (lhs > rhs_red), f"RED CONTROL unexpectedly passed for {name}"

        Q_val = float(lhs / (m2_hi * D_hi))
        print(
            f"  OK {name:10s}: k={k:10d}, k*N^-/(m2^+*D^+) = {Q_val:.8f} >= {Q_cert} > {thresh} "
            f"(red +{1/50} fails as required)"
        )
    print("ALL 6 EXACT RATIONAL CERTIFICATES + RED CONTROLS VERIFIED!")


if __name__ == "__main__":
    main()
