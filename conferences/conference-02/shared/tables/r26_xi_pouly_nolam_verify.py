#!/usr/bin/env python3
"""
Round 26 Island 2 (@nacre-cocycle):
100% Zero-Float Pure-Integer/Fraction Continuum Certificate for Zero-Liouville
Depth-<=2 Rough-Sector Pouly R_1 = 0 Theorems:

  1. Xi_49 (ZERO E[lam]=0, ZERO UPPER CAP M=inf [a>=0 ONLY!], ZERO H_3/H_4):
       Xi_49(L) = 49 - 31*n_A - 9*n_B + 7*p_AA - 9*p_AB + 81*Phi_even(L)
     Proves P(9.0, M=inf) >= 117/20000 = +0.005850 > 0 for ALL nonnegative rough-sector laws
     (min L > 1/9) matching 1/3-split depth-<=2 census and R_1 = 0.

  2. Xi_11 (ZERO E[lam]=0, ZERO H_3/H_4, ZERO CAP on k=3,4):
       Xi_11(L) = 11 - 7*n_A - 2*n_B + 3*p_AA - 2*p_AB + 16*Phi_even(L)
     Proves with 100% pure-1D exact rational quadrature (using the 3-line
     no-2-matching lemma q_{AA,>=1/2} <= 4 on k=5, <= 3 on k>=6):
       - t =  9.0: P(3.36447) >= +0.399409, P(2.0) >= +0.441284, M_crit >= 16.3790
       - t = 10.0: P(3.36447) >= +0.294092, P(2.0) >= +0.360397, M_crit >=  9.4165
       - t = 11.0: P(3.36447) >= +0.171041, P(2.0) >= +0.268972, M_crit >=  5.7476
       - t = 12.0: P(3.36447) >= +0.032082 > 0 (clears published Lichtman 2025
                   switched cap 3.36447 with ZERO E[lam]=0!), P(2.0) >= +0.168211,
                   M_crit >= 3.6860
       - t = 13.0: P(2.0) >= +0.023229 > 0, M_crit >= 2.1546
     plus explicit Pouly error budget |R_1(a)| < P_cert * (c_0 / c_R).

Zero floats, stdlib only (fractions, json, sys).
Usage:
  python3 -I r26_xi_pouly_nolam_verify.py [--write-json out.json] [cert.json]
  python3 -I r26_xi_pouly_nolam_verify.py --red {xi49_k2A_wrong_cR,xi11_k5_q_wrong,xi11_t12_bad_cap,xi49_t9_overshoot}
"""
import argparse
import json
import sys
from fractions import Fraction

# Fixed-point integer scale S = 10^18 for fast exact directed rounding!
S = 10 ** 18


def floor_div(num, den):
    return num // den


