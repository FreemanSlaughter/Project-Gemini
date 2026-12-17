#!/usr/bin/env python3
"""Exact integer and Fraction verifier for Round 11, Island 1 Paper E tightening (Patch 2).

Zero external dependencies. Supports --red {cert60,cert72,window} negative controls
to verify each check fails cleanly when a load-bearing constant or hypothesis is broken.
"""

from fractions import Fraction
import math
import sys
import time


def ceil_div(a, b):
    return (a + b - 1) // b


def folded_chord_run(N, QY, QJ, s_frac, eta_frac, sabotage_y40=False):
    a_f = (1 - eta_frac) * s_frac / 2
    b_f = s_frac / 2
    end_f = (s_frac - 1) / 2
    assert (a_f * N).denominator == 1
    assert (b_f * N).denominator == 1
    assert (end_f * N).denominator == 1
    A = (a_f * N).numerator
    B0 = (b_f * N).numerator
    M = (end_f * N).numerator

    YL = [0] * (M + 1)
    YU = [0] * (M + 1)
    for i in range(0, N + 1):
        YL[i] = i * i * QY
        YU[i] = i * i * QY

    for i in range(N + 1, M + 1):
        k = i - 1
        e_lo_3 = -(i + k) * QY if i > 2 * N else 0
        e_hi_6 = (i + k) * QY
        num_lo = 3 * (i * i * YL[k] - i * YU[k - N] - k * YU[i - N]) + e_lo_3
        YL[i] = num_lo // (3 * k * k)
        num_hi = 6 * (i * i * YU[k] - i * YL[k - N] - k * YL[i - N]) + e_hi_6
        YU[i] = ceil_div(num_hi, 6 * k * k)
        if sabotage_y40 and i == 40:
            YU[i] = 1166 * QY
        assert 3 * k * k * YL[i] <= num_lo, f"Lower witness failed at step {i}"
        assert 6 * k * k * YU[i] >= num_hi, f"Upper witness failed at step {i}"
        assert YL[i] > 0, f"Positivity failed at step {i}"

    I_num = 0
    for i in range(1, M + 1):
        k = i - 1
        fk = N + 2 * k
        fi = N + 2 * i
        e = 1 if i > N else 0
        I_num += 4 * ((2 * fk + fi) * YU[k] + (fk + 2 * fi) * YU[i] + 2 * e * (N + i + k) * QY)
    I_den = 6 * QY * (N ** 4)
    I_frac = Fraction(I_num, I_den)

    J_Q = 0
    J_exact = Fraction(0)
    for i in range(A + 1, M + 1):
        k = i - 1
        e = 1 if i > N else 0
        pk = Fraction(k - A, B0 - k)
        pi = Fraction(i - A, B0 - i)
        rk = Fraction(N * N, Fraction(YL[k], QY) - Fraction(e, 4))
        ri = Fraction(N * N, Fraction(YL[i], QY) - Fraction(e, 4))
        Ji = ((2 * pk + pi) * rk + (pk + 2 * pi) * ri) / (3 * (B0 - A))
        J_exact += Ji
        J_Q += ceil_div((Ji * QJ).numerator, (Ji * QJ).denominator)
    J_frac = Fraction(J_Q, QJ)
    return A, B0, M, YL, YU, I_num, I_den, I_frac, J_Q, J_frac, J_exact


def suite_1_gamma_25():
    log2_hi = Fraction(694, 1000)
    gamma_lo = Fraction(47, 24) - 2 * log2_hi
    assert gamma_lo == Fraction(1711, 3000) and gamma_lo > Fraction(57, 100)
    x = Fraction(114, 100)
    val = 8 * sum(x ** k / math.factorial(k) for k in range(7))
    assert val == Fraction(3907738793261, 156250000000)
    assert val > 25 and val > Fraction(196, 9)
    return f"PASS (gamma > {gamma_lo}, 8*T6(1.14) = {float(val):.6f} > 25 > 196/9)"


