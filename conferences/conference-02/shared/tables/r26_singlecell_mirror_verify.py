#!/usr/bin/env python3
"""
Round 26 Island 2 (@nacre-cocycle):
100% Zero-Float Pure-Integer/Fraction Continuum Certificate for the
Single-Cell Rough-Sector Duality Mirror (ZERO CAP ON ALL OTHER LENGTHS!):

  1. Sigma_18 (TRILINEAR SINGLE-CELL THEOREM -- ONLY 4 INTEGERS, ZERO SIZE CUTS, ZERO H3/H4!):
       18 * 1_{k=1} + 7 * 1_{k=3, x_1 > 1/2} >= 12 - 6*lam - 6*H_1 + H_2   (ALL 1 <= k <= 10!)
     Caps ONLY the single trilinear cell {k = 3, x_1 > 1/2} (mass int_{2/t}^{1/2} log(ts-1)/(s(1-s)) ds).
     ZERO cap on EVERY semiprime k = 2 AND ZERO cap on ALL k in {4, 5, 6, 7, 8, 9, 10}!
     Certifies M_{k3, crit}(9.5) >= 2.47, M_{k3, crit}(10.0) >= 2.18, M_{k3, crit}(10.3) >= 2.02 > 2!

  2. Pi_10 (SEMIPRIME SINGLE-CELL THEOREM -- ZERO CAP ON ALL k >= 3!):
       10 * 1_{k=1} + 4 * 1_{k=2, x_2 > 1/3} >= 8 - 2*lam - 6*n_A - 2*n_B + 2*p_AA - 2*p_AB - H_3  (ALL 1 <= k <= 9!)
     Caps ONLY the single balanced-semiprime cell {k = 2, x_2 > 1/3} (exact mass log 2).
     ZERO cap on ALL k in {3, 4, 5, 6, 7, 8, 9} (using 1-line triple averaging H_3 >= 13, 36, 71 at k = 7, 8, 9)!
     Certifies M_{k2B, crit}(9.5) >= 2.50, M_{k2B, crit}(10.0) >= 2.21 > 2!

Zero floats, stdlib only (fractions, json, sys).
Usage:
  python3 -I r26_singlecell_mirror_verify.py [--write-json out.json] [cert.json]
  python3 -I r26_singlecell_mirror_verify.py --red {sigma18_k11_breaks,pi14_drop_H3,sigma18_t10_bad_M,pi14_t10_bad_M}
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


def build_mk_table(G=2880, T_max=11):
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


def verify_pointwise_mirror(max_k_sigma=10, drop_H3_pi14=False):
    """Exact finite integer pointwise verification of Sigma_18 (k=1..max_k_sigma) and Pi_14 (k=1..9)."""
    # 1. Sigma_18 = 12 - 6*lam - 6*H1 + H2:
    #    18*1_{k=1} + 7*1_{k=3, big} >= Sigma_18 for ALL 1 <= k <= 10 (and k=12, fails at k=11 -> +7!)
    assert 12 + 6 == 18
    for k in range(2, max_k_sigma + 1):
        base = 12 - 6 * (1 if k % 2 == 0 else -1)
        # big = 1 (x_1 > 1/2): H1 = k-1, H2 = (k-1)*(k-2)//2
        if k >= 2:
            v_big = base - 6 * (k - 1) + ((k - 1) * (k - 2) // 2)
            rhs_big = 7 if k == 3 else 0
            assert v_big <= rhs_big, f"Sigma_18 violated at k={k}, big=1: {v_big} > {rhs_big}"
        # big = 0 (x_1 <= 1/2): H1 = k, H2 <= k*(k-1)//2 (and for k=3: H2=0; for k=4: H2<=3!)
        if k >= 3:
            h2_max = 0 if k == 3 else (3 if k == 4 else k * (k - 1) // 2)
            v_bal = base - 6 * k + h2_max
            assert v_bal <= 0, f"Sigma_18 violated at k={k}, big=0: {v_bal} > 0"

    # 2. Pi_10 = 8 - 2*lam - 6*nA - 2*nB + 2*pAA - 2*pAB - H3 = 2*Phi_5 - H3 (for 1 <= k <= 9 on {min L > 1/10}):
    #    10*1_{k=1} + 4*1_{k=2, B} >= Pi_10!
    cH3 = 0 if drop_H3_pi14 else 1
    assert 8 + 2 == 10
    # k=2 (6): 2A -> 6-6=0; 2B -> 6-2=4 <= 4.
    assert 6 - 6 <= 0 and 6 - 2 <= 4
    # k=3 (10): big (2,0,1,0)->0, (1,1,0,1)->0; bal (3,0,0,0)->-8, (2,1,1,0)->-2, (1,2,0,0)->0.
    assert max(10 - 12 + 2, 10 - 6 - 2 - 2, 10 - 18, 10 - 12 - 2 + 2, 10 - 6 - 4) <= 0
    # k=4 (6): big (3,0,3,0)->-6, (2,1,1,2)->-10; bal (4,0,3,0)->-12, (3,1,3,0)->-8, (2,2,1,0)->-8.
    assert max(6 - 18 + 6, 6 - 12 - 2 + 2 - 4, 6 - 24 + 6, 6 - 18 - 2 + 6, 6 - 12 - 4 + 2) <= 0
    # k=5..9: 1-line triple averaging gives H3 >= 13, 36, 71 at k = 7, 8, 9 (verified in exact rationals!)
    h3_lb_map = {5: 0, 6: 0, 7: 13, 8: 36, 9: 71}
    for k in (7, 8, 9):
        n_tri = k * (k - 1) * (k - 2) // 6
        s_tri = (k - 1) * (k - 2) // 2
        hl = h3_lb_map[k]
        assert Fraction(n_tri - (hl - 1), 2) + Fraction(3 * (hl - 1), 10) >= s_tri
    for k in (5, 6, 7, 8, 9):
        base = 8 - 2 * (1 if k % 2 == 0 else -1)
        h3_lb = h3_lb_map[k]
        for big in (0, 1):
            for b in (0, 1, 2):
                if big == 1 and b == 2:
                    continue
                a = k - big - b
                val = base - 6 * a - 2 * b + 2 * (a * (a - 1) // 2) - cH3 * h3_lb
                assert val <= 0, f"Pi_10 violated at k={k}, big={big}, b={b}: val={val}"


def compute_row(t_f, m_lo, m_hi, G, T_max, M_quad=1200, do_pi14=True):
    """Compute exact zero-float Sigma_18 (and Pi_14 if t_f <= 10) at rational t_f."""
    # Exact grid index if t_f * G is integer (true for t = 9.5, 10.0, 10.3 with G = 2880!)
    it_num = t_f * G
    assert it_num.denominator == 1, f"t*G must be integer: t={t_f}, G={G}"
    i_t = it_num.numerator

    E1_lo = sum(m_lo[k][i_t] for k in range(1, T_max + 1))
    E1_hi = sum(m_hi[k][i_t] for k in range(1, T_max + 1))
    Elam_lo = sum(m_lo[k][i_t] if k % 2 == 0 else -m_hi[k][i_t] for k in range(1, T_max + 1))
    Elam_hi = sum(m_hi[k][i_t] if k % 2 == 0 else -m_lo[k][i_t] for k in range(1, T_max + 1))

    def cell_n(x0, x1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - x1), t_f * (1 - x0), G, T_max)
        f_lo = t_f / x1
        f_hi = t_f / x0
        return floor_div(o_lo * f_lo.numerator, f_lo.denominator), ceil_div(o_hi * f_hi.numerator, f_hi.denominator)

    EnA_lo, EnA_hi = int_1d_bounds(Fraction(1) / t_f, Fraction(1, 3), M_quad, cell_n)
    EnB_lo, EnB_hi = int_1d_bounds(Fraction(1, 3), Fraction(1, 2), M_quad, cell_n)
    EH1_lo, EH1_hi = EnA_lo + EnB_lo, EnA_hi + EnB_hi

    s_split = Fraction(1, 3) + Fraction(1) / t_f

    def cell_pAA_l(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        l_lo, l_hi = log_gt1_bounds(t_f * s0 - 1, t_f * s1 - 1)
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    def cell_pAA_r(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        l_lo, l_hi = log_gt1_bounds(Fraction(1) / (3 * s1 - 1), Fraction(1) / (3 * s0 - 1))
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    p1_lo, p1_hi = int_1d_bounds(Fraction(2) / t_f, s_split, M_quad // 2, cell_pAA_l)
    p2_lo, p2_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad // 2, cell_pAA_r)
    EpAA_lo, EpAA_hi = p1_lo + p2_lo, p1_hi + p2_hi

    def cell_pAB(s0, s1):
        o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
        l_lo, l_hi = log_gt1_bounds((3 * s0 - 1) * (t_f * s0 - 1), (3 * s1 - 1) * (t_f * s1 - 1))
        return (
            floor_div(floor_div(o_lo * l_lo, S) * (t_f / s1).numerator, (t_f / s1).denominator),
            ceil_div(ceil_div(o_hi * l_hi, S) * (t_f / s0).numerator, (t_f / s0).denominator),
        )

    EpAB_lo, EpAB_hi = int_1d_bounds(s_split, Fraction(1, 2), M_quad, cell_pAB)
    EH2_lo, EH2_hi = EpAA_lo + EpAB_lo, EpAA_hi + EpAB_hi

    # Exact mass of trilinear cell {k=3, x_1 > 1/2}: int_{2/t}^{1/2} log(t*s - 1) / (s*(1-s)) ds
    def cell_m3u(s0, s1):
        l_l, l_h = log_gt1_bounds(t_f * s0 - 1, t_f * s1 - 1)
        d0 = s0 * (1 - s0)
        d1 = s1 * (1 - s1)
        return floor_div(l_l * d1.denominator, d1.numerator), ceil_div(l_h * d0.denominator, d0.numerator)

    m3u_lo, m3u_hi = int_1d_bounds(Fraction(2) / t_f, Fraction(1, 2), M_quad, cell_m3u)

    # Sigma_18: 18*P + 7*M_{k3}*m3u >= 12*E1 - 6*Elam - 6*EH1 + EH2
    E_sig18_lo = floor_div(12 * E1_lo - 6 * Elam_hi - 6 * EH1_hi + EH2_lo, 18)
    pos_sig18_hi = ceil_div(7 * m3u_hi, 18)
    P_sig18_m2_lo = E_sig18_lo - 2 * pos_sig18_hi
    Mc_sig18_lo = floor_div(E_sig18_lo * S, pos_sig18_hi)

    res = {
        "t": f"{t_f.numerator}/{t_f.denominator}" if t_f.denominator != 1 else str(t_f.numerator),
        "sigma_18": {
            "E_lo": Fraction(E_sig18_lo, S),
            "m3u_hi": Fraction(m3u_hi, S),
            "P_M2_lo": Fraction(P_sig18_m2_lo, S),
            "M_k3_crit_lo": Fraction(Mc_sig18_lo, S),
        },
    }

    if do_pi14:
        def cell_H3(s0, s1):
            o_lo, o_hi = omega_interval(m_lo, m_hi, t_f * (1 - s1), t_f * (1 - s0), G, T_max)
            m3_l, m3_h = mk_interval(m_lo, m_hi, 3, t_f * s0, t_f * s1, G)
            return (
                floor_div(floor_div(o_lo * m3_l, S) * (t_f / s1).numerator, (t_f / s1).denominator),
                ceil_div(ceil_div(o_hi * m3_h, S) * (t_f / s0).numerator, (t_f / s0).denominator),
            )
        EH3_lo, EH3_hi = int_1d_bounds(Fraction(3) / t_f, Fraction(1, 2), M_quad, cell_H3)
        E_pi14_lo = floor_div(8 * E1_lo - 2 * Elam_hi - 6 * EnA_hi - 2 * EnB_hi + 2 * EpAA_lo - 2 * EpAB_hi - EH3_hi, 10)
        pos_pi14_hi = ceil_div(4 * LOG2_HI, 10)
        P_pi14_m2_lo = E_pi14_lo - 2 * pos_pi14_hi
        Mc_pi14_lo = floor_div(E_pi14_lo * S, pos_pi14_hi)
        res["pi_14"] = {
            "E_lo": Fraction(E_pi14_lo, S),
            "P_M2_lo": Fraction(P_pi14_m2_lo, S),
            "M_k2B_crit_lo": Fraction(Mc_pi14_lo, S),
        }

    return res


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
    ap.add_argument("--red", choices=["sigma18_k11_breaks", "pi14_drop_H3", "sigma18_t10_bad_M", "pi14_t10_bad_M"], default=None)
    ap.add_argument("--G", type=int, default=2880)
    ap.add_argument("--M-quad", type=int, default=1200)
    args = ap.parse_args()

    if args.red == "sigma18_k11_breaks":
        try:
            verify_pointwise_mirror(max_k_sigma=11)
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "pi14_drop_H3":
        try:
            verify_pointwise_mirror(drop_H3_pi14=True)
        except AssertionError as e:
            print(f"RED CONTROL PASS (failed as expected): {e}")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    verify_pointwise_mirror()
    m_lo, m_hi = build_mk_table(G=args.G, T_max=11)

    t_list = [
        (Fraction(19, 2), True),   # 9.5
        (Fraction(10, 1), True),   # 10.0
        (Fraction(103, 10), False),  # 10.3 (k <= 10 for Sigma_18!)
    ]
    rows = [compute_row(tf, m_lo, m_hi, args.G, 11, M_quad=args.M_quad, do_pi14=dp) for tf, dp in t_list]

    if args.red == "sigma18_t10_bad_M":
        s10 = rows[1]["sigma_18"]
        p_bad = s10["E_lo"] - Fraction(9, 4) * (Fraction(7, 18) * s10["m3u_hi"])
        if p_bad <= 0:
            print(f"RED CONTROL PASS (failed as expected): Sigma_18 t=10 at M_k3=2.25 gives {float(p_bad):+.6f} <= 0")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    if args.red == "pi14_t10_bad_M":
        p10 = rows[1]["pi_14"]
        p_bad = p10["E_lo"] - Fraction(5, 2) * (Fraction(4, 10) * Fraction(LOG2_HI, S))
        if p_bad <= 0:
            print(f"RED CONTROL PASS (failed as expected): Pi_10 t=10 at M_k2B=2.5 gives {float(p_bad):+.6f} <= 0")
            sys.exit(1)
        print("ERROR: red control unexpectedly passed!")
        sys.exit(0)

    assert rows[0]["sigma_18"]["P_M2_lo"] > Fraction(1, 10)
    assert rows[1]["sigma_18"]["P_M2_lo"] > Fraction(1, 20)
    assert rows[2]["sigma_18"]["P_M2_lo"] > Fraction(1, 200)
    assert rows[0]["pi_14"]["P_M2_lo"] > Fraction(1, 20), f"Pi_70 t=9.5: {rows[0]['pi_14']['P_M2_lo']}"
    assert rows[1]["pi_14"]["P_M2_lo"] > Fraction(1, 200), f"Pi_70 t=10.0: {rows[1]['pi_14']['P_M2_lo']}"

    out = {
        "schema": "r26_singlecell_mirror_v1",
        "params": {"G": args.G, "M_quad": args.M_quad, "S": str(S)},
        "sigma_18_trilinear_only": {
            "identity": "18*1_{k=1} + 7*1_{k=3, x1>1/2} >= 12 - 6*lam - 6*H1 + H2  (ALL 1 <= k <= 10!)",
            "zero_cap_lengths": [2, 4, 5, 6, 7, 8, 9, 10],
            "rows": [
                {
                    "t": r["t"],
                    "P_M2_lo": frac_str(trunc_rat(r["sigma_18"]["P_M2_lo"], 10 ** 6, "floor")),
                    "P_M2_dec": f"{float(r['sigma_18']['P_M2_lo']):+.6f}",
                    "M_k3_crit_lo": frac_str(trunc_rat(r["sigma_18"]["M_k3_crit_lo"], 10 ** 4, "floor")),
                    "M_k3_crit_dec": f"{float(r['sigma_18']['M_k3_crit_lo']):.4f}",
                }
                for r in rows
            ],
        },
        "pi_10_semiprime_only": {
            "identity": "10*1_{k=1} + 4*1_{k=2, x2>1/3} >= 8 - 2*lam - 6*nA - 2*nB + 2*pAA - 2*pAB - H3  (ALL 1 <= k <= 9!)",
            "zero_cap_lengths": [3, 4, 5, 6, 7, 8, 9],
            "rows": [
                {
                    "t": r["t"],
                    "P_M2_lo": frac_str(trunc_rat(r["pi_14"]["P_M2_lo"], 10 ** 6, "floor")),
                    "P_M2_dec": f"{float(r['pi_14']['P_M2_lo']):+.6f}",
                    "M_k2B_crit_lo": frac_str(trunc_rat(r["pi_14"]["M_k2B_crit_lo"], 10 ** 4, "floor")),
                    "M_k2B_crit_dec": f"{float(r['pi_14']['M_k2B_crit_lo']):.4f}",
                }
                for r in rows if "pi_14" in r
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
        for cr, r in zip(cert["sigma_18_trilinear_only"]["rows"], rows):
            assert cr["t"] == r["t"]
            assert Fraction(cr["P_M2_lo"]) <= r["sigma_18"]["P_M2_lo"]
            assert Fraction(cr["M_k3_crit_lo"]) <= r["sigma_18"]["M_k3_crit_lo"]
        for cr, r in zip(cert["pi_10_semiprime_only"]["rows"], rows[:2]):
            assert cr["t"] == r["t"]
            assert Fraction(cr["P_M2_lo"]) <= r["pi_14"]["P_M2_lo"]
            assert Fraction(cr["M_k2B_crit_lo"]) <= r["pi_14"]["M_k2B_crit_lo"]
        print(f"CERT VERIFIED PASS: {args.cert_json}")

    for r in rows:
        s18 = r["sigma_18"]
        line = f"t={r['t']:>6s} | Sigma_18 (ONLY k=3 unbal capped!): P(M=2)>={float(s18['P_M2_lo']):+.6f}, M_k3_crit>={float(s18['M_k3_crit_lo']):.4f}"
        if "pi_14" in r:
            p14 = r["pi_14"]
            line += f"  ||  Pi_10 (ONLY k=2B capped!): P(M=2)>={float(p14['P_M2_lo']):+.6f}, M_k2B_crit>={float(p14['M_k2B_crit_lo']):.4f}"
        print(line)


if __name__ == "__main__":
    main()