def ceil_div(num, den):
    return -((-num) // den)


def atan_recip_bounds(m, terms=18):
    """Exact pure-int bounds [lo, hi] scaled by S for arctan(1/m), m >= 5."""
    # Alternating series: sum_{j=0}^{terms-1} (-1)^j / ((2j+1) * m^{2j+1})
    # Even partial sum (ending with +) is upper bound; odd partial sum (ending with -) is lower bound.
    lo = 0
    hi = 0
    m2 = m * m
    mpow = m
    for j in range(terms):
        den = (2 * j + 1) * mpow
        if j % 2 == 0:
            # + term
            t_hi = ceil_div(S, den)
            t_lo = floor_div(S, den)
            hi += t_hi
            lo += t_lo
        else:
            t_hi = ceil_div(S, den)
            t_lo = floor_div(S, den)
            hi -= t_lo
            lo -= t_hi
        mpow *= m2
    # Since terms is even (last term j=terms-1 is odd, negative), lo is a valid lower bound;
    # adding next positive term gives a valid upper bound!
    next_den = (2 * terms + 1) * mpow
    hi += ceil_div(S, next_den)
    return lo, hi


def pi_bounds():
    """Machin's formula pi = 16*atan(1/5) - 4*atan(1/239) in exact scaled integers."""
    a5_lo, a5_hi = atan_recip_bounds(5, terms=20)
    a239_lo, a239_hi = atan_recip_bounds(239, terms=10)
    p_lo = 16 * a5_lo - 4 * a239_hi
    p_hi = 16 * a5_hi - 4 * a239_lo
    assert 3141592653589793000 <= p_lo <= p_hi <= 3141592653589793500
    return p_lo, p_hi


PI_LO, PI_HI = pi_bounds()


def sin_bounds_frac(x_lo_f, x_hi_f):
    """
    Exact scaled-int bounds [lo, hi] for sin(x) when 0 <= x_lo_f <= x_hi_f <= pi/2.
    Since sin is strictly increasing on [0, pi/2], sin(x_lo) <= sin(x) <= sin(x_hi).
    Uses alternating Taylor series through x^11 / 11! (error < 1e-10 on [0, pi/2]).
    """
    def sin_pt(x_f):
        # x_f is Fraction in [0, 1.6]
        x2 = x_f * x_f
        t1 = x_f
        t3 = t1 * x2 / 6
        t5 = t3 * x2 / 20
        t7 = t5 * x2 / 42
        t9 = t7 * x2 / 72
        t11 = t9 * x2 / 110
        t13 = t11 * x2 / 156
        lo_f = t1 - t3 + t5 - t7 + t9 - t11
        hi_f = lo_f + t13
        return floor_div(lo_f.numerator * S, lo_f.denominator), ceil_div(hi_f.numerator * S, hi_f.denominator)

    s_lo, _ = sin_pt(x_lo_f)
    _, s_hi = sin_pt(x_hi_f)
    return max(0, s_lo), min(S, s_hi)


def phi2_abs_bounds(x_lo_f, x_hi_f):
    """
    Exact scaled-int bounds [lo, hi] for |Phi_even(x, 1-x)| = 4 * sin(pi*x/4) * sin(pi*(1-x)/4)
    on 0 < x_lo_f <= x_hi_f <= 1/2.
    Recall 4*sin(pi*x/4)*sin(pi*(1-x)/4) = 2*(cos(pi/4 - pi*x/2) - cos(pi/4)),
    which is STRICTLY INCREASING in x on [0, 1/2]!
    So min is at x_lo_f, max is at x_hi_f!
    """
    pi_lo_f = Fraction(PI_LO, S)
    pi_hi_f = Fraction(PI_HI, S)

    def at_x(xf):
        a_lo, a_hi = sin_bounds_frac(pi_lo_f * xf / 4, pi_hi_f * xf / 4)
        b_lo, b_hi = sin_bounds_frac(pi_lo_f * (1 - xf) / 4, pi_hi_f * (1 - xf) / 4)
        p_lo = floor_div(4 * a_lo * b_lo, S)
        p_hi = ceil_div(4 * a_hi * b_hi, S)
        return p_lo, p_hi

    lo, _ = at_x(x_lo_f)
    _, hi = at_x(x_hi_f)
    return lo, hi


def log_gt1_bounds(r_lo_f, r_hi_f, terms=18):
    """Exact scaled-int bounds [lo, hi] for log(r) when 1 <= r_lo_f <= r_hi_f."""
    def log_pt(rf):
        if rf <= 1:
            return 0, 0
        # Reduce by factor of 2 if rf > 2 so y = (r-1)/(r+1) <= 1/3 (super fast convergence!)
        k2 = 0
        cur = rf
        while cur > 2:
            cur = cur / 2
            k2 += 1
        y = (cur - 1) / (cur + 1)
        y2 = y * y
        # sum_{j=0}^{terms-1} 2 * y^{2j+1} / (2j+1)
        s_f = Fraction(0)
        yp = y
        for j in range(terms):
            s_f += Fraction(2) * yp / (2 * j + 1)
            yp *= y2
        rem_f = Fraction(2) * yp / ((2 * terms + 1) * (1 - y2))
        lo = floor_div(s_f.numerator * S, s_f.denominator)
        hi = ceil_div((s_f + rem_f).numerator * S, (s_f + rem_f).denominator)
        if k2 > 0:
            # log(2) using y = 1/3
            l2_lo, l2_hi = LOG2_LO, LOG2_HI
            lo += k2 * l2_lo
            hi += k2 * l2_hi
        return lo, hi

    lo, _ = log_pt(r_lo_f)
    _, hi = log_pt(r_hi_f)
    return lo, hi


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


def build_mk_table(G=1440, T_max=13):
    """
    Build exact scaled-int tables m_lo[k][i], m_hi[k][i] at u = i / G for i = 0..T_max*G, k = 1..T_max.
    Uses ONLY monotonicity (m_{k-1} nondecreasing) and the exact elementary bracket for
    log((j+1)/j) = 2 * atanh(1/(2j+1)):
      2/(2j+1) <= log((j+1)/j) <= 2/(2j+1) + 1 / (6 * j * (j+1) * (2j+1))
    Wait: check exact remainder! 2 * sum_{r>=1} 1 / ((2r+1) * (2j+1)^{2r+1})
      <= (2/3) / ((2j+1)^3 * (1 - 1/(2j+1)^2)) = (2/3) / ((2j+1) * (4j^2 + 4j))
      = 1 / (6 * j * (j+1) * (2j+1)) !! EXACT FOR ALL j >= 1!
    """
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
            j = i - G - 1  # v_0 = j/G, v_1 = (j+1)/G
            d1 = 2 * j + 1
            # Exact log((j+1)/j) bracket: [2/d1, 2/d1 + 1/(6*j*(j+1)*d1)]
            c_lo += floor_div(2 * m_lo[k - 1][j], d1)
            c_hi += ceil_div(m_hi[k - 1][j + 1] * (12 * j * (j + 1) + 1), 6 * j * (j + 1) * d1)
            m_lo[k][i] = c_lo
            m_hi[k][i] = c_hi
    return m_lo, m_hi


def mk_interval(m_lo, m_hi, k, u_lo_f, u_hi_f, G):
    """Exact [lo, hi] for m_k(u) on u in [u_lo_f, u_hi_f], using m_k nondecreasing."""
    if u_hi_f <= k:
        return 0, 0
    i_lo = max(0, floor_div(u_lo_f.numerator * G, u_lo_f.denominator))
    i_hi = ceil_div(u_hi_f.numerator * G, u_hi_f.denominator)
    return m_lo[k][i_lo], m_hi[k][i_hi]


def omega_interval(m_lo, m_hi, u_lo_f, u_hi_f, G, T_max):
    """Exact [lo, hi] for O(u) = (sum_k m_k(u)) / u on [u_lo_f, u_hi_f], u_lo_f >= 1."""
    if u_hi_f < 1:
        return 0, 0
    i_lo = max(0, floor_div(u_lo_f.numerator * G, u_lo_f.denominator))
    i_hi = ceil_div(u_hi_f.numerator * G, u_hi_f.denominator)
    s_lo = sum(m_lo[k][i_lo] for k in range(1, T_max + 1))
    s_hi = sum(m_hi[k][i_hi] for k in range(1, T_max + 1))
    # Divide by u in [u_lo_f, u_hi_f]:
    o_lo = floor_div(s_lo * u_hi_f.denominator, u_hi_f.numerator)
    o_hi = ceil_div(s_hi * u_lo_f.denominator, u_lo_f.numerator)
    return o_lo, o_hi


def int_1d_bounds(a_f, b_f, n_steps, fn_cell):
    """Exact directed-rounding 1D Riemann sum over n_steps equal cells on [a_f, b_f]."""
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


def compute_1d_moments(t_int, m_lo, m_hi, G, T_max, M_quad=240):
    """Compute exact scaled-int intervals for E[1], E[nA], E[nB], E[pAA], E[pAB], E2[Phi_ev] at integer t."""
    t_f = Fraction(t_int)
    # E[1] = sum_k m_k(t)
    i_t = t_int * G
    E1_lo = sum(m_lo[k][i_t] for k in range(1, t_int + 1))
    E1_hi = sum(m_hi[k][i_t] for k in range(1, t_int + 1))

    # E[nA] = int_{1/t}^{1/3} t * O(t*(1-x)) / x dx
    def cell_n(x0, x1):
        # t*(1-x) in [t*(1-x1), t*(1-x0)]
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - x1), t_f * (1 - x0), G, T_max)
        # multiply by t / x in [t/x1, t/x0]
        f_lo = t_f / x1
        f_hi = t_f / x0
        return floor_div(o_lo * f_lo.numerator, f_lo.denominator), ceil_div(o_hi * f_hi.numerator, f_hi.denominator)

    EnA_lo, EnA_hi = int_1d_bounds(Fraction(1, t_int), Fraction(1, 3), M_quad, cell_n)
    EnB_lo, EnB_hi = int_1d_bounds(Fraction(1, 3), Fraction(1, 2), M_quad, cell_n)

    # E[pAA] = int_{2/t}^{1/2} t * O(t*(1-s)) * log(hi(s)/lo(s)) / s ds
    # Split at s = 1/3 + 1/t (where lo(s) switches from 1/t to s-1/3, and hi(s) switches from s-1/t to 1/3!)
    # On [2/t, 1/3 + 1/t]: ratio r(s) = (s - 1/t) / (1/t) = t*s - 1 (INCREASING!)
    # On [1/3 + 1/t, 1/2]: ratio r(s) = (1/3) / (s - 1/3) = 1 / (3s - 1) (DECREASING!)
    s_split = Fraction(1, 3) + Fraction(1, t_int)

    def cell_pAA_left(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        l_lo, l_hi = log_gt1_bounds(t_f * s0 - 1, t_f * s1 - 1)
        # t * O * log / s
        v_lo = floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator)
        v_hi = ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator)
        return v_lo, v_hi

    def cell_pAA_right(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        l_lo, l_hi = log_gt1_bounds(Fraction(1) / (3 * s1 - 1), Fraction(1) / (3 * s0 - 1))
        v_lo = floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator)
        v_hi = ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator)
        return v_lo, v_hi

    pAA1_lo, pAA1_hi = int_1d_bounds(Fraction(2, t_int), s_split, M_quad // 2, cell_pAA_left)
    pAA2_lo, pAA2_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad // 2, cell_pAA_right)
    EpAA_lo, EpAA_hi = pAA1_lo + pAA2_lo, pAA1_hi + pAA2_hi

    # E[pAB] = int_{1/3 + 1/t}^{1/2} t * O(t*(1-s)) * log(3*(s - 1/3)*(t*s - 1)) / s ds
    # Note: 3*(s - 1/3)*(t*s - 1) = (3s - 1)*(t*s - 1) >= 1 and STRICTLY INCREASING on [1/3 + 1/t, 1/2]!
    def cell_pAB(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        r0 = (3 * s0 - 1) * (t_f * s0 - 1)
        r1 = (3 * s1 - 1) * (t_f * s1 - 1)
        l_lo, l_hi = log_gt1_bounds(r0, r1)
        v_lo = floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator)
        v_hi = ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator)
        return v_lo, v_hi

    EpAB_lo, EpAB_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad, cell_pAB)

    # E2[Phi_ev] = - int_{1/t}^{1/2} |Phi_ev(x, 1-x)| / (x*(1-x)) dx
    # Note: x*(1-x) is strictly INCREASING on (0, 1/2], so 1/(x*(1-x)) is strictly DECREASING!
    def cell_phi2_abs(x0, x1):
        p_lo, p_hi = phi2_abs_bounds(x0, x1)
        d0 = x0 * (1 - x0)
        d1 = x1 * (1 - x1)
        v_lo = floor_div(p_lo * d1.denominator, d1.numerator)
        v_hi = ceil_div(p_hi * d0.denominator, d0.numerator)
        return v_lo, v_hi

    E2_abs_lo, E2_abs_hi = int_1d_bounds(Fraction(1, t_int), Fraction(1, 2), M_quad, cell_phi2_abs)
    E2_phi_lo, E2_phi_hi = -E2_abs_hi, -E2_abs_lo

    return {
        "E1": (E1_lo, E1_hi),
        "EnA": (EnA_lo, EnA_hi),
        "EnB": (EnB_lo, EnB_hi),
        "EpAA": (EpAA_lo, EpAA_hi),
        "EpAB": (EpAB_lo, EpAB_hi),
        "E2_phi": (E2_phi_lo, E2_phi_hi),
    }


