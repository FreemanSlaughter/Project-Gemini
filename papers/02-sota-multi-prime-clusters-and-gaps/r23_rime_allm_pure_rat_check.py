#!/usr/bin/env python3
"""
100% STDLIB-ONLY PURE-RATIONAL (ZERO mpmath, ZERO numpy, ZERO floats!)
red-controlled verifier for r23_rime_allm_pure_rat.json.

Re-derives EVERY transcendental bound from scratch via two 2-line elementary
calculus inequalities (L1) for log((1+w)/(1-w)) and (L2) for exp(x), replays
the 64-bin monotone Riemann sum Z_part3 in exact Fraction arithmetic, verifies
RS62 lam = 143/125, verifies exp(80/21) > 45 and all small cases m = 1..7,
verifies C_all < 97, and verifies that the red control C_all < 96 FAILS!
"""
from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path


def rf(pair: list[int]) -> Fraction:
    return Fraction(pair[0], pair[1])


def log_gt1_bounds(u: Fraction, terms: int) -> tuple[Fraction, Fraction]:
    assert u > 1
    w = (u - 1) / (u + 1)
    w2 = w * w
    lo = Fraction(0)
    wp = w
    for j in range(terms):
        lo += wp / (2 * j + 1)
        wp *= w2
    hi = lo + wp / ((2 * terms + 1) * (1 - w2))
    return 2 * lo, 2 * hi


def exp_ub(x: Fraction, deg: int) -> Fraction:
    assert 0 <= x < deg + 1
    s = Fraction(0)
    t = Fraction(1)
    for j in range(deg + 1):
        s += t
        t = t * x / (j + 1)
    return s + t / (1 - x / (deg + 2))


def exp_lb(x: Fraction, deg: int) -> Fraction:
    assert x >= 0
    s = Fraction(0)
    t = Fraction(1)
    for j in range(deg + 1):
        s += t
        t = t * x / (j + 1)
    return s