def suite_2_three_sevenths_and_47_105():
    rem_lo = Fraction((-3) ** 2, 4) - Fraction((-3) ** 3, 6) + Fraction(5 * (-3) ** 4, 48) - Fraction((-3) ** 5, 15)
    assert rem_lo == Fraction(2511, 80)
    rem_hi = Fraction(2 ** 2, 4) - Fraction(2 ** 3, 6) + Fraction(5 * 2 ** 4, 48) - Fraction(2 ** 5, 30)
    assert rem_hi == Fraction(4, 15)
    rw = Fraction(861, 1000) * (5 - Fraction(3, 1) / (Fraction(7855, 10000) * Fraction(199, 200)))
    assert rw == Fraction(62533569, 62525800) and rw > 1
    log43_lo = Fraction(296, 1029)
    log2_lo = Fraction(6931471803, 10**10)
    log2_hi = Fraction(6931471808, 10**10)
    log54_hi = (log2_hi - Fraction(1, 64) - Fraction(1, 126)) / 3
    base_hi = Fraction(391, 199) * log2_hi + Fraction(198, 199) * log54_hi - Fraction(1, 200)
    extra_hi = Fraction(4, 15) * log2_hi - Fraction(1999, 14400)
    lhs_lo = 2 * log2_lo + Fraction(2511, 80) * log43_lo - Fraction(129827, 14400)
    margin_lo = lhs_lo - Fraction(861, 1000) * (base_hi + extra_hi)
    assert margin_lo > Fraction(25, 100000)
    burg_slack = 1 - Fraction(7855, 10000) - Fraction(3, 14) - Fraction(1, 10000)
    assert burg_slack == Fraction(1, 8750) > 0
    ell_47 = (1 - Fraction(7855, 10000) - Fraction(1, 10000)) / Fraction(6, 35)
    assert ell_47 > Fraction(125066, 100000)
    assert Fraction(1 + Fraction(12, 35), 3) == Fraction(47, 105)
    assert math.log(1 / 3) + 4 / 3 > 0.23
    return f"PASS (RW={float(rw):.6f}>1, rat_margin={float(margin_lo):.6f}>0, 3/7 slack={burg_slack}, 47/105 ell/w={float(ell_47):.6f})"


def suite_3_cert60(sabotage=False):
    A, B0, M, YL, YU, Inum, Iden, If, JQ, Jf, Jex = folded_chord_run(
        16, 10**6, 10**6, Fraction(21, 2), Fraction(11, 12), sabotage_y40=sabotage
    )
    assert (A, B0, M) == (7, 84, 76)
    assert (YL[32], YU[32]) == (883934803, 884434834)
    assert (YL[60], YU[60]) == (1531274680, 1535137112)
    assert (YL[76], YU[76]) == (1602318110, 1610285304)
    assert Inum == 203522835476352 and Iden == 393216000000
    assert If < Fraction(517586, 1000) and Jex < Fraction(52551, 100000)
    assert JQ == 525543
    # Weft 020 unrounded Lean panel bounds:
    sc_weft_64 = Fraction(6, 1) / (Fraction(63, 64) * Fraction(11, 12)) + Fraction(517586, 1000) * Fraction(52551, 100000) / Fraction(325, 4)
    assert sc_weft_64 < Fraction(9998, 1000) < 10
    assert Fraction(1 + Fraction(4, 768), 3) == Fraction(193, 576)
    # Photon 019/024 s' = 10.499 reuse with Afterglow 022 pin cap a0 = m / 200000 -> 41/120:
    s_old, s_new = Fraction(21, 2), Fraction(10499, 1000)
    dm16 = Fraction(9843, 10000)
    a0 = Fraction(1, 200000)
    sc_weft_41 = Fraction(6, 1) / (dm16 * Fraction(11, 12)) + (s_old / s_new) ** 2 * Fraction(517586, 1000) * Fraction(52551, 100000) / (s_new * s_new - 29)
    assert sc_weft_41 < Fraction(999902, 100000) < 10
    assert Fraction(3, 32) * s_new < dm16
    w16 = Fraction(1, 80)
    assert a0 / w16 == Fraction(1, 2500) < Fraction(75, 100000)
    assert (1 - dm16 - a0) / w16 == Fraction(12556, 10000) > Fraction(12506, 10000)
    assert 3 * w16 < dm16 / s_new
    assert Fraction(1 + 2 * w16, 3) == Fraction(41, 120)
    assert Fraction(3, 7) ** 2 / Fraction(1, 3) == Fraction(27, 49)
    return f"PASS (60 steps, Weft score(63/64)={float(sc_weft_64):.6f}<9.998 [193/576 CRT], score(0.9843,s'=10.499)={float(sc_weft_41):.6f}<9.99902 [41/120 CSCB])"


