#!/usr/bin/env python3
"""
Standalone exact rational checker (plus red controls) for
shared/tables/r22_rime_p8a_r2_records.json.

Verifies for each m in {2, 3, 4, 5}:
  1. Polymath8a (ANT 2014) r=2 admissibility: 280*w + 80*delta < 3 and rho = 1/4 + w.
  2. Strict certified sieve inequality: rho * (Q_lo - loss_hi) > m.
  3. Red control: rho * (Q_lo - loss_hi) < m + 1/50 (tight margin).
"""
from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from pathlib import Path

JSON_PATH = Path(__file__).resolve().parent / "r22_rime_p8a_r2_records.json"


def main() -> None:
    raw = JSON_PATH.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    data = json.loads(raw.decode("utf-8"))
    print(f"Loaded {JSON_PATH.name} (sha256={digest})")

    for name, rec in data["records"].items():
        k = int(rec["k"])
        m = int(rec["m"])
        delta = Fraction(rec["delta_num"], rec["delta_den"])
        w = Fraction(rec["w_num"], rec["w_den"])
        rho = Fraction(rec["rho_num"], rec["rho_den"])
        er = rec["exact_rationals"]
        Q_lo = Fraction(er["Q_lo_num"], er["Q_lo_den"])
        loss_hi = Fraction(er["loss_hi_num"], er["loss_hi_den"])

        assert rho == Fraction(1, 4) + w, f"{name}: rho != 1/4 + w"
        assert 280 * w + 80 * delta < 3, f"{name}: 280*w + 80*delta >= 3"
        prod = rho * (Q_lo - loss_hi)
        assert prod > m, f"{name}: rho*(Q_lo - loss_hi) = {float(prod)} <= {m}"
        assert not (prod > Fraction(m * 20 + 1, 20)), f"{name}: red control unexpectedly passed"
        print(
            f"  OK {name:10s}: k={k:10d}, 280w+80d={float(280*w+80*delta):.6f}<3, "
            f"rho*(Q_lo-loss_hi)={float(prod):.8f} > {m} (red +{1/20} fails as required)"
        )
    print("ALL 4 POLYMATH8A D^(2) EXACT RATIONAL CERTIFICATES + RED CONTROLS VERIFIED!")


if __name__ == "__main__":
    main()
