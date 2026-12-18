#!/usr/bin/env python3
"""
Round 26 Island 2 (@nacre-cocycle):
100% Zero-Float Pure-Integer/Fraction Continuum Certificate for the
Prime-Filtered Bilinear Type II Quartet at t = 10 (min L > 1/10):
  B_alpha(L) = 1{max L > 1/2 and 1 - max L >= alpha}  (i.e. p_1 * m with p_1 > x^{1/2} prime, m >= x^alpha)

Certifies ALL FOUR clean pure-integer formulas in 100% pure-1D exact rational arithmetic:
  1. Omega_9  = 9 - 3*H_1 + H_2 - 6*B_{1/5}
     (ONLY 4 INTEGERS, ZERO E[lam]=0, ZERO SIZE CUTS, ZERO H_3/H_4!)
     Proves P(10, M=2) >= +0.092 > 0 (M_crit >= 2.15) with ZERO Liouville assumption.

  2. Upsilon_15 = 11 - 4*lam - 7*n_A - 4*n_B + 2*p_AA - p_AB - H_3 - 3*B_{1/5}
     (UNCAPPED M = inf, a >= 0 ONLY!)
     Proves P(10, M=inf) >= +0.250 > 1/4 for ALL nonnegative rough-10 laws,
     with explicit bilinear tolerance |eps_T2| < 1.25 and rough-drift tolerance D_rough < 0.93!

  3. Upsilon_19 = 14 - 5*lam - 9*n_A - 5*n_B + 3*p_AA - p_AB - 4*B_{2/5}
     (10%-WIDE SQUARE-ROOT WINDOW p_1 in (x^{0.50}, x^{0.60}], ZERO H_3/H_4, ZERO CAP on k=4,6!)
     Clears published Lichtman (2025) switched cap M = 3.36447 at t = 10:
       P(10, M=3.36447) >= +0.004 > 0, M_crit >= 3.38 > 3.36447!

  4. Upsilon_23 = 17 - 6*lam - 11*n_A - 6*n_B + 4*p_AA - p_AB - 5*B_{7/20}
     (15%-WIDE SQUARE-ROOT WINDOW p_1 in (x^{0.50}, x^{0.65}], ZERO H_3/H_4!)
     Clears published Lichtman (2025) cap with huge margin:
       P(10, M=3.36447) >= +0.214, M_crit >= 5.18!

Zero floats, stdlib only (fractions, json, sys).
Usage:
  python3 -I r26_bilin_t2_continuum_verify.py [--write-json out.json] [cert.json]
  python3 -I r26_bilin_t2_continuum_verify.py --red {up15_drop_H3,up19_k5_q_wrong,up19_bad_cap_35,om9_bad_cap_22}
"""
import argparse
import json
import sys
from fractions import Fraction

S = 10 ** 18


def floor_div(num, den):
    return num // den