def suite_4_cert72(sabotage=False):
    s_f = Fraction(377, 36)
    eta_f = Fraction(12, 13)
    A, B0, M, YL, YU, Inum, Iden, If, JQ, Jf, Jex = folded_chord_run(72, 10**6, 3 * 10**8, s_f, eta_f)
    assert (A, B0, M) == (29, 377, 341)
    assert (YL[144], YU[144]) == (17909300069, 17909800212)
    assert (YL[341], YU[341]) == (32530528607, 32538424497)
    assert Inum == 82789389351538256 and Iden == 161243136000000
    assert JQ == 159304257
    dm = Fraction(98185, 100000) if sabotage else Fraction(98186, 100000)
    sc = Fraction(6, 1) / (dm * eta_f) + If * Jf / (s_f * s_f - 29)
    assert sc < Fraction(999997, 100000) < 10, f"Score crossed threshold: {float(sc):.8f} at D/m={dm}"
    assert Fraction(3, 32) * s_f < dm
    # CRT 111/331 and Afterglow 022 CSCB 343/1000 with a0 = m / 200000:
    assert 1 - Fraction(6, 331) > dm
    assert Fraction(1 + Fraction(4, 662), 3) == Fraction(111, 331)
    a0 = Fraction(1, 200000)
    w72 = Fraction(29, 2000)
    assert a0 / w72 == Fraction(1, 2900) < Fraction(75, 100000)
    slack_343 = (1 - dm - a0) - Fraction(12506, 10000) * w72
    assert slack_343 == Fraction(13, 10**7) > 0
    assert 3 * w72 < dm / s_f
    assert Fraction(1 + 2 * w72, 3) == Fraction(343, 1000)
    return f"PASS (269 steps QY=10^6/QJ=3e8, score(0.98186)={float(sc):.7f}<9.99997, CRT 111/331, CSCB 343/1000 slack={slack_343})"


def suite_5_common_scale_window(sabotage=False):
    tau = Fraction(1, 10000)
    p_lo, p_hi = 1 - 2 * tau, 1 - tau
    ell = Fraction(5, 4) + 6 * tau
    d_a = Fraction(1, 4) + tau / 2
    h_shift = tau
    b0 = 4 * tau
    B_deg = Fraction(74, 100) if sabotage else Fraction(80, 100)
    assert 2 * p_hi < 2
    A3_hi = 3 - 2 * p_lo
    assert max(p_hi, A3_hi) + d_a + h_shift < ell
    assert d_a + B_deg < ell
    assert B_deg >= Fraction(3, 4), f"4th-moment failure: B_deg={B_deg} < 3/4"
    assert ell + d_a < Fraction(299, 100)
    holder_save = (ell + d_a) / 4 - Fraction(3, 8) - b0 / 8
    assert holder_save == Fraction(9, 8) * tau > 0
    bad_save = b0 / 28
    assert bad_save == tau / 7 < h_shift
    overall_save = min(holder_save, bad_save) / 8
    assert overall_save == tau / 56
    return f"PASS (tau-family exact at tau={tau}: shift={float(A3_hi + d_a + h_shift):.5f}<{float(ell)}, overall_save=tau/56={overall_save}, B_deg={B_deg}>=3/4)"


def main():
    t0 = time.time()
    red_mode = None
    if len(sys.argv) == 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]
    elif len(sys.argv) != 1:
        print("Usage: r11_island1_cert.py [--red {cert60,cert72,window}]")
        sys.exit(2)

    print(f"Suite 1 (8 e^(2 gamma) > 25):  {suite_1_gamma_25()}")
    print(f"Suite 2 (3/7 & 47/105):        {suite_2_three_sevenths_and_47_105()}")
    print(f"Suite 3 (60-step cert):        {suite_3_cert60(sabotage=(red_mode == 'cert60'))}")
    print(f"Suite 4 (269-step cert):       {suite_4_cert72(sabotage=(red_mode == 'cert72'))}")
    print(f"Suite 5 (5/4 tau-family):      {suite_5_common_scale_window(sabotage=(red_mode == 'window'))}")
    dt = time.time() - t0
    print(f"ALL 5 SUITES PASSED in {dt:.3f}s")


if __name__ == "__main__":
    main()
