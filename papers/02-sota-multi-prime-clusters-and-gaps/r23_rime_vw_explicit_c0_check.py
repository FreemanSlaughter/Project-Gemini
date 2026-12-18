#!/usr/bin/env python3
"""
Standalone zero-float exact Fraction verifier (+ failing red control)
for shared/tables/r23_rime_vw_explicit_c0.json (explicit Polymath8b Thm 6.7
uniform bound M_k > log k - C and explicit Vatwani-Wong 2017 Remark 4.10
constant c_0 for ALL T >= 8).
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def main():
    p = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("r23_rime_vw_explicit_c0.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    lr = data["certificate"]["lean_rationals"]
    k0 = int(lr["k0"])
    Z = Fraction(lr["Z_num"], lr["Z_den"])
    Z3 = Fraction(lr["Z3_num"], lr["Z3_den"])
    WX = Fraction(lr["WX_num"], lr["WX_den"])
    VU = Fraction(lr["VU_num"], lr["VU_den"])
    den = Fraction(lr["den_num"], lr["den_den"])
    C_bd = Fraction(lr["C_bound_num"], lr["C_bound_den"])
    E_ub = Fraction(lr["exp_C_ub_num"], lr["exp_C_ub_den"])
    lam = Fraction(lr["lam_num"], lr["lam_den"])
    c0_int = int(lr["c0_int_bound"])
    red_c0 = int(lr["red_control_c0"])

    fack = Fraction(k0, k0 - 1)
    C_calc = fack * (Z + Z3 + WX + VU) / den
    assert C_calc <= C_bd, f"C_calc={float(C_calc)} > C_bd={float(C_bd)}"

    c0_calc = lam * Fraction(10001, 10000) * E_ub * (1 + (C_bd + Fraction(1, 10000)) / 8)
    assert c0_calc < c0_int, f"c0_calc={float(c0_calc)} >= {c0_int}"
    assert c0_calc > red_c0, f"Red control at {red_c0} did not fail!"

    print(
        f"PASS Vatwani-Wong explicit c_0: C_calc={float(C_calc):.6f} <= {C_bd} (for all k >= {k0:,d}), "
        f"c_0={float(c0_calc):.6f} < {c0_int} (red control < {red_c0} FAILS as required)."
    )


if __name__ == "__main__":
    main()