def main() -> None:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("r23_rime_allm_pure_rat.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    pr = data["params"]
    sb = data["step_bounds"]

    beta = rf(pr["beta"])
    gamma = rf(pr["gamma"])
    L0 = rf(pr["L0"])
    k0 = pr["k0"]
    nbins = pr["nbins_Z_part3"]
    m0 = pr["m0"]

    # 1. Verify k0 > exp(L0) and exp(-L0) < 10^-10 purely rationally
    e_q_hi = rf(sb["exp_167_200_deg10_ub"])
    assert exp_ub(L0 / 40, 10) <= e_q_hi
    assert e_q_hi ** 40 < k0
    assert (1 + L0 / 40) ** 40 > 10**10

    # 2. Verify scalar log brackets from (L1)
    l_invb_lo = rf(sb["log_25_21_terms3_lo"])
    l_invb_hi = rf(sb["log_25_21_terms3_hi"])
    lo_raw, hi_raw = log_gt1_bounds(Fraction(1, 1) / beta, 3)
    assert l_invb_lo <= lo_raw and hi_raw <= l_invb_hi

    lg_hi = rf(sb["log_29_25_terms3_hi"])
    assert log_gt1_bounds(gamma, 3)[1] <= lg_hi

    l2_lo = rf(sb["log_2_terms6_lo"])
    l2_hi = rf(sb["log_2_terms6_hi"])
    l2_lo_r, l2_hi_r = log_gt1_bounds(Fraction(2, 1), 6)
    assert l2_lo <= l2_lo_r and l2_hi_r <= l2_hi

    # 3. Verify a_max, mu_lo, fack, facR, den_lo
    a_max = rf(sb["a_max"])
    assert a_max == 1 + l_invb_hi
    eps_R = (1 - beta) / (beta * k0)
    extra_A = eps_R + (L0 - l_invb_lo + eps_R) / (beta * (k0 - 1))
    mu_lo = rf(sb["mu_lo"])
    assert mu_lo <= 1 + l_invb_lo - extra_A - L0 / (k0 - 1)
    assert mu_lo > gamma and mu_lo > beta

    fack = rf(sb["fack"])
    facR = rf(sb["facR"])
    assert Fraction(k0, k0 - 1) <= fack
    assert 1 + Fraction(1, 1) / (beta * (k0 - 1)) <= facR
    sig_hi = fack * beta
    den_lo = rf(sb["den_lo"])
    assert den_lo <= 1 - sig_hi / ((gamma + mu_lo) ** 2)

    # 4. Verify WX, VU, Z3, Z_part1, Z_part2, and 64-bin Z_part3
    WX_ub = rf(sb["WX_ub"])
    V_ub = rf(sb["V_ub"])
    U_ub = rf(sb["U_ub"])
    VU_ub = rf(sb["VU_ub"])
    Z3_ub = rf(sb["Z3_ub"])
    assert facR * lg_hi / (gamma - 1) <= WX_ub
    assert facR * (1 - l2_lo) <= V_ub
    a0 = a_max - 1
    assert a0 * a0 + a0 * gamma + gamma * gamma / 3 + beta <= U_ub
    assert V_ub * U_ub <= VU_ub
    assert fack / L0 <= Z3_ub

    y1 = a_max
    y2 = a_max + gamma
    ly1_lo = rf(sb["log_y1_over_beta_terms4_lo"])
    ly2_hi = rf(sb["log_y2_over_beta_terms5_hi"])
    assert ly1_lo <= log_gt1_bounds(y1 / beta, 4)[0]
    assert log_gt1_bounds(y2 / beta, 5)[1] <= ly2_hi
    Z_part1 = rf(sb["Z_part1"])
    Z_part2 = rf(sb["Z_part2"])
    Z_part3 = rf(sb["Z_part3_64bin_terms3"])
    assert (1 + gamma / L0) * (y2 * ly2_hi - y2 - (y1 * ly1_lo - y1)) / gamma <= Z_part1
    assert ((1 + gamma / L0) ** 2) * L0 / (4 * beta * k0) <= Z_part2

    dy = gamma / nbins
    int_Z3 = Fraction(0)
    for j in range(nbins):
        yj = mu_lo + dy * j
        lyj_lo, _ = log_gt1_bounds(yj / beta, 3)
        assert lyj_lo > 0
        int_Z3 += dy / (yj * yj * lyj_lo)
    assert (1 + gamma / L0) * (sig_hi / (4 * gamma)) * int_Z3 <= Z_part3
    Z_ub = rf(sb["Z_ub"])
    assert Z_part1 + Z_part2 + Z_part3 == Z_ub

    # 5. Verify C_ex, C_stad, exp(C_stad), RS62, and C_all < 97
    C_ex = rf(sb["C_ex"])
    C_stad = rf(sb["C_stad"])
    assert fack * (Z_ub + Z3_ub + WX_ub + VU_ub) / den_lo <= C_ex
    assert C_stad == C_ex + beta / 3
    e_c4 = rf(sb["exp_C_stad_over_4_deg10_ub"])
    E_ub = rf(sb["exp_C_stad_ub"])
    assert exp_ub(C_stad / 4, 10) <= e_c4
    assert e_c4 ** 4 <= E_ub

    lam = rf(sb["lam"])
    L1 = Fraction(80 * m0, 21) + C_stad
    assert L1 > L0
    l_rem_hi = rf(sb["log_lamL1_over_32_terms4_hi"])
    assert log_gt1_bounds(lam * L1 / 32, 4)[1] <= l_rem_hi
    l_lamL1_hi = 5 * l2_hi + l_rem_hi
    assert lam / (1 + l_lamL1_hi / L1) > 1 + (1 / L1) * (1 + Fraction(3, 2) / L1)

    eps_e = Fraction(1, 10**10)
    C_all = lam * (1 + eps_e) * E_ub * Fraction(80, 21) * (1 + (C_stad + eps_e) / Fraction(80 * m0, 21))
    assert C_all < 97
    assert not (C_all < 96), "Red control < 96 unexpectedly passed!"

    # 6. Verify all small cases m = 1..7 purely rationally via exp(80/21) > 45!
    assert exp_lb(Fraction(80, 21), 14) > 45
    small = {1: 246, 2: 22_310, 3: 1_509_618, 4: 93_366_706, 5: 5_675_557_918, 6: 348_441_374_458, 7: 19_903_999_999_998}
    for mv, ub in small.items():
        assert 97 * mv * (45 ** mv) > ub

    print(
        f"PASS 100% ORACLE-FREE PURE-RATIONAL ALL-m STADLMANN CERTIFICATE (ZERO mpmath.iv!): "
        f"C_ex={float(C_ex):.6f}, C_stad={float(C_stad):.6f}, C_all={float(C_all):.6f} < 97 "
        f"(red control < 96 FAILS!), exp(80/21) > 45 covers m=1..7!"
    )


if __name__ == "__main__":
    main()