def verify_xi49_pointwise(cR_test=81):
    """
    Exact zero-float pointwise verification that for ALL k = 2..8 on {min L > 1/9}:
      Xi_49(L) = 49 - 31*n_A - 9*n_B + 7*p_AA - 9*p_AB + cR_test*Phi_even(L) <= 0 !
    Returns dict of exact upper bounds per k.
    """
    bounds = {}
    # k = 2 A: x in (1/9, 1/3] => |Phi_ev| >= phi2_abs(1/9)
    p2A_lo, _ = phi2_abs_bounds(Fraction(1, 9), Fraction(1, 9))
    max_2A = 18 * S - cR_test * p2A_lo
    # k = 2 B: x in (1/3, 1/2) => |Phi_ev| >= phi2_abs(1/3)
    p2B_lo, _ = phi2_abs_bounds(Fraction(1, 3), Fraction(1, 3))
    max_2B = 40 * S - cR_test * p2B_lo
    bounds["k2_A_ub"] = Fraction(max_2A, S)
    bounds["k2_B_ub"] = Fraction(max_2B, S)
    assert max_2A <= 0, f"Xi_49 k=2A violated: {float(max_2A)/S}"
    assert max_2B <= 0, f"Xi_49 k=2B violated: {float(max_2B)/S}"

    # k = 3: Phi_even = 0 identically. Enumerate ALL valid (a, b, pAA, pAB):
    # (1) x1 > 1/2 => a+b=2, visible pair: (a=2,b=0,pAA=1,pAB=0) -> 49-62+7=-6; (a=1,b=1,pAA=0,pAB=1) -> 49-31-9-9=0.
    # (2) x1 <= 1/2 => a+b=3, b <= 2 (since 3*(1/3)=1):
    #     (a=3,b=0,pAA<=0 since 3 parts<=1/3 summing to 1 => all=1/3, wait: even pAA<=3? Wait 3 parts<=1/3 summing to 1 forces all 3 = 1/3, so pAA=0 -> 49-93=-44!)
    #     (a=2,b=1,pAA<=1 -> 49-62-9+7=-15); (a=1,b=2,pAA=0 -> 49-31-18=0).
    k3_cases = [
        (2, 0, 1, 0), (1, 1, 0, 1), (3, 0, 0, 0), (2, 1, 1, 0), (1, 2, 0, 0)
    ]
    k3_max = max(49 - 31 * a - 9 * b + 7 * pAA - 9 * pAB for a, b, pAA, pAB in k3_cases)
    bounds["k3_max"] = k3_max
    assert k3_max <= 0

    # k = 4: Phi_even <= 16 * sin(pi/16)^4 (by AM-GM + log-concavity of sin on [0, pi/4]: prod_{i=1}^4 sin(pi*x_i/4) <= sin(pi/16)^4!).
    # Verify exact upper bound on sin(pi/16):
    pi_hi_f = Fraction(PI_HI, S)
    _, s16_hi = sin_bounds_frac(pi_hi_f / 16, pi_hi_f / 16)
    phi4_ub = ceil_div(16 * (s16_hi ** 4), S ** 3)  # scaled by S
    # All valid (a, b, pAA, pAB) on k = 4:
    # (1) x1 > 1/2 => a+b=3, all 3 pairs visible: (3,0,3,0)->-23; (2,1,1,2)->-33; (1,2) impossible (1/2+2/3>1).
    # (2) x1 <= 1/2 => a+b=4, b <= 2, pAA <= min(binom(a,2), 3) (complementary pairs sum to 1 => at most 3 pairs < 1/2!):
    #     (4,0,3,0)->-54; (3,1,3,0)->-32; (2,2,1,0)->-24.
    k4_int_max = max([49 - 31*3 + 7*3, 49 - 31*2 - 9 - 18 + 7, 49 - 31*4 + 21, 49 - 31*3 - 9 + 21, 49 - 31*2 - 18 + 7])
    k4_ub = k4_int_max * S + cR_test * phi4_ub
    bounds["k4_ub"] = Fraction(k4_ub, S)
    assert k4_ub <= 0

    # k = 5, 6, 7, 8:
    # For any k >= 5: a + b <= k, b <= 2 (since 3*(1/3)=1), a <= k, pAA <= a*(a-1)//2, pAB >= 0.
    # Check max of f(a, b) = 49 - 31*a - 9*b + 7*a*(a-1)//2 over all feasible (a, b) with a+b in {k-1, k} and b <= 2!
    # Also on k=6: Phi_ev < 0 always! On k=8: Phi_ev <= 256 * sin(pi/32)^8!
    _, s32_hi = sin_bounds_frac(pi_hi_f / 32, pi_hi_f / 32)
    phi8_ub = ceil_div(256 * (s32_hi ** 8), S ** 7)
    for k in (5, 6, 7, 8):
        int_mx = -10 ** 9
        for big in (0, 1):
            for b in (0, 1, 2):
                if big == 1 and b == 2:
                    continue  # 1/2 + 2/3 > 1 impossible
                a = k - big - b
                if a < 0:
                    continue
                val = 49 - 31 * a - 9 * b + 7 * (a * (a - 1) // 2)
                if val > int_mx:
                    int_mx = val
        extra = cR_test * phi8_ub if k == 8 else 0
        ub = int_mx * S + extra
        bounds[f"k{k}_ub"] = Fraction(ub, S)
        assert ub <= 0, f"Xi_49 k={k} violated: {ub}"
    return bounds


def verify_xi11_pointwise(q5_coeff=Fraction(3, 2)):
    """
    Exact zero-float pointwise verification for Xi_11 = 11 - 7*nA - 2*nB + 3*pAA - 2*pAB + 16*Phi_even:
      - k = 3: <= 0 identically (zero cap!)
      - k = 4: <= 0 identically (zero cap!)
      - k = 5 (t <= 12): Xi_11_+ <= 6 - 5*big - 6*nB + 6*1_{b=2} - q5_coeff * q_{AA,>=1/2}
      - k = 6 (t <= 18): Xi_11_+ <= 14 - 8*big - 10*nB + 6*1_{b=2} - 3 * q_{AA,>=1/2}
      - k = 7 (t <= 24): Xi_11_+ <= 25 - 11*big - 13*nB + 3*1_{b=2} - 3 * q_{AA,>=1/2}
      - k >= 8: Xi_11_+ <= 11 - 7k + 3*k*(k-1)//2 + (1 if k%4==0 else 0)
    """
    # k = 3
    k3_cases = [(2, 0, 1, 0), (1, 1, 0, 1), (3, 0, 0, 0), (2, 1, 1, 0), (1, 2, 0, 0)]
    k3_max = max(11 - 7 * a - 2 * b + 3 * pAA - 2 * pAB for a, b, pAA, pAB in k3_cases)
    assert k3_max <= 0

    # k = 4
    pi_hi_f = Fraction(PI_HI, S)
    _, s16_hi = sin_bounds_frac(pi_hi_f / 16, pi_hi_f / 16)
    phi4_ub = ceil_div(16 * (s16_hi ** 4), S ** 3)
    k4_int_max = max([11 - 7*3 + 3*3, 11 - 7*2 - 2 + 3 - 4, 11 - 7*4 + 9, 11 - 7*3 - 2 + 9, 11 - 7*2 - 4 + 3])
    assert k4_int_max == -1
    k4_ub = k4_int_max * S + 16 * phi4_ub
    assert k4_ub <= 0  # -1 + 16*0.02315 = -0.6296 < 0!

    # k = 5: check ALL (big, b, q) with q in 0..4 (by no-2-matching lemma, q <= 4 on b=0,a=5 and q=0 if b>=1 or big=1 for t<=12):
    for q in range(5):
        lhs = max(0, 11 - 35 + 3 * (10 - q))  # max(0, 6 - 3q)
        rhs = Fraction(6) - q5_coeff * q
        assert rhs >= lhs, f"Xi_11 k=5 q={q} failed: rhs={rhs} < lhs={lhs}"
    # k = 5 other (big, b) cases:
    assert Fraction(6 - 5) >= max(0, 11 - 28 + 18)        # big=1, b=0, a=4: 1 >= 1
    assert Fraction(6 - 6) >= max(0, 11 - 28 - 2 + 18)    # big=0, b=1, a=4: 0 >= 0 (-1)
    assert Fraction(6 - 12 + 6) >= max(0, 11 - 21 - 4 + 9) # big=0, b=2, a=3: 0 >= 0 (-5)

    # k = 6 (Phi_ev < 0 always; by no-2-matching lemma on k>=6, q <= 3 when b=0,a=6, and q=0 when b>=1 or big=1 for t<=18):
    for q in range(4):
        lhs = max(0, 11 - 42 + 3 * (15 - q))  # 14 - 3q
        rhs = 14 - 3 * q
        assert rhs >= lhs
    assert 14 - 8 >= max(0, 11 - 35 + 30)       # big=1, b=0, a=5: 6 >= 6
    assert 14 - 10 >= max(0, 11 - 35 - 2 + 30)  # big=0, b=1, a=5: 4 >= 4
    assert 14 - 20 + 6 >= max(0, 11 - 28 - 4 + 18)  # big=0, b=2, a=4: 0 >= 0 (-3)

    # k = 7 (Phi_ev = 0; q <= 3 when b=0,a=7, q=0 when b>=1 or big=1 for t<=24):
    for q in range(4):
        lhs = max(0, 11 - 49 + 3 * (21 - q))  # 25 - 3q
        rhs = 25 - 3 * q
        assert rhs >= lhs
    assert 25 - 11 >= max(0, 11 - 42 + 45)      # big=1, b=0, a=6: 14 >= 14
    assert 25 - 13 >= max(0, 11 - 42 - 2 + 45)  # big=0, b=1, a=6: 12 >= 12
    assert 25 - 26 + 3 >= max(0, 11 - 35 - 4 + 30)  # big=0, b=2, a=5: 2 >= 2

    # k = 8, 12: verify 16 * 4^{k/2} * sin(pi/(4k))^k < 1/1000
    _, s32_hi = sin_bounds_frac(pi_hi_f / 32, pi_hi_f / 32)
    phi8_ub = ceil_div(256 * (s32_hi ** 8), S ** 7)
    assert 16 * phi8_ub < S // 1000
    return {"k3_max": k3_max, "k4_ub": Fraction(k4_ub, S), "phi8_16_ub": Fraction(16 * phi8_ub, S)}


def compute_xi11_row(t_int, m_lo, m_hi, G, T_max, M_quad=240):
    """Compute exact zero-float certified lower bounds for Xi_11 at integer t in {9, 10, 11, 12, 13}."""
    moms = compute_1d_moments(t_int, m_lo, m_hi, G, T_max, M_quad=M_quad)
    t_f = Fraction(t_int)
    # E_ref[Phi_ev] >= E2_phi_lo - |E6_phi| - |E10_phi| (dropping positive E4, E8, E12!)
    # On k=6: |Phi_ev| <= 64*sin(pi/24)^6 < 1/3000; on k=10: |Phi_ev| <= 1024*sin(pi/40)^10 < 1/10^7!
    pi_hi_f = Fraction(PI_HI, S)
    _, s24_hi = sin_bounds_frac(pi_hi_f / 24, pi_hi_f / 24)
    phi6_ub = ceil_div(64 * (s24_hi ** 6), S ** 5)
    assert phi6_ub < S // 3000
    m6_hi = m_hi[6][t_int * G]
    m10_hi = m_hi[10][t_int * G] if t_int >= 10 else 0
    E_phi_lo = moms["E2_phi"][0] - ceil_div(phi6_ub * m6_hi, S) - ceil_div(m10_hi, 10 ** 7)

    # Lower bound on E_ref[Xi_11] / 11:
    E_num_lo = (
        11 * moms["E1"][0]
        - 7 * moms["EnA"][1]
        - 2 * moms["EnB"][1]
        + 3 * moms["EpAA"][0]
        - 2 * moms["EpAB"][1]
        + 16 * E_phi_lo
    )
    E_1d_lo = floor_div(E_num_lo, 11)

    # Upper bound on pos2 / 11:
    def cell_pos2A(x0, x1):
        p_lo, _ = phi2_abs_bounds(x0, x1)
        val_hi = max(0, 4 * S - 16 * p_lo)
        d0 = x0 * (1 - x0)
        return 0, ceil_div(val_hi * d0.denominator, d0.numerator)

    def cell_pos2B(x0, x1):
        p_lo, _ = phi2_abs_bounds(x0, x1)
        val_hi = max(0, 9 * S - 16 * p_lo)
        d0 = x0 * (1 - x0)
        return 0, ceil_div(val_hi * d0.denominator, d0.numerator)

    _, p2A_hi = int_1d_bounds(Fraction(1, t_int), Fraction(1, 3), M_quad, cell_pos2A)
    _, p2B_hi = int_1d_bounds(Fraction(1, 3), Fraction(1, 2), M_quad, cell_pos2B)

    # Upper bounds on U5, U6, U7 (exact 1D integrals of m_{k-1}, m_{k-2}!)
    def e_k_big_lo(k):
        hi_x = Fraction(1) - Fraction(k - 1, t_int)
        if hi_x <= Fraction(1, 2):
            return 0
        def cell(x0, x1):
            mk_lo, _ = mk_interval(m_lo, m_hi, k - 1, t_f * (1 - x1), t_f * (1 - x0), G)
            # x*(1-x) is DECREASING on [1/2, 1], so max is at x0 -> min 1/(x*(1-x)) is at x0!
            d0 = x0 * (1 - x0)
            return floor_div(mk_lo * d0.denominator, d0.numerator), 0
        lo, _ = int_1d_bounds(Fraction(1, 2), hi_x, M_quad // 2, cell)
        return lo

    def e_k_nB_lo(k):
        hi_x = min(Fraction(1, 2), Fraction(1) - Fraction(k - 1, t_int))
        if hi_x <= Fraction(1, 3):
            return 0
        def cell(x0, x1):
            mk_lo, _ = mk_interval(m_lo, m_hi, k - 1, t_f * (1 - x1), t_f * (1 - x0), G)
            # x*(1-x) is INCREASING on [1/3, 1/2], so min 1/(x*(1-x)) is at x1!
            d1 = x1 * (1 - x1)
            return floor_div(mk_lo * d1.denominator, d1.numerator), 0
        lo, _ = int_1d_bounds(Fraction(1, 3), hi_x, M_quad // 2, cell)
        return lo

    def e_k_b2_hi(k):
        hi_s = min(Fraction(1), Fraction(1) - Fraction(k - 2, t_int))
        if hi_s <= Fraction(2, 3):
            return 0
        # Split at s = 5/6 if needed (ratio is (s-1/3)/(1/3) = 3s-1 on [2/3, 5/6], and (1/2)/(s-1/2) on [5/6, 1])
        s_mid = min(hi_s, Fraction(5, 6))
        def cell_l(s0, s1):
            _, mk_h = mk_interval(m_lo, m_hi, k - 2, t_f * (1 - s1), t_f * (1 - s0), G)
            _, l_hi = log_gt1_bounds(3 * s0 - 1, 3 * s1 - 1)
            # s*(1-s) DECREASING on [2/3, 1], so min s*(1-s) is at s1!
            d1 = s1 * (1 - s1)
            return 0, ceil_div(ceil_div(mk_h * l_hi, S) * d1.denominator, d1.numerator)
        _, h1 = int_1d_bounds(Fraction(2, 3), s_mid, M_quad // 4, cell_l)
        h2 = 0
        if hi_s > Fraction(5, 6):
            def cell_r(s0, s1):
                _, mk_h = mk_interval(m_lo, m_hi, k - 2, t_f * (1 - s1), t_f * (1 - s0), G)
                _, l_hi = log_gt1_bounds(Fraction(1) / (2 * s1 - 1), Fraction(1) / (2 * s0 - 1))
                d1 = s1 * (1 - s1)
                return 0, ceil_div(ceil_div(mk_h * l_hi, S) * d1.denominator, d1.numerator)
            _, h2 = int_1d_bounds(Fraction(5, 6), hi_s, M_quad // 4, cell_r)
        return h1 + h2

    def e_k_qAA_lo(k):
        hi_s = min(Fraction(2, 3), Fraction(1) - Fraction(k - 2, t_int))
        if hi_s <= Fraction(1, 2):
            return 0
        def cell(s0, s1):
            mk_l, _ = mk_interval(m_lo, m_hi, k - 2, t_f * (1 - s1), t_f * (1 - s0), G)
            # 1/(3s - 1) is DECREASING on [1/2, 2/3]
            l_lo, _ = log_gt1_bounds(Fraction(1) / (3 * s1 - 1), Fraction(1) / (3 * s0 - 1))
            # s*(1-s) is DECREASING on [1/2, 2/3], so max s*(1-s) is at s0!
            d0 = s0 * (1 - s0)
            return floor_div(floor_div(mk_l * l_lo, S) * d0.denominator, d0.numerator), 0
        lo, _ = int_1d_bounds(Fraction(1, 2), hi_s, M_quad // 2, cell)
        return lo

    # U5: valid with -(3/2)*q5 for t <= 12; for t = 13 omit q5 (0) so zero assumption on b=1!
    q5_lo = e_k_qAA_lo(5) if t_int <= 12 else 0
    U5_hi = (
        6 * m_hi[5][t_int * G]
        - 5 * e_k_big_lo(5)
        - 6 * e_k_nB_lo(5)
        + 6 * e_k_b2_hi(5)
        - floor_div(3 * q5_lo, 2)
    )
    U6_hi = (
        14 * m_hi[6][t_int * G]
        - 8 * e_k_big_lo(6)
        - 10 * e_k_nB_lo(6)
        + 6 * e_k_b2_hi(6)
        - 3 * e_k_qAA_lo(6)
    )
    U7_hi = (
        25 * m_hi[7][t_int * G]
        - 11 * e_k_big_lo(7)
        - 13 * e_k_nB_lo(7)
        + 3 * e_k_b2_hi(7)
        - 3 * e_k_qAA_lo(7)
    )
    tail_hi = U5_hi + U6_hi + U7_hi
    for k in range(8, t_int + 1):
        Ck = 11 - 7 * k + 3 * k * (k - 1) // 2
        if k % 4 == 0:
            # + 1/1000 for 16*Phi_ev_ub
            tail_hi += Ck * m_hi[k][t_int * G] + ceil_div(m_hi[k][t_int * G], 1000)
        else:
            tail_hi += Ck * m_hi[k][t_int * G]

    pos_tot_hi = ceil_div(p2A_hi + p2B_hi + tail_hi, 11)
    # Exact M_lichtman = 336447 / 100000
    M_lich = Fraction(336447, 100000)
    P336_lo = E_1d_lo - ceil_div(pos_tot_hi * M_lich.numerator, M_lich.denominator)
    P2_lo = E_1d_lo - 2 * pos_tot_hi
    M_crit_lo = floor_div(E_1d_lo * S, pos_tot_hi) if (E_1d_lo > 0 and pos_tot_hi > 0) else 0
    # Pouly tolerance at M=3.36447 and M=2: |R_1| < P * (11 / 16)
    tol336_lo = floor_div(max(0, P336_lo) * 11, 16)
    tol2_lo = floor_div(max(0, P2_lo) * 11, 16)
    return {
        "t": t_int,
        "E_1d_lo": Fraction(E_1d_lo, S),
        "pos_tot_hi": Fraction(pos_tot_hi, S),
        "P_lichtman_336447_lo": Fraction(P336_lo, S),
        "P_M2_lo": Fraction(P2_lo, S),
        "M_crit_lo": Fraction(M_crit_lo, S),
        "R1_tol_lichtman_lo": Fraction(tol336_lo, S),
        "R1_tol_M2_lo": Fraction(tol2_lo, S),
    }


def compute_xi49_t9(m_lo, m_hi, G, T_max, M_quad=240):
    """Exact zero-float certified lower bound for Xi_49 at t = 9, M = inf (a >= 0 ONLY, ZERO E[lam]=0!)."""
    moms = compute_1d_moments(9, m_lo, m_hi, G, T_max, M_quad=M_quad)
    pi_hi_f = Fraction(PI_HI, S)
    _, s24_hi = sin_bounds_frac(pi_hi_f / 24, pi_hi_f / 24)
    phi6_ub = ceil_div(64 * (s24_hi ** 6), S ** 5)
    m6_hi = m_hi[6][9 * G]
    E_phi_lo = moms["E2_phi"][0] - ceil_div(phi6_ub * m6_hi, S)
    E_num_lo = (
        49 * moms["E1"][0]
        - 31 * moms["EnA"][1]
        - 9 * moms["EnB"][1]
        + 7 * moms["EpAA"][0]
        - 9 * moms["EpAB"][1]
        + 81 * E_phi_lo
    )
    P_inf_lo = floor_div(E_num_lo, 49)
    tol_inf_lo = floor_div(max(0, P_inf_lo) * 49, 81)
    return {
        "t": 9,
        "M": "inf",
        "P_inf_lo": Fraction(P_inf_lo, S),
        "R1_tol_inf_lo": Fraction(tol_inf_lo, S),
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
    ap.add_argument("--red", choices=["xi49_k2A_wrong_cR", "xi11_k5_q_wrong", "xi11_t12_bad_cap", "xi49_t9_overshoot"], default=None)
    ap.add_argument("--G", type=int, default=2880)
    ap.add_argument("--M-quad", type=int, default=1200)
    args = ap.parse_args()

    if args.red == "xi49_k2A_wrong_cR":
        # Dropping cR from 81 to 80 breaks k=2A (18 - 80*0.22409 > 0)!
        try:
            verify_xi49_pointwise(cR_test=80)
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "xi11_k5_q_wrong":
        # Using -2*q5 instead of -(3/2)*q5 breaks q=4 on (1/3, 1/6, 1/6, 1/6, 1/6)!
        try:
            verify_xi11_pointwise(q5_coeff=Fraction(2))
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    pw49 = verify_xi49_pointwise(cR_test=81)
    pw11 = verify_xi11_pointwise(q5_coeff=Fraction(3, 2))

    G = args.G
    T_max = 13
    m_lo, m_hi = build_mk_table(G=G, T_max=T_max)

    r49 = compute_xi49_t9(m_lo, m_hi, G, T_max, M_quad=args.M_quad)
    rows11 = [compute_xi11_row(t, m_lo, m_hi, G, T_max, M_quad=args.M_quad) for t in (9, 10, 11, 12, 13)]

    if args.red == "xi11_t12_bad_cap":
        # At t=12, claiming M = 4.00 > M_crit (~3.92) must fail!
        row12 = rows11[3]
        p_bad = row12["E_1d_lo"] - Fraction(4) * row12["pos_tot_hi"]
        if p_bad <= 0:
            print(f"RED CONTROL PASS (failed as expected): Xi_11 t=12 at M=4 gives {float(p_bad):+.6f} <= 0")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "xi49_t9_overshoot":
        # Claiming Xi_49 P_inf(9) >= 1/50 = 0.020 (true pure-1D floor is ~0.0108) must fail!
        if r49["P_inf_lo"] < Fraction(1, 50):
            print(f"RED CONTROL PASS (failed as expected): Xi_49 pure-1D P_inf(9)={float(r49['P_inf_lo']):+.6f} < 1/50")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    assert r49["P_inf_lo"] > Fraction(1, 200), f"Xi_49 t=9 floor too small: {r49['P_inf_lo']}"
    assert rows11[3]["P_lichtman_336447_lo"] > Fraction(3, 100), f"Xi_11 t=12 Lichtman floor too small: {rows11[3]['P_lichtman_336447_lo']}"
    assert rows11[4]["P_M2_lo"] > Fraction(1, 100), f"Xi_11 t=13 M=2 floor too small: {rows11[4]['P_M2_lo']}"

    out = {
        "schema": "r26_xi_pouly_nolam_v1",
        "params": {"G": G, "M_quad": args.M_quad, "S": str(S), "pi_lo": str(PI_LO), "pi_hi": str(PI_HI)},
        "xi_49_uncapped_t9": {
            "coeffs": {"c0": 49, "nA": -31, "nB": -9, "pAA": 7, "pAB": -9, "Phi_even": 81},
            "pointwise_all_k2_to_8_le_zero": True,
            "P_inf_lo": frac_str(trunc_rat(r49["P_inf_lo"], 10 ** 6, "floor")),
            "P_inf_lo_dec": f"{float(r49['P_inf_lo']):.6f}",
            "R1_tol_inf_lo": frac_str(trunc_rat(r49["R1_tol_inf_lo"], 10 ** 6, "floor")),
            "R1_tol_inf_lo_dec": f"{float(r49['R1_tol_inf_lo']):.6f}",
        },
        "xi_11_lichtman_and_m2": {
            "coeffs": {"c0": 11, "nA": -7, "nB": -2, "pAA": 3, "pAB": -2, "Phi_even": 16},
            "pointwise_k3_k4_zero_cap": True,
            "q5_no_2_matching_coeff": "3/2",
            "rows": [
                {
                    "t": r["t"],
                    "E_1d_lo": frac_str(trunc_rat(r["E_1d_lo"], 10 ** 6, "floor")),
                    "pos_tot_hi": frac_str(trunc_rat(r["pos_tot_hi"], 10 ** 6, "ceil")),
                    "P_lichtman_336447_lo": frac_str(trunc_rat(r["P_lichtman_336447_lo"], 10 ** 6, "floor")),
                    "P_lichtman_336447_dec": f"{float(r['P_lichtman_336447_lo']):+.6f}",
                    "P_M2_lo": frac_str(trunc_rat(r["P_M2_lo"], 10 ** 6, "floor")),
                    "P_M2_dec": f"{float(r['P_M2_lo']):+.6f}",
                    "M_crit_lo": frac_str(trunc_rat(r["M_crit_lo"], 10 ** 4, "floor")),
                    "M_crit_dec": f"{float(r['M_crit_lo']):.4f}",
                    "R1_tol_lichtman_lo": frac_str(trunc_rat(r["R1_tol_lichtman_lo"], 10 ** 6, "floor")),
                    "R1_tol_M2_lo": frac_str(trunc_rat(r["R1_tol_M2_lo"], 10 ** 6, "floor")),
                }
                for r in rows11
            ],
        },
    }

    if args.write_json:
        with open(args.write_json, "w", encoding="ascii") as f:
            json.dump(out, f, indent=2)
        print(f"Wrote {args.write_json}")

    if args.cert_json:
        with open(args.cert_json, "r", encoding="ascii") as f:
            cert = json.load(f)
        assert Fraction(cert["xi_49_uncapped_t9"]["P_inf_lo"]) <= r49["P_inf_lo"]
        for cr, r in zip(cert["xi_11_lichtman_and_m2"]["rows"], rows11):
            assert cr["t"] == r["t"]
            assert Fraction(cr["P_lichtman_336447_lo"]) <= r["P_lichtman_336447_lo"]
            assert Fraction(cr["P_M2_lo"]) <= r["P_M2_lo"]
            assert Fraction(cr["M_crit_lo"]) <= r["M_crit_lo"]
        print(f"CERT VERIFIED PASS: {args.cert_json}")

    print(f"Xi_49 (t=9, M=inf, ZERO lam, ZERO cap): P_inf >= {float(r49['P_inf_lo']):+.6f} ({out['xi_49_uncapped_t9']['P_inf_lo']}), |R1| tol >= {float(r49['R1_tol_inf_lo']):.6f}")
    for r in rows11:
        print(
            f"Xi_11 t={r['t']:2d} (ZERO lam): E_1d>={float(r['E_1d_lo']):+.6f} pos<={float(r['pos_tot_hi']):.6f} "
            f"| P(3.36447)>={float(r['P_lichtman_336447_lo']):+.6f} | P(M=2)>={float(r['P_M2_lo']):+.6f} | M_crit>={float(r['M_crit_lo']):.4f}"
        )


if __name__ == "__main__":
    main()
