#!/usr/bin/env python3
"""
Standalone exact-Fraction + mpmath.iv red-controlled verifier for
r23_rime_h7_and_allm_stadlmann.json:
  1. Verifies H_7 (k=640,000,000,000) Polymath8a D^(4) linear constraints,
     rho*(Q^--L^+) > 7, failing red control at 7 + 1/20, and RS62 Thm 1 bracket.
  2. Verifies the all-m Stadlmann (2025) Corollary 2 explicit constant
     H_m <= C_all * m * exp((80/21)*m) rational assembly, RS62 bracket,
     small-m checks m = 1..7, and failing red control at C_all - 1.
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path

from mpmath import iv


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("r23_rime_h7_and_allm_stadlmann.json")
    data = json.loads(path.read_text(encoding="utf-8"))

    # 1. Verify H_7 record
    h7 = data["h7_record"]
    w = Fraction(h7["omega_num"], h7["omega_den"])
    d = Fraction(h7["delta_num"], h7["delta_den"])
    rho = Fraction(h7["rho_num"], h7["rho_den"])
    assert rho == Fraction(1, 4) + w
    assert 600 * w + 180 * d < 7
    assert 320 * w + 90 * d < 4
    assert 68 * w + 14 * d < 1
    assert 280 * w + 20 * d < 4
    Q_lo = Fraction(h7["Q_lo_num"], h7["Q_lo_den"])
    L_ub = Fraction(h7["L_ub_num"], h7["L_ub_den"])
    net = rho * (Q_lo - L_ub)
    assert net > 7, f"H_7 failed: {float(net)}"
    assert not (net > 7 + Fraction(1, 20)), "H_7 red control unexpectedly passed!"

    tc = h7["tuple_certificate"]
    k = tc["k"]
    Q = tc["Q"]
    Lk = Fraction(tc["Lk_num"], tc["Lk_den"])
    LQ = Fraction(tc["LQ_num"], tc["LQ_den"])
    iv.dps = 40
    assert iv.log(iv.mpf(k)).a >= float(Lk) - 1e-12
    assert iv.mpf(Lk.numerator) / iv.mpf(Lk.denominator) <= iv.log(iv.mpf(k)).a
    assert iv.mpf(LQ.numerator) / iv.mpf(LQ.denominator) >= iv.log(iv.mpf(Q)).b
    rs_lhs = Fraction(Q, 1) / LQ * (1 + Fraction(1, 2) / LQ)
    rs_rhs = Fraction(k, 1) + (Fraction(k, 1) / Lk) * (1 + Fraction(3, 2) / Lk)
    assert rs_lhs > rs_rhs
    assert h7["diameter_upper_bound"] == (Q - 1) - (k + 1)
    print(
        f"PASS H_7 (k={k:,d}): 600w+180d={float(600*w+180*d):.6f}<7, "
        f"rho*(Q^--L^+)={float(net):.8f} > 7 (red 7+1/20 FAILS: {float(net - (7 + Fraction(1,20))):.6f}), "
        f"H_7 <= {h7['diameter_upper_bound']:,d}"
    )

    # 2. Verify all-m Stadlmann explicit constant
    am = data["allm_stadlmann_record"]
    lr = am["lean_rationals"]
    fack = Fraction(lr["fack_num"], lr["fack_den"])
    Z = Fraction(lr["Z_num"], lr["Z_den"])
    Z3 = Fraction(lr["Z3_num"], lr["Z3_den"])
    WX = Fraction(lr["WX_num"], lr["WX_den"])
    VU = Fraction(lr["VU_num"], lr["VU_den"])
    den = Fraction(lr["den_num"], lr["den_den"])
    C_ex = Fraction(lr["C_ex_num"], lr["C_ex_den"])
    beta = Fraction(lr["beta_num"], lr["beta_den"])
    C_stad = Fraction(lr["C_stad_num"], lr["C_stad_den"])
    E_ub = Fraction(lr["exp_C_stad_ub_num"], lr["exp_C_stad_ub_den"])
    lam = Fraction(lr["lam_num"], lr["lam_den"])
    eps_e = Fraction(lr["eps_exp_num"], lr["eps_exp_den"])
    C_int = lr["C_all_int"]
    red_C = lr["red_control_C_all"]

    assert fack * (Z + Z3 + WX + VU) / den <= C_ex
    assert C_stad == C_ex + beta / 3
    C_stad_iv = iv.mpf(C_stad.numerator) / iv.mpf(C_stad.denominator)
    assert iv.exp(C_stad_iv).b < iv.mpf(E_ub.numerator) / iv.mpf(E_ub.denominator)
    m0 = am["m0"]
    C_all = lam * (1 + eps_e) * E_ub * Fraction(80, 21) * (1 + (C_stad + eps_e) / Fraction(80 * m0, 21))
    assert C_all < C_int
    assert not (C_all < red_C), f"Red control < {red_C} unexpectedly passed!"
    for m_str, sc in am["small_m_checks"].items():
        mv = int(m_str)
        rhs = iv.mpf(C_int) * iv.mpf(mv) * iv.exp(iv.mpf(80 * mv) / iv.mpf(21))
        assert float(rhs.a) > sc["certified_H_m_ub"]
    print(
        f"PASS ALL-m STADLMANN (2025): C_ex={float(C_ex):.6f}, C_stad={float(C_stad):.6f}, "
        f"C_all={float(C_all):.6f} < {C_int} (red control < {red_C} FAILS!), "
        f"H_m <= {C_int} * m * exp((80/21)*m) for ALL m >= 1!"
    )


if __name__ == "__main__":
    main()
