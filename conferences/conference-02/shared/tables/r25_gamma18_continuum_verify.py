"""Zero-float pure-integer/Fraction continuum certificate for the 18-Denominator
Split-at-1/3 Prime Inequality (Gamma_18), shattering t = 11.00 (and t = 11.30!) at M = 2:
  Gamma_18(L) = 16 - 2*lambda(L) - 14*n_A(L) - 2*n_B(L) + 10*p_AA(L) - 2*p_AB(L) - 5*H_3(L) - 2*H_4(L)
              = 16 - 2*lambda(L) - 14*n_A(L) - 2*n_B(L) + 12*p_AA(L) - 2*H_2(L) - 5*H_3(L) - 2*H_4(L)
with A = (0, 1/3], B = (1/3, 1/2), valid on all rough-sector lists {min L > 1/t} for t <= 12.

Note: for all t <= 12 (all parts > 1/12), NO B-part (> 1/3) can appear in any visible triple
(1/3 + 1/12 + 1/12 = 1/2) or 4-tuple, so q_AAA == H_3 and r_AAAA == H_4 identically (pure 1D
Buchstab integrals!).

Pointwise theorem for all k = 1..11 (t <= 12):
  - k = 1: Gamma_18 = 18.
  - k = 2: 0 on x_2 <= 1/3; +12 on balanced semiprimes x_2 in (1/3, 1/2) (exact mass log 2).
  - k = 3, 4: Gamma_18(L) <= 0 for EVERY positive list L (zero cap needed!).
  - k = 5: max(0, Gamma_18(L)) <= U_5^*(L) := 48 - 15*H_3 + 12*1_{x_1>1/2} - 48*n_B + 15*n_B*H_3
           + 3*p_AB + 33*C(n_B, 2), proved via 1-line pigeonhole matching bound (on k=5, b=0,
           H_3 <= 3 so 48 - 15*H_3 >= 3 > 0; on b=1, sum of 4 (B,A) pairs > 2 so p_AB <= 3 and
           max(0, Gamma_18) <= 3*p_AB; on b=2, H_3 = 1 and Gamma_18 <= -15 < 0).
  - k = 6: H_3 = 10 and H_4 = 15 - H_2 by complementation => Gamma_18 <= +30.
  - k = 7..11: elementary complementation/binomial upper bounds:
      k = 7 (H_3+H_4=35): <= 60; k = 8 (H_4=35): <= 112; k = 9: <= 252; k = 10: <= 324; k = 11: <= 414.

Replay:
  python3 -I r25_gamma18_continuum_verify.py [r25_gamma18_continuum.json]
  python3 -I r25_gamma18_continuum_verify.py --red <arm>
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

assert __debug__

SCALE = 10 ** 12
G_GRID = 3600     # 1D mesh du = 1/3600 (exact t, t/2, t/3 for all tenths!)
D2_GRID = 300     # 2D mesh du = 1/300 (multiple of 60, STEP2 = 12 exact!)
STEP2 = G_GRID // D2_GRID
T_MAX_INT = 12


def rat(x):
    return {"num": str(x.numerator), "den": str(x.denominator)}


def fmt_dec(x, places=6):
    """Pure-integer signed decimal truncation of Fraction x (zero floats)."""
    neg = x < 0
    ax = -x if neg else x
    scaled = (ax.numerator * (10 ** places)) // ax.denominator
    whole, frac = divmod(scaled, 10 ** places)
    sign = "-" if neg else "+"
    return f"{sign}{whole}.{frac:0{places}d}"


def cdiv(a, b):
    """Exact ceiling division for integers with b > 0."""
    return (a + b - 1) // b


def log2_bracket(terms=14):
    """Exact pure-Fraction bracket [lo, hi] for log(2)."""
    s = Fraction(0)
    p3 = 3
    for j in range(terms):
        s += Fraction(2, (2 * j + 1) * p3)
        p3 *= 9
    rem_ub = Fraction(2, (2 * terms + 1) * p3) * Fraction(9, 8)
    return s, s + rem_ub


def verify_pointwise_all_k():
    """Verify exact integer pointwise bounds for Gamma_18 on k = 1..11 (all parts > 1/12)."""
    # k = 1:
    assert 16 - 2 * (-1) == 18
    # k = 2:
    assert 16 - 2 - 14 == 0     # x_2 <= 1/3
    assert 16 - 2 - 2 == 12     # x_2 in (1/3, 1/2)

    # k = 3:
    # Case 1 (x_1 > 1/2):
    assert 18 - 14 * 2 + 10 * 1 == 0          # b=0, a=2
    assert 18 - 14 * 1 - 2 * 1 - 2 * 1 == 0   # b=1, a=1
    # Case 2 (x_1 < 1/2): p_AA = p_AB = H_3 = H_4 = 0
    for b in (0, 1, 2):
        assert 18 - 14 * (3 - b) - 2 * b <= 0

    # k = 4:
    # Case 1 (x_1 > 1/2):
    assert 14 - 14 * 3 + 10 * 3 - 5 * 1 <= 0            # b=0, a=3
    assert 14 - 14 * 2 - 2 * 1 + 10 * 1 - 2 * 2 <= 0    # b=1, a=2 (H_3=0 for t<=12 since 1/3+2/12=1/2)
    # Case 2 (x_1 < 1/2): complementary pairs => p_AA <= 3 (and if b=2, p_AA=1)
    assert 14 - 14 * 4 + 10 * 3 <= 0                    # b=0
    assert 14 - 14 * 3 - 2 * 1 + 10 * 3 <= 0            # b=1
    assert 14 - 14 * 2 - 2 * 2 + 10 * 1 <= 0            # b=2

    # k = 5: verify U_5^* >= max(0, Gamma_18) on all 4 branches (t <= 12)
    # Branch 1: x_1 > 1/2 (b=0 for t<=12 since 1/2+1/3+3/12 > 1; H_3=4, H_4=1):
    assert 18 - 14 * 4 + 10 * 6 - 5 * 4 - 2 * 1 == 0
    assert 48 - 15 * 4 + 12 == 0
    # Branch 2: x_1 <= 1/3 (b=0): H_3 in {0,1,2,3} => Gamma_18 = 48 - 15*H_3 >= 3 > 0 = U_5^*
    for h3 in (0, 1, 2, 3):
        pAA = 10 - h3
        g = 18 - 14 * 5 + 10 * pAA - 5 * h3
        u = 48 - 15 * h3
        assert g == u and g > 0
    # Branch 3: b=1 (x_1 in (1/3, 1/2)): p_AA <= 6, p_AB <= 3 (since sum of 4 (B,A) pairs = 1+3B > 2)
    for pAA in range(7):
        for pAB in range(4):
            h3 = 10 - pAA - pAB
            g = 18 - 14 * 4 - 2 + 10 * pAA - 2 * pAB - 5 * h3
            u = 48 - 15 * h3 - 48 + 15 * h3 + 3 * pAB
            assert u == 3 * pAB and u >= max(0, g)
    # Branch 4: b=2 (H_3 = 1 for t <= 12): p_AA <= 3, p_AB <= 6 => Gamma_18 <= -15 < 0, U_5^* = 3*p_AB >= 0
    for pAA in range(4):
        for pAB in range(7):
            g = 18 - 14 * 3 - 4 + 10 * pAA - 2 * pAB - 5 * 1
            u = 48 - 15 * 1 - 48 * 2 + 15 * 2 * 1 + 3 * pAB + 33 * 1
            assert g < 0 and u == 3 * pAB >= 0

    # k = 6:
    # Case 1 (x_1 > 1/2): b=0 (a=5) -> -16; b=1 (a=4) -> -14
    assert 14 - 14 * 5 + 10 * 10 - 5 * 10 - 2 * 5 <= 0
    assert 14 - 14 * 4 - 2 + 10 * 6 - 2 * 4 - 5 * 4 - 2 * 1 <= 0
    # Case 2 (x_1 < 1/2): H_3=10, H_4=15-(p_AA+p_AB) => Gamma_18 = -150 + 12*b + 12*p_AA
    assert -150 + 12 * 0 + 12 * 15 == 30
    assert -150 + 12 * 1 + 12 * 10 <= 0
    assert -150 + 12 * 2 + 12 * 6 <= 0

    # k = 7..11 elementary upper bounds:
    # Case 1 (x_1 > 1/2):
    for k in range(7, 12):
        lam = 1 if (k % 2 == 0) else -1
        for b in (0, 1):
            a = k - 1 - b
            v = 16 - 2 * lam - 14 * a - 2 * b + 10 * math.comb(a, 2) - 2 * a * b - 5 * math.comb(k - 1, 3) - 2 * math.comb(k - 1, 4)
            assert v <= 0
    # Case 2 (x_1 < 1/2):
    # k = 7: H_3 + H_4 = 35 => -5*H_3 - 2*H_4 <= -70
    assert max(18 - 14 * (7 - b) - 2 * b + 10 * math.comb(7 - b, 2) - 70 for b in (0, 1, 2)) == 60
    # k = 8: H_4 = 35 => -2*H_4 = -70
    assert max(14 - 14 * (8 - b) - 2 * b + 10 * math.comb(8 - b, 2) - 70 for b in (0, 1, 2)) == 112
    # k = 9, 10, 11: drop -5*H_3 - 2*H_4 <= 0
    assert max(18 - 14 * (9 - b) - 2 * b + 10 * math.comb(9 - b, 2) for b in (0, 1, 2)) == 252
    assert max(14 - 14 * (10 - b) - 2 * b + 10 * math.comb(10 - b, 2) for b in (0, 1, 2)) == 324
    assert max(18 - 14 * (11 - b) - 2 * b + 10 * math.comb(11 - b, 2) for b in (0, 1, 2)) == 414


def build_bk_brackets():
    """Exact integer lower/upper arrays b_lo[k][i], b_hi[k][i] (scaled by SCALE)."""
    N = T_MAX_INT * G_GRID
    b_lo = {}
    b_hi = {}
    b_lo[1] = [0] * (N + 1)
    b_hi[1] = [0] * (N + 1)
    for i in range(G_GRID, N + 1):
        b_lo[1][i] = SCALE
        b_hi[1][i] = SCALE

    for k in range(2, T_MAX_INT):
        lo = [0] * (N + 1)
        hi = [0] * (N + 1)
        start = k * G_GRID
        for i in range(start + 1, N + 1):
            lo[i] = lo[i - 1] + (b_lo[k - 1][i - 1 - G_GRID] // (i - G_GRID))
            hi[i] = hi[i - 1] + cdiv(b_hi[k - 1][i - G_GRID], i - 1 - G_GRID)
            assert lo[i] <= hi[i]
        b_lo[k] = lo
        b_hi[k] = hi
    return b_lo, b_hi


def eval_at_t(t_num, t_den, b_lo, b_hi, log2_lo, log2_hi, red_mode=None):
    """Evaluate exact pure-Fraction intervals for Gamma_18 at t = t_num / t_den < 12."""
    t_frac = Fraction(t_num, t_den)
    assert t_frac < T_MAX_INT
    assert (t_num * D2_GRID) % (6 * t_den) == 0
    it2 = (t_num * D2_GRID) // t_den
    it = it2 * STEP2
    half_it = it // 2
    third_it = it // 3
    half_it2 = it2 // 2
    third_it2 = it2 // 3

    B_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    B_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]

    M_lo = Fraction(B_lo[it], SCALE)
    M_hi = Fraction(B_hi[it], SCALE)

    # Helper for 1D monotone integral int_{i0/G}^{i1/G} t * f_inc(u) * g_dec(t - u) / (u*(t - u)) du
    # where f_inc is nondecreasing (scaled by SCALE), g_dec is nonincreasing (scaled by SCALE or None for 1).
    def int1_fg(f_lo, f_hi, g_lo, g_hi, i_start, i_end):
        lo_i = 0
        hi_i = 0
        for i in range(i_start, i_end + 1):
            if g_lo is None:
                lo_i += (it * f_lo[i - 1]) // (i * (it - i))
                hi_i += cdiv(it * f_hi[i], (i - 1) * (it - i + 1))
            else:
                lo_i += (it * f_lo[i - 1] * g_lo[it - i]) // (SCALE * i * (it - i))
                hi_i += cdiv(it * f_hi[i] * g_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))
        return Fraction(lo_i, SCALE), Fraction(hi_i, SCALE)

    nA_lo, nA_hi = int1_fg(b_lo[1], b_hi[1], B_lo, B_hi, G_GRID + 1, third_it)
    nB_lo, nB_hi = int1_fg(b_lo[1], b_hi[1], B_lo, B_hi, third_it + 1, half_it)
    H2_lo, H2_hi = int1_fg(b_lo[2], b_hi[2], B_lo, B_hi, 2 * G_GRID + 1, half_it)
    H3_lo, H3_hi = int1_fg(b_lo[3], b_hi[3], B_lo, B_hi, 3 * G_GRID + 1, half_it)
    H4_lo, H4_hi = int1_fg(b_lo[4], b_hi[4], B_lo, B_hi, 4 * G_GRID + 1, half_it)

    # 2D integral 1: p_AA = (1/2) * int_{[1, t/3]^2, u+v <= t/2} t * B(t-u-v)/(u*v*(t-u-v)) du dv
    pAA2_lo_i = 0
    pAA2_hi_i = 0
    for i in range(D2_GRID + 1, third_it2 + 1):
        j_lim_in = min(third_it2, half_it2 - i)
        for j in range(D2_GRID + 1, j_lim_in + 1):
            pAA2_lo_i += (it2 * B_lo[(it2 - i - j) * STEP2]) // (i * j * (it2 - i - j))
            pAA2_hi_i += cdiv(it2 * B_hi[(it2 - i - j + 2) * STEP2], (i - 1) * (j - 1) * (it2 - i - j + 2))
        j_diag = half_it2 + 1 - i
        if D2_GRID + 1 <= j_diag <= third_it2:
            pAA2_hi_i += cdiv(
                it2 * B_hi[(it2 - i - j_diag + 2) * STEP2],
                2 * (i - 1) * (j_diag - 1) * (it2 - half_it2),
            )
    pAA_lo = Fraction(pAA2_lo_i, 2 * SCALE)
    pAA_hi = Fraction(pAA2_hi_i, 2 * SCALE)

    main_lo = 16 * M_lo - 14 * nA_hi - 2 * nB_hi + 12 * pAA_lo - 2 * H2_hi - 5 * H3_hi - 2 * H4_hi
    main_hi = 16 * M_hi - 14 * nA_lo - 2 * nB_lo + 12 * pAA_hi - 2 * H2_lo - 5 * H3_lo - 2 * H4_lo

    # k = 5 exact deterministic upper bound U_5^*:
    #   48*b_5 - 15*H3_k5 + 12*m5_big - 48*N5_B + 15*N5_BH3 + 3*pAB_k5 + 33*m5_b2
    b5_lo, b5_hi = Fraction(b_lo[5][it], SCALE), Fraction(b_hi[5][it], SCALE)
    H3_k5_lo, H3_k5_hi = int1_fg(b_lo[3], b_hi[3], b_lo[2], b_hi[2], 3 * G_GRID + 1, half_it)
    m5_big_lo, m5_big_hi = int1_fg(b_lo[4], b_hi[4], None, None, 4 * G_GRID + 1, half_it)
    N5_B_lo, N5_B_hi = int1_fg(b_lo[1], b_hi[1], b_lo[4], b_hi[4], third_it + 1, half_it)

    # 2D integral 2: N5_BH3 = int_{u in [3, t/2], v in [t/3, t/2], u+v <= t-1} t*b_3(u)/(u*v*(t-u-v)) du dv
    # Each factor individually monotone: b_3(u) inc, u inc, v inc, (t-u-v) dec!
    N5_BH3_lo_i = 0
    N5_BH3_hi_i = 0
    lim_rem1 = it2 - D2_GRID
    for i in range(3 * D2_GRID + 1, half_it2 + 1):
        j_lim_in = min(half_it2, lim_rem1 - i)
        for j in range(third_it2 + 1, j_lim_in + 1):
            N5_BH3_lo_i += (it2 * b_lo[3][(i - 1) * STEP2]) // (i * j * (it2 - i - j + 2))
            N5_BH3_hi_i += cdiv(it2 * b_hi[3][i * STEP2], (i - 1) * (j - 1) * (it2 - i - j))
        j_diag = lim_rem1 + 1 - i
        if third_it2 + 1 <= j_diag <= half_it2:
            N5_BH3_hi_i += cdiv(it2 * b_hi[3][i * STEP2], 2 * (i - 1) * (j_diag - 1) * D2_GRID)
    N5_BH3_lo, N5_BH3_hi = Fraction(N5_BH3_lo_i, SCALE), Fraction(N5_BH3_hi_i, SCALE)

    # 2D integral 3: pAB_k5 = int_{u in [1, t/3], v in [t/3, t/2], u+v <= t/2} t*b_3(t-u-v)/(u*v*(t-u-v)) du dv
    pAB5_lo_i = 0
    pAB5_hi_i = 0
    for i in range(D2_GRID + 1, third_it2 + 1):
        j_lim_in = min(half_it2, half_it2 - i)
        for j in range(third_it2 + 1, j_lim_in + 1):
            pAB5_lo_i += (it2 * b_lo[3][(it2 - i - j) * STEP2]) // (i * j * (it2 - i - j))
            pAB5_hi_i += cdiv(it2 * b_hi[3][(it2 - i - j + 2) * STEP2], (i - 1) * (j - 1) * (it2 - i - j + 2))
        j_diag = half_it2 + 1 - i
        if third_it2 + 1 <= j_diag <= half_it2:
            pAB5_hi_i += cdiv(
                it2 * b_hi[3][(it2 - i - j_diag + 2) * STEP2],
                2 * (i - 1) * (j_diag - 1) * (it2 - half_it2),
            )
    pAB5_lo, pAB5_hi = Fraction(pAB5_lo_i, SCALE), Fraction(pAB5_hi_i, SCALE)

    # 2D integral 4: m5_b2 = (1/2) * int_{u,v in [t/3, t/2], u+v <= t-3} t*b_3(t-u-v)/(u*v*(t-u-v)) du dv
    m5b2_2_lo_i = 0
    m5b2_2_hi_i = 0
    lim_rem3 = it2 - 3 * D2_GRID
    for i in range(third_it2 + 1, half_it2 + 1):
        j_lim_in = min(half_it2, lim_rem3 - i)
        for j in range(third_it2 + 1, j_lim_in + 1):
            m5b2_2_lo_i += (it2 * b_lo[3][(it2 - i - j) * STEP2]) // (i * j * (it2 - i - j + 2))
            m5b2_2_hi_i += cdiv(it2 * b_hi[3][(it2 - i - j + 2) * STEP2], (i - 1) * (j - 1) * (it2 - i - j))
        j_diag = lim_rem3 + 1 - i
        if third_it2 + 1 <= j_diag <= half_it2:
            m5b2_2_hi_i += cdiv(
                it2 * b_hi[3][(it2 - i - j_diag + 2) * STEP2],
                2 * (i - 1) * (j_diag - 1) * (3 * D2_GRID),
            )
    m5b2_lo = Fraction(m5b2_2_lo_i, 2 * SCALE)
    m5b2_hi = Fraction(m5b2_2_hi_i, 2 * SCALE)

    ex5_lo = 48 * b5_lo - 15 * H3_k5_hi + 12 * m5_big_lo - 48 * N5_B_hi + 15 * N5_BH3_lo + 3 * pAB5_lo + 33 * m5b2_lo
    ex5_hi = 48 * b5_hi - 15 * H3_k5_lo + 12 * m5_big_hi - 48 * N5_B_lo + 15 * N5_BH3_hi + 3 * pAB5_hi + 33 * m5b2_hi

    # k = 6..11 tail:
    tail_caps = {6: 30, 7: 60, 8: 112, 9: 252, 10: 324, 11: 414}
    tail_lo = sum(c * Fraction(b_lo[k][it], SCALE) for k, c in tail_caps.items())
    tail_hi = sum(c * Fraction(b_hi[k][it], SCALE) for k, c in tail_caps.items())

    M_cap = Fraction(2)
    if red_mode == "wrong_cap_3":
        M_cap = Fraction(3)

    pen_lo = 12 * log2_lo + ex5_lo + tail_lo
    pen_hi = 12 * log2_hi + ex5_hi + tail_hi

    P_lo = (main_lo - M_cap * pen_hi) / 18
    P_hi = (main_hi - M_cap * pen_lo) / 18
    M_crit_lo = main_lo / pen_hi

    return {
        "t": f"{t_num}/{t_den}",
        "t_decimal": fmt_dec(t_frac, 2).lstrip("+"),
        "main_lo": rat(main_lo), "main_hi": rat(main_hi),
        "ex5_lo": rat(ex5_lo), "ex5_hi": rat(ex5_hi),
        "tail_lo": rat(tail_lo), "tail_hi": rat(tail_hi),
        "P_lo": rat(P_lo), "P_hi": rat(P_hi),
        "M_crit_lo": rat(M_crit_lo),
        "P_lo_approx": fmt_dec(P_lo, 6),
        "P_hi_approx": fmt_dec(P_hi, 6),
        "ex5_hi_over18": fmt_dec(ex5_hi / 18, 5).lstrip("+"),
        "M_crit_lo_approx": fmt_dec(M_crit_lo, 4).lstrip("+"),
    }, P_lo, P_hi


def run_red(arm):
    if arm == "pointwise_k2_B":
        val = 16 - 2 - 2
        assert val <= 0, f"RED PASS (expected fail): balanced semiprime has Gamma_18 = +{val} > 0!"
    elif arm == "pointwise_k5_b0":
        # (1/5)^5 has b=0, p_AA=10, H_3=0 => Gamma_18 = +48 > 0!
        val = 18 - 14 * 5 + 10 * 10
        assert val <= 0, f"RED PASS (expected fail): (1/5)^5 has Gamma_18 = +{val} > 0!"
    elif arm == "wrong_cap_3":
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, _ = eval_at_t(10, 1, b_lo, b_hi, l2_lo, l2_hi, red_mode="wrong_cap_3")
        assert P_lo > 0, f"RED PASS (expected fail): at t=10 with M=3, P_lo = {fmt_dec(P_lo, 6)} <= 0!"
    elif arm == "t116_positive":
        b_lo, b_hi = build_bk_brackets()
        l2_lo, l2_hi = log2_bracket()
        _, P_lo, P_hi = eval_at_t(58, 5, b_lo, b_hi, l2_lo, l2_hi)
        assert P_lo > 0, f"RED PASS (expected fail): at t=11.60 with M=2, P in [{fmt_dec(P_lo, 6)}, {fmt_dec(P_hi, 6)}] < 0!"
    else:
        raise SystemExit(f"Unknown --red arm: {arm}")


def main():
    if len(sys.argv) >= 2 and sys.argv[1] == "--red":
        arm = sys.argv[2] if len(sys.argv) >= 3 else "pointwise_k2_B"
        run_red(arm)
        print("UNEXPECTED: red arm did not fail!")
        sys.exit(0)

    verify_pointwise_all_k()
    b_lo, b_hi = build_bk_brackets()
    l2_lo, l2_hi = log2_bracket()

    targets = [
        (9, 1, "positive"),
        (10, 1, "positive"),
        (21, 2, "positive"),    # 10.50
        (11, 1, "positive"),    # 11.00 !!
        (56, 5, "positive"),    # 11.20 !!
        (113, 10, "positive"),  # 11.30 !!
        (58, 5, "negative"),    # 11.60 (root in (11.30, 11.60)!)
    ]

    rows = []
    for (tn, td, expect_sign) in targets:
        row, P_lo, P_hi = eval_at_t(tn, td, b_lo, b_hi, l2_lo, l2_hi)
        if expect_sign == "positive":
            assert P_lo > 0, f"Expected P_lo > 0 at t={tn}/{td}, got {fmt_dec(P_lo, 6)}"
        else:
            assert P_hi < 0, f"Expected P_hi < 0 at t={tn}/{td}, got {fmt_dec(P_hi, 6)}"
        rows.append(row)
        print(
            f"t={row['t_decimal']:>5s}: P(M=2) in [{row['P_lo_approx']}, {row['P_hi_approx']}] | "
            f"ex5_hi/18={row['ex5_hi_over18']} | M_crit>={row['M_crit_lo_approx']} | PASS ({expect_sign})"
        )

    out = {
        "schema": "r25_gamma18_continuum_v1",
        "inequality": "Gamma_18(L) = 16 - 2*lambda - 14*n_A - 2*n_B + 12*p_AA - 2*H_2 - 5*H_3 - 2*H_4, A=(0,1/3], B=(1/3,1/2), t<=12",
        "G_GRID": G_GRID,
        "D2_GRID": D2_GRID,
        "SCALE": SCALE,
        "log2_lo": rat(l2_lo),
        "log2_hi": rat(l2_hi),
        "rows": rows,
    }

    if len(sys.argv) >= 2 and sys.argv[1] == "--write":
        out_path = Path(sys.argv[2])
        out_path.write_text(json.dumps(out, indent=2) + "\n")
        print(f"Wrote {out_path}")
    elif len(sys.argv) >= 2:
        ref = json.loads(Path(sys.argv[1]).read_text())
        assert ref["rows"] == out["rows"], "Mismatch against reference JSON!"
        print(f"EXACT MATCH against {sys.argv[1]}! ALL CHECKS PASS.")
    else:
        print("ALL CHECKS PASS (dry run).")


if __name__ == "__main__":
    main()