def ceil_div(num, den):
    return -((-num) // den)


def _init_log2():
    y = Fraction(1, 3)
    y2 = y * y
    s_f = Fraction(0)
    yp = y
    for j in range(22):
        s_f += Fraction(2) * yp / (2 * j + 1)
        yp *= y2
    rem_f = Fraction(2) * yp / ((2 * 22 + 1) * (1 - y2))
    return floor_div(s_f.numerator * S, s_f.denominator), ceil_div((s_f + rem_f).numerator * S, (s_f + rem_f).denominator)


LOG2_LO, LOG2_HI = _init_log2()


def log_gt1_bounds(r_lo_f, r_hi_f, terms=18):
    def log_pt(rf):
        if rf <= 1:
            return 0, 0
        k2 = 0
        cur = rf
        while cur > 2:
            cur = cur / 2
            k2 += 1
        y = (cur - 1) / (cur + 1)
        y2 = y * y
        s_f = Fraction(0)
        yp = y
        for j in range(terms):
            s_f += Fraction(2) * yp / (2 * j + 1)
            yp *= y2
        rem_f = Fraction(2) * yp / ((2 * terms + 1) * (1 - y2))
        lo = floor_div(s_f.numerator * S, s_f.denominator)
        hi = ceil_div((s_f + rem_f).numerator * S, (s_f + rem_f).denominator)
        if k2 > 0:
            lo += k2 * LOG2_LO
            hi += k2 * LOG2_HI
        return lo, hi

    lo, _ = log_pt(r_lo_f)
    _, hi = log_pt(r_hi_f)
    return lo, hi


def build_mk_table(G=2880, T_max=10):
    N = T_max * G
    m_lo = [[0] * (N + 1) for _ in range(T_max + 1)]
    m_hi = [[0] * (N + 1) for _ in range(T_max + 1)]
    for i in range(G, N + 1):
        m_lo[1][i] = S
        m_hi[1][i] = S
    for k in range(2, T_max + 1):
        c_lo = 0
        c_hi = 0
        for i in range(k * G + 1, N + 1):
            j = i - G - 1
            d1 = 2 * j + 1
            c_lo += floor_div(2 * m_lo[k - 1][j], d1)
            c_hi += ceil_div(m_hi[k - 1][j + 1] * (12 * j * (j + 1) + 1), 6 * j * (j + 1) * d1)
            m_lo[k][i] = c_lo
            m_hi[k][i] = c_hi
    return m_lo, m_hi


def mk_interval(m_lo, m_hi, k, u_lo_f, u_hi_f, G):
    if u_hi_f <= k:
        return 0, 0
    i_lo = max(0, floor_div(u_lo_f.numerator * G, u_lo_f.denominator))
    i_hi = ceil_div(u_hi_f.numerator * G, u_hi_f.denominator)
    return m_lo[k][i_lo], m_hi[k][i_hi]


def omega_interval(m_lo, m_hi, u_lo_f, u_hi_f, G, T_max):
    if u_hi_f < 1:
        return 0, 0
    i_lo = max(0, floor_div(u_lo_f.numerator * G, u_lo_f.denominator))
    i_hi = ceil_div(u_hi_f.numerator * G, u_hi_f.denominator)
    s_lo = sum(m_lo[k][i_lo] for k in range(1, T_max + 1))
    s_hi = sum(m_hi[k][i_hi] for k in range(1, T_max + 1))
    o_lo = floor_div(s_lo * u_hi_f.denominator, u_hi_f.numerator)
    o_hi = ceil_div(s_hi * u_lo_f.denominator, u_lo_f.numerator)
    return o_lo, o_hi


def int_1d_bounds(a_f, b_f, n_steps, fn_cell):
    if b_f <= a_f:
        return 0, 0
    h = (b_f - a_f) / n_steps
    tot_lo = 0
    tot_hi = 0
    for i in range(n_steps):
        x0 = a_f + i * h
        x1 = a_f + (i + 1) * h
        v_lo, v_hi = fn_cell(x0, x1)
        tot_lo += floor_div(v_lo * h.numerator, h.denominator)
        tot_hi += ceil_div(v_hi * h.numerator, h.denominator)
    return tot_lo, tot_hi


def verify_pointwise_all(drop_H3_up15=False, q5_up19_coeff=Fraction(1)):
    """Exact finite integer pointwise verification for all 4 formulas on {min L > 1/10} (k <= 9)."""
    # 1. Omega_9 = 9 - 3*H1 + H2 - 6*B_{1/5}:
    # k=2: x2>=1/5 -> 9-3-6=0; x2<1/5 -> +6.
    assert 9 - 3 - 6 == 0
    # k=3: big (1-x1>2/10=1/5 => B=1): 9-6+1-6=-2<=0; bal: 9-9=0<=0.
    assert max(9 - 6 + 1 - 6, 9 - 9) <= 0
    # k=4: big (B=1): 9-9+3-6=-3<=0; bal (H2<=3): 9-12+3=0<=0.
    assert max(9 - 9 + 3 - 6, 9 - 12 + 3) <= 0
    # k=5: big (B=1): 9-12+6-6=-3<=0; bal: 9-15+10=4.
    assert 9 - 12 + 6 - 6 <= 0

    # 2. Upsilon_15 = 11 - 4*lam - 7*nA - 4*nB + 2*pAA - pAB - H3 - 3*B_{1/5} (ALL k=2..9 <= 0!):
    cH3 = 0 if drop_H3_up15 else 1
    # k=2 (11-4=7): 2A(x<1/5)->0, 2A(x>=1/5)->-3, 2B(x>1/3>1/5=>B=1)->7-4-3=0.
    assert max(7 - 7, 7 - 7 - 3, 7 - 4 - 3) <= 0
    # k=3 (11+4=15):
    #   big (1-x1>1/5 => B=1, 15-3=12): (2,0,1,0)->12-14+2=0; (1,1,0,1)->12-7-4-1=0.
    #   bal (B=0): (3,0,0,0)->-6; (2,1,1,0)->-1; (1,2,0,0)->0.
    assert max(12 - 14 + 2, 12 - 7 - 4 - 1, 15 - 21, 15 - 14 - 4 + 2, 15 - 7 - 8) <= 0
    # k=4 (7): big (B=1, 4): (3,0,3,0)->4-21+6=-11; (2,1,1,2)->4-14-4+2-2=-14.
    #          bal (pAA<=3): (4,0,3,0)->-15; (3,1,3,0)->-12; (2,2,1,0)->-13.
    assert max(4 - 21 + 6, 4 - 14 - 4 + 2 - 2, 7 - 28 + 6, 7 - 21 - 4 + 6, 7 - 14 - 8 + 2) <= 0
    # k=5 (15): big (B=1, 12): (4,0,6,0)->-4; (3,1,3,3)->-10; bal: (5,0,10,0)->0; (4,1,6,0)->-5; (3,2,3,0)->-8.
    assert max(12 - 28 + 12, 12 - 21 - 4 + 6 - 3, 15 - 35 + 20, 15 - 28 - 4 + 12, 15 - 21 - 8 + 6) <= 0
    # k=6 (7): for all (big, b) with b<=2, not (big=1 and b=2):
    for big in (0, 1):
        for b in (0, 1, 2):
            if big == 1 and b == 2:
                continue
            a = 6 - big - b
            assert 7 - 7 * a - 4 * b + 2 * (a * (a - 1) // 2) - 3 * big <= 0
    # k=7, 8, 9: by 1-line averaging over triples (each triple > 3/10, sum of all binom(k,3) triples = binom(k-1,2)):
    #   binom(k-1,2) > (1/2)*(binom(k,3) - H3) + (3/10)*H3  =>  H3 > (5/2)*binom(k,3) - 5*binom(k-1,2)!
    #   Check exact integer lower bounds when b=0, big=0:
    #     k=7: H3 >= 13 (since 5*35/2 - 5*15 = 12.5 => H3 >= 13)
    #     k=8: H3 >= 36 (since 5*56/2 - 5*21 = 35.0 => strict > => H3 >= 36)
    #     k=9: H3 >= 71 (since 5*84/2 - 5*28 = 70.0 => strict > => H3 >= 71)
    h3_lb_map = {7: 13, 8: 36, 9: 71}
    for k in (7, 8, 9):
        # Verify averaging inequality in exact rationals!
        n_tri = k * (k - 1) * (k - 2) // 6
        s_tri = (k - 1) * (k - 2) // 2
        h_lb = h3_lb_map[k]
        # Must have (1/2)*(n_tri - (h_lb - 1)) + (3/10)*(h_lb - 1) >= s_tri (contradicting strict > 3/10!)
        assert Fraction(n_tri - (h_lb - 1), 2) + Fraction(3 * (h_lb - 1), 10) >= s_tri
        base_k = 11 - 4 * (1 if k % 2 == 0 else -1)
        for big in (0, 1):
            for b in (0, 1, 2):
                if big == 1 and b == 2:
                    continue
                a = k - big - b
                # Note: H3 >= h_lb holds for ALL lists of length k on {min L > 1/10} (uses ONLY sum x_i=1, x_i>1/10)!
                val = base_k - 7 * a - 4 * b + 2 * (a * (a - 1) // 2) - cH3 * h_lb - 3 * big
                assert val <= 0, f"Upsilon_15 violated at k={k}, big={big}, b={b}: val={val}"

    # 3. Upsilon_19 = 14 - 5*lam - 9*nA - 5*nB + 3*pAA - pAB - 4*B_{2/5}:
    # k=2 (9): 2A -> 0; 2B(x>=2/5) -> 0; 2B(1/3 < x < 2/5) -> +4.
    assert 9 - 9 == 0 and 9 - 5 - 4 == 0
    # k=3 (19): bal -> max(19-27, 19-18-5+3, 19-9-10) = 0;
    #   big, a=1,b=1 -> x2+x3 > 1/3 + 1/10 = 13/30 > 2/5 => B=1 => 19-9-5-1-4=0!
    #   big, a=2,b=0 -> +4 if x2+x3 < 2/5, else 0.
    assert max(19 - 27, 19 - 18 - 5 + 3, 19 - 9 - 10, 19 - 9 - 5 - 1 - 4) <= 0
    assert Fraction(1, 3) + Fraction(1, 10) > Fraction(2, 5)
    # k=4 (9): all <= -9 < 0!
    assert max(9 - 27 + 9, 9 - 18 - 5 + 3 - 2, 9 - 36 + 9, 9 - 27 - 5 + 9, 9 - 18 - 10 + 3) <= 0
    # k=5 (19): big (1-x1>4/10=2/5 => B=1): 19-36+18-4=-3<=0; b=1: 19-36-5+18=-4<=0; b=2: 19-27-10+9=-9<=0;
    #   b=0,a=5: max(0, 4-3q) <= 4 - q5_up19_coeff * q for q in 0..4!
    assert max(19 - 36 + 18 - 4, 19 - 36 - 5 + 18, 19 - 27 - 10 + 9) <= 0
    for q in range(5):
        assert Fraction(4) - q5_up19_coeff * q >= max(0, 4 - 3 * q), f"Upsilon_19 k=5 q={q} failed"
    # k=6 (9): a=6->9-54+45=0; a=5,big->9-45+30-4=-10; a=5,b=1->9-45-5+30=-11; a=4,b=2->9-36-10+18=-19! ALL <= 0!
    assert max(9 - 54 + 45, 9 - 45 + 30 - 4, 9 - 45 - 5 + 30, 9 - 36 - 10 + 18) <= 0

    # 4. Upsilon_23 = 17 - 6*lam - 11*nA - 6*nB + 4*pAA - pAB - 5*B_{7/20}:
    # k=2 (11): 2A -> 0; 2B(x>=7/20) -> 0; 2B(1/3 < x < 7/20) -> +5.
    assert 11 - 11 == 0 and 11 - 6 - 5 == 0
    # k=3 (23): bal -> max(23-33, 23-22-6+4, 23-11-12)=0; big,a=1,b=1 (x2+x3>13/30>7/20=>B=1)->23-11-6-1-5=0;
    #   big,a=2,b=0 -> +5 if x2+x3 < 7/20, else 0.
    assert max(23 - 33, 23 - 22 - 6 + 4, 23 - 11 - 12, 23 - 11 - 6 - 1 - 5) <= 0
    # k=4 (11): all <= -10 < 0!
    assert max(11 - 33 + 12, 11 - 22 - 6 + 4 - 2, 11 - 44 + 12, 11 - 33 - 6 + 12, 11 - 22 - 12 + 4) <= 0
    # k=5 (23): big (1-x1>2/5>7/20=>B=1): 23-44+24-5=-2<=0; b=1: 23-44-6+24=-3<=0; b=2: 23-33-12+12=-10<=0;
    #   b=0,a=5: max(0, 8-4q) <= 8 - 2q for q in 0..4!
    assert max(23 - 44 + 24 - 5, 23 - 44 - 6 + 24, 23 - 33 - 12 + 12) <= 0
    for q in range(5):
        assert 8 - 2 * q >= max(0, 8 - 4 * q)
    # k=6 (11): max at a=6 -> 11-66+60 = +5.
    assert 11 - 66 + 60 == 5


def compute_all_t10(G=2880, M_quad=1200):
    t_int = 10
    t_f = Fraction(10)
    m_lo, m_hi = build_mk_table(G=G, T_max=10)
    i_t = 10 * G

    # E[1] and E[lam] (exact sum over k=1..9 since m_10(10)=0!)
    E1_lo = sum(m_lo[k][i_t] for k in range(1, 10))
    E1_hi = sum(m_hi[k][i_t] for k in range(1, 10))
    Elam_lo = sum(m_lo[k][i_t] if k % 2 == 0 else -m_hi[k][i_t] for k in range(1, 10))
    Elam_hi = sum(m_hi[k][i_t] if k % 2 == 0 else -m_lo[k][i_t] for k in range(1, 10))

    # E[nA], E[nB]
    def cell_n(x0, x1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - x1), t_f * (1 - x0), G, 10)
        f_lo = t_f / x1
        f_hi = t_f / x0
        return floor_div(o_lo * f_lo.numerator, f_lo.denominator), ceil_div(o_hi * f_hi.numerator, f_hi.denominator)

    EnA_lo, EnA_hi = int_1d_bounds(Fraction(1, 10), Fraction(1, 3), M_quad, cell_n)
    EnB_lo, EnB_hi = int_1d_bounds(Fraction(1, 3), Fraction(1, 2), M_quad, cell_n)
    EH1_lo, EH1_hi = EnA_lo + EnB_lo, EnA_hi + EnB_hi

    # E[pAA], E[pAB]
    s_split = Fraction(1, 3) + Fraction(1, 10)  # 13/30

    def cell_pAA_l(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, 10)
        l_lo, l_hi = log_gt1_bounds(t_f * s0 - 1, t_f * s1 - 1)
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    def cell_pAA_r(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, 10)
        l_lo, l_hi = log_gt1_bounds(Fraction(1) / (3 * s1 - 1), Fraction(1) / (3 * s0 - 1))
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    p1_lo, p1_hi = int_1d_bounds(Fraction(1, 5), s_split, M_quad // 2, cell_pAA_l)
    p2_lo, p2_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad // 2, cell_pAA_r)
    EpAA_lo, EpAA_hi = p1_lo + p2_lo, p1_hi + p2_hi

    def cell_pAB(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, 10)
        l_lo, l_hi = log_gt1_bounds((3 * s0 - 1) * (t_f * s0 - 1), (3 * s1 - 1) * (t_f * s1 - 1))
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    EpAB_lo, EpAB_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad, cell_pAB)
    EH2_lo, EH2_hi = EpAA_lo + EpAB_lo, EpAA_hi + EpAB_hi

    # E[H3] = int_{3/10}^{1/2} t * O(t*(1-s)) * m_3(t*s) / s ds
    def cell_H3(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, 10)
        m3_lo, m3_hi = mk_interval(m_lo, m_hi, 3, t_f * s0, t_f * s1, G)
        return (
            floor_div(floor_div(o_lo * m3_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * m3_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    EH3_lo, EH3_hi = int_1d_bounds(Fraction(3, 10), Fraction(1, 2), M_quad, cell_H3)

    # E[B_alpha] = int_alpha^{1/2} t * O(t*u) / (1 - u) du
    def compute_EB(alpha_f):
        def cell_B(u0, u1):
            o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * u0, t_f * u1, G, 10)
            f_lo = t_f / (1 - u0)
            f_hi = t_f / (1 - u1)
            return (
                floor_div(o_lo * f_lo.numerator, f_lo.denominator),
                ceil_div(o_hi * f_hi.numerator, f_hi.denominator),
            )
        return int_1d_bounds(alpha_f, Fraction(1, 2), M_quad, cell_B)

    EB_15_lo, EB_15_hi = compute_EB(Fraction(1, 5))
    EB_25_lo, EB_25_hi = compute_EB(Fraction(2, 5))
    EB_720_lo, EB_720_hi = compute_EB(Fraction(7, 20))

    # Auxiliary 1D integrals on k=5 (big, nB, b2, q5):
    def cell_5big(x0, x1):
        m4_l, _ = mk_interval(m_lo, m_hi, 4, t_f * (1 - x1), t_f * (1 - x0), G)
        d0 = x0 * (1 - x0)
        return floor_div(m4_l * d0.denominator, d0.numerator), 0

    e5_big_lo, _ = int_1d_bounds(Fraction(1, 2), Fraction(3, 5), M_quad // 2, cell_5big)

    def cell_5nB(x0, x1):
        m4_l, _ = mk_interval(m_lo, m_hi, 4, t_f * (1 - x1), t_f * (1 - x0), G)
        d1 = x1 * (1 - x1)
        return floor_div(m4_l * d1.denominator, d1.numerator), 0

    e5_nB_lo, _ = int_1d_bounds(Fraction(1, 3), Fraction(1, 2), M_quad // 2, cell_5nB)

    def cell_5b2(s0, s1):
        _, m3_h = mk_interval(m_lo, m_hi, 3, t_f * (1 - s1), t_f * (1 - s0), G)
        _, l_h = log_gt1_bounds(3 * s0 - 1, 3 * s1 - 1)
        d1 = s1 * (1 - s1)
        return 0, ceil_div(ceil_div(m3_h * l_h, S) * d1.denominator, d1.numerator)

    _, e5_b2_hi = int_1d_bounds(Fraction(2, 3), Fraction(7, 10), M_quad // 4, cell_5b2)

    def cell_5q(s0, s1):
        m3_l, _ = mk_interval(m_lo, m_hi, 3, t_f * (1 - s1), t_f * (1 - s0), G)
        l_l, _ = log_gt1_bounds(Fraction(1) / (3 * s1 - 1), Fraction(1) / (3 * s0 - 1))
        d0 = s0 * (1 - s0)
        return floor_div(floor_div(m3_l * l_l, S) * d0.denominator, d0.numerator), 0

    e5_q_lo, _ = int_1d_bounds(Fraction(1, 2), Fraction(2, 3), M_quad // 2, cell_5q)

    # Exact k=3 positive integral int_{1/5}^{alpha} log(10s - 1) / (s*(1-s)) ds
    def k3_pos_hi(alpha_f):
        def cell_k3(s0, s1):
            _, l_h = log_gt1_bounds(10 * s0 - 1, 10 * s1 - 1)
            # s*(1-s) is strictly INCREASING on [1/5, 2/5], so min is at s0!
            d0 = s0 * (1 - s0)
            return 0, ceil_div(l_h * d0.denominator, d0.numerator)
        _, hi = int_1d_bounds(Fraction(1, 5), alpha_f, M_quad // 2, cell_k3)
        return hi

    M_lich = Fraction(336447, 100000)

    # ---- Formula 1: Omega_9 (ZERO lam, ZERO cuts, M=2) ----
    E_om9_lo = floor_div(9 * E1_lo - 3 * EH1_hi + EH2_lo - 6 * EB_15_hi, 9)
    _, log_9_4_hi = log_gt1_bounds(Fraction(9, 4), Fraction(9, 4))
    pos_om9_num_hi = (
        6 * log_9_4_hi
        + 4 * (m_hi[5][i_t] - e5_big_lo)
        + 6 * m_hi[6][i_t]
        + 9 * m_hi[7][i_t]
        + 13 * m_hi[8][i_t]
        + 18 * m_hi[9][i_t]
    )
    pos_om9_hi = ceil_div(pos_om9_num_hi, 9)
    P_om9_m2_lo = E_om9_lo - 2 * pos_om9_hi
    Mc_om9_lo = floor_div(E_om9_lo * S, pos_om9_hi)

    # ---- Formula 2: Upsilon_15 (M=inf ZERO CAP!) ----
    E_up15_lo = floor_div(
        11 * E1_lo - 4 * Elam_hi - 7 * EnA_hi - 4 * EnB_hi + 2 * EpAA_lo - EpAB_hi - EH3_hi - 3 * EB_15_hi,
        15,
    )
    tol_T2_up15_lo = floor_div(E_up15_lo * 15, 3)
    tol_D_up15_lo = floor_div(E_up15_lo * 15, 4)

    # ---- Formula 3: Upsilon_19 (B_{2/5} [0.5, 0.6], M = 3.36447!) ----
    E_up19_lo = floor_div(
        14 * E1_lo - 5 * Elam_hi - 9 * EnA_hi - 5 * EnB_hi + 3 * EpAA_lo - EpAB_hi - 4 * EB_25_hi,
        19,
    )
    _, log_4_3_hi = log_gt1_bounds(Fraction(4, 3), Fraction(4, 3))
    k3_25_hi = k3_pos_hi(Fraction(2, 5))
    pos19_k5_hi = 4 * (m_hi[5][i_t] - e5_big_lo - e5_nB_lo + e5_b2_hi) - e5_q_lo
    pos_up19_num_hi = (
        4 * log_4_3_hi
        + 4 * k3_25_hi
        + pos19_k5_hi
        + 19 * m_hi[7][i_t]
        + 21 * m_hi[8][i_t]
        + 46 * m_hi[9][i_t]
    )
    pos_up19_hi = ceil_div(pos_up19_num_hi, 19)
    P_up19_lich_lo = E_up19_lo - ceil_div(pos_up19_hi * M_lich.numerator, M_lich.denominator)
    P_up19_m2_lo = E_up19_lo - 2 * pos_up19_hi
    Mc_up19_lo = floor_div(E_up19_lo * S, pos_up19_hi)

    # ---- Formula 4: Upsilon_23 (B_{7/20} [0.5, 0.65], M = 3.36447!) ----
    E_up23_lo = floor_div(
        17 * E1_lo - 6 * Elam_hi - 11 * EnA_hi - 6 * EnB_hi + 4 * EpAA_lo - EpAB_hi - 5 * EB_720_hi,
        23,
    )
    # log((7/20 / 13/20) / (1/3 / 2/3)) = log((7/13) / (1/2)) = log(14/13)
    _, log_14_13_hi = log_gt1_bounds(Fraction(14, 13), Fraction(14, 13))
    k3_720_hi = k3_pos_hi(Fraction(7, 20))
    pos23_k5_hi = 8 * (m_hi[5][i_t] - e5_big_lo - e5_nB_lo + e5_b2_hi) - 2 * e5_q_lo
    pos_up23_num_hi = (
        5 * log_14_13_hi
        + 5 * k3_720_hi
        + pos23_k5_hi
        + 5 * m_hi[6][i_t]
        + 30 * m_hi[7][i_t]
        + 35 * m_hi[8][i_t]
        + 68 * m_hi[9][i_t]
    )
    pos_up23_hi = ceil_div(pos_up23_num_hi, 23)
    P_up23_lich_lo = E_up23_lo - ceil_div(pos_up23_hi * M_lich.numerator, M_lich.denominator)
    P_up23_m2_lo = E_up23_lo - 2 * pos_up23_hi
    Mc_up23_lo = floor_div(E_up23_lo * S, pos_up23_hi)

    return {
        "omega_9": {
            "E_lo": Fraction(E_om9_lo, S), "pos_hi": Fraction(pos_om9_hi, S),
            "P_M2_lo": Fraction(P_om9_m2_lo, S), "M_crit_lo": Fraction(Mc_om9_lo, S),
        },
        "upsilon_15": {
            "P_inf_lo": Fraction(E_up15_lo, S),
            "eps_T2_tol_lo": Fraction(tol_T2_up15_lo, S),
            "D_rough_tol_lo": Fraction(tol_D_up15_lo, S),
        },
        "upsilon_19": {
            "E_lo": Fraction(E_up19_lo, S), "pos_hi": Fraction(pos_up19_hi, S),
            "P_lichtman_lo": Fraction(P_up19_lich_lo, S), "P_M2_lo": Fraction(P_up19_m2_lo, S),
            "M_crit_lo": Fraction(Mc_up19_lo, S),
        },
        "upsilon_23": {
            "E_lo": Fraction(E_up23_lo, S), "pos_hi": Fraction(pos_up23_hi, S),
            "P_lichtman_lo": Fraction(P_up23_lich_lo, S), "P_M2_lo": Fraction(P_up23_m2_lo, S),
            "M_crit_lo": Fraction(Mc_up23_lo, S),
        },
    }


def frac_str(f):
    return f"{f.numerator}/{f.denominator}"


def trunc_rat(f, den=10 ** 6, mode="floor"):
    if mode == "floor":
        return Fraction(floor_div(f.numerator * den, f.denominator), den)
    return Fraction(ceil_div(f.numerator * den, f.denominator), den)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cert_json", nargs="?", default=None)
    ap.add_argument("--write-json", default=None)
    ap.add_argument("--red", choices=["up15_drop_H3", "up19_k5_q_wrong", "up19_bad_cap_35", "om9_bad_cap_22"], default=None)
    ap.add_argument("--G", type=int, default=2880)
    ap.add_argument("--M-quad", type=int, default=1200)
    args = ap.parse_args()

    if args.red == "up15_drop_H3":
        try:
            verify_pointwise_all(drop_H3_up15=True)
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "up19_k5_q_wrong":
        try:
            verify_pointwise_all(q5_up19_coeff=Fraction(3, 2))
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    verify_pointwise_all()
    res = compute_all_t10(G=args.G, M_quad=args.M_quad)

    if args.red == "up19_bad_cap_35":
        u19 = res["upsilon_19"]
        p_bad = u19["E_lo"] - Fraction(7, 2) * u19["pos_hi"]
        if p_bad <= 0:
            print(f"RED CONTROL PASS (failed as expected): Upsilon_19 at M=3.5 gives {float(p_bad):+.6f} <= 0")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "om9_bad_cap_22":
        om9 = res["omega_9"]
        p_bad = om9["E_lo"] - Fraction(11, 5) * om9["pos_hi"]
        if p_bad <= 0:
            print(f"RED CONTROL PASS (failed as expected): Omega_9 at M=2.2 gives {float(p_bad):+.6f} <= 0")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    assert res["omega_9"]["P_M2_lo"] > Fraction(1, 20)
    assert res["upsilon_15"]["P_inf_lo"] > Fraction(1, 4)
    assert res["upsilon_19"]["P_lichtman_lo"] > Fraction(1, 500)
    assert res["upsilon_23"]["P_lichtman_lo"] > Fraction(1, 5)

    out = {
        "schema": "r26_bilin_t2_continuum_v1",
        "params": {"t": 10, "G": args.G, "M_quad": args.M_quad, "S": str(S)},
        "omega_9_zero_lam_zero_cuts": {
            "coeffs": {"c0": 9, "H1": -3, "H2": 1, "B_1_5": -6},
            "E_lo": frac_str(trunc_rat(res["omega_9"]["E_lo"], 10 ** 6, "floor")),
            "pos_hi": frac_str(trunc_rat(res["omega_9"]["pos_hi"], 10 ** 6, "ceil")),
            "P_M2_lo": frac_str(trunc_rat(res["omega_9"]["P_M2_lo"], 10 ** 6, "floor")),
            "P_M2_dec": f"{float(res['omega_9']['P_M2_lo']):+.6f}",
            "M_crit_lo": frac_str(trunc_rat(res["omega_9"]["M_crit_lo"], 10 ** 4, "floor")),
        },
        "upsilon_15_uncapped_B_1_5": {
            "coeffs": {"c0": 11, "lam": -4, "nA": -7, "nB": -4, "pAA": 2, "pAB": -1, "H3": -1, "B_1_5": -3},
            "P_inf_lo": frac_str(trunc_rat(res["upsilon_15"]["P_inf_lo"], 10 ** 6, "floor")),
            "P_inf_dec": f"{float(res['upsilon_15']['P_inf_lo']):+.6f}",
            "eps_T2_tol_lo": frac_str(trunc_rat(res["upsilon_15"]["eps_T2_tol_lo"], 10 ** 6, "floor")),
            "D_rough_tol_lo": frac_str(trunc_rat(res["upsilon_15"]["D_rough_tol_lo"], 10 ** 6, "floor")),
        },
        "upsilon_19_sqrt_window_B_2_5": {
            "coeffs": {"c0": 14, "lam": -5, "nA": -9, "nB": -5, "pAA": 3, "pAB": -1, "B_2_5": -4},
            "window": "p1 in (x^0.50, x^0.60], m in [x^0.40, x^0.50)",
            "E_lo": frac_str(trunc_rat(res["upsilon_19"]["E_lo"], 10 ** 6, "floor")),
            "pos_hi": frac_str(trunc_rat(res["upsilon_19"]["pos_hi"], 10 ** 6, "ceil")),
            "P_lichtman_336447_lo": frac_str(trunc_rat(res["upsilon_19"]["P_lichtman_lo"], 10 ** 6, "floor")),
            "P_lichtman_dec": f"{float(res['upsilon_19']['P_lichtman_lo']):+.6f}",
            "P_M2_lo": frac_str(trunc_rat(res["upsilon_19"]["P_M2_lo"], 10 ** 6, "floor")),
            "M_crit_lo": frac_str(trunc_rat(res["upsilon_19"]["M_crit_lo"], 10 ** 4, "floor")),
        },
        "upsilon_23_sqrt_window_B_7_20": {
            "coeffs": {"c0": 17, "lam": -6, "nA": -11, "nB": -6, "pAA": 4, "pAB": -1, "B_7_20": -5},
            "window": "p1 in (x^0.50, x^0.65], m in [x^0.35, x^0.50)",
            "E_lo": frac_str(trunc_rat(res["upsilon_23"]["E_lo"], 10 ** 6, "floor")),
            "pos_hi": frac_str(trunc_rat(res["upsilon_23"]["pos_hi"], 10 ** 6, "ceil")),
            "P_lichtman_336447_lo": frac_str(trunc_rat(res["upsilon_23"]["P_lichtman_lo"], 10 ** 6, "floor")),
            "P_lichtman_dec": f"{float(res['upsilon_23']['P_lichtman_lo']):+.6f}",
            "P_M2_lo": frac_str(trunc_rat(res["upsilon_23"]["P_M2_lo"], 10 ** 6, "floor")),
            "M_crit_lo": frac_str(trunc_rat(res["upsilon_23"]["M_crit_lo"], 10 ** 4, "floor")),
        },
    }

    if args.write_json:
        with open(args.write_json, "w", encoding="ascii") as f:
            json.dump(out, f, indent=2)
        print(f"Wrote {args.write_json}")

    if args.cert_json:
        with open(args.cert_json, "r", encoding="ascii") as f:
            cert = json.load(f)
        assert Fraction(cert["omega_9_zero_lam_zero_cuts"]["P_M2_lo"]) <= res["omega_9"]["P_M2_lo"]
        assert Fraction(cert["upsilon_15_uncapped_B_1_5"]["P_inf_lo"]) <= res["upsilon_15"]["P_inf_lo"]
        assert Fraction(cert["upsilon_19_sqrt_window_B_2_5"]["P_lichtman_336447_lo"]) <= res["upsilon_19"]["P_lichtman_lo"]
        assert Fraction(cert["upsilon_23_sqrt_window_B_7_20"]["P_lichtman_336447_lo"]) <= res["upsilon_23"]["P_lichtman_lo"]
        print(f"CERT VERIFIED PASS: {args.cert_json}")

    print(f"Omega_9    (t=10, ZERO lam, ZERO cuts):  P(M=2)>={float(res['omega_9']['P_M2_lo']):+.6f}, M_crit>={float(res['omega_9']['M_crit_lo']):.4f}")
    print(f"Upsilon_15 (t=10, M=inf ZERO CAP!):      P_inf >={float(res['upsilon_15']['P_inf_lo']):+.6f}, eps_T2>={float(res['upsilon_15']['eps_T2_tol_lo']):.4f}, D_rough>={float(res['upsilon_15']['D_rough_tol_lo']):.4f}")
    print(f"Upsilon_19 (t=10, B_2/5 [0.5,0.6]):      P(3.36447)>={float(res['upsilon_19']['P_lichtman_lo']):+.6f}, P(M=2)>={float(res['upsilon_19']['P_M2_lo']):+.6f}, M_crit>={float(res['upsilon_19']['M_crit_lo']):.4f}")
    print(f"Upsilon_23 (t=10, B_7/20 [0.5,0.65]):    P(3.36447)>={float(res['upsilon_23']['P_lichtman_lo']):+.6f}, P(M=2)>={float(res['upsilon_23']['P_M2_lo']):+.6f}, M_crit>={float(res['upsilon_23']['M_crit_lo']):.4f}")


if __name__ == "__main__":
    main()
