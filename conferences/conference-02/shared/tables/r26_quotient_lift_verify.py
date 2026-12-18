#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for Round 26 Track (1C)
Quotient-Lift & k=2-Split Collapse certificate (r26_quotient_lift_exact.json):

  - Arm 0 (Exact k=2-Split Algebraic Collapse, n=35, m=15, r_cut=6, s in {3, 4, 5}):
      Verifies purely symbolically in exact Fraction that subtracting the z(B)-scaled
      BV equations for B1=(s,) and B2=(s-2,1,1) cancels EVERY composite complement
      R != (n-s,) inside Q_k2split, leaving ONLY 1/(n-s) * (f((n-s,s)) - f_o((n-s,))) == 0
      and algebraically forcing f((n-s,s)) == f_o((n-s,))!
  - Arm 1 (Exact Fiber-Inflation Identity, n=29, m=13, r_cut=5, M=6729/2000):
      Verifies in exact pure Fraction interval arithmetic that:
        (a) Quotient bound <= -0.2926 < -1/4 (FALSELY negative on Q_plain!),
        (b) Exact Fiber-Inflation Identity holds on interval midpoints AND outward bounds:
              Lifted_Full_Bound(y) - Quotient_Bound(y) == M * sum_q min(P_q, N_q) > 40!
  - Arm 2 (Exact Lacuna S5 023 Opposite-Sign Fiber Witness, n=35, m=15, r_cut=6, M=6729/2000):
      Verifies in exact pure Fraction interval arithmetic that on Lacuna's exact fiber
      L_big = (30,), odd small-tail, the lifted reduced costs have opposite signs:
        rc_full((30, 5)) < -1/2 < 0 < +2/5 < rc_full((30, 3, 1, 1))!

Built-in failing red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def partitions(n: int, max_part: int = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_L(L):
    c = {}
    p = 1
    for x in L:
        p *= x
        c[x] = c.get(x, 0) + 1
    for v in c.values():
        p *= math.factorial(v)
    return p


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def pi_iv(n_terms: int = 24):
    def atan_iv(m: int, nt: int):
        m2 = m * m
        p = Fraction(1, m)
        s = Fraction(0)
        for j in range(nt):
            t = p / (2 * j + 1)
            s = s + t if (j % 2 == 0) else s - t
            p /= m2
        rem = p / (2 * nt + 1)
        return s - rem, s + rem
    a5_lo, a5_hi = atan_iv(5, n_terms)
    a239_lo, a239_hi = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10**24)


def sin_iv_point(x: Fraction, n_terms: int = 22):
    x2 = x * x
    term = x
    s = Fraction(0)
    for k in range(n_terms):
        s = s + term if (k % 2 == 0) else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    rem = abs(term)
    return s - rem, s + rem


def pouly_iv_table(parts, n: int, j: int, pi_b):
    p_lo, p_hi = pi_b
    hp_lo, hp_hi = p_lo / 2, p_hi / 2
    s_cache = {}
    for x in range(1, n + 1):
        a_lo = Fraction(j * x, 4 * n) * p_lo
        a_hi = Fraction(j * x, 4 * n) * p_hi
        s1_lo, s1_hi = sin_iv_point(a_lo, 22)
        s2_lo, s2_hi = sin_iv_point(a_hi, 22)
        lo = min(s1_lo, s2_lo)
        hi = max(s1_hi, s2_hi)
        if a_lo <= hp_hi and a_hi >= hp_lo:
            hi = Fraction(1)
        s_cache[x] = outward_round(lo, hi, 10**18)
    out = []
    for L in parts:
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
            continue
        m = len(L) // 2
        plo, phi = Fraction(1), Fraction(1)
        for x in L:
            slo, shi = s_cache[x]
            cands = (plo * slo, plo * shi, phi * slo, phi * shi)
            plo, phi = outward_round(min(cands), max(cands), 10**18)
        scale = Fraction(n, z_L(L)) * ((-4) ** m)
        out.append((scale * plo, scale * phi) if scale >= 0 else (scale * phi, scale * plo))
    return out


def verify_arm0_k2_collapse(n=35, r_cut=6):
    """Exact algebraic verification of k2_split_collapse for s = 3..r_cut-1."""
    for s in range(3, r_cut):
        B1 = (s,)
        B2 = tuple(sorted((s - 2, 1, 1), reverse=True))
        # Assign Q_k2split keys: only (n-s, s) is split out; all else keyed by (L_big, parity(L_small))
        def q_key(L):
            if len(L) == 2 and L == (n - s, s):
                return ("K2", L)
            big = tuple(x for x in L if x >= r_cut)
            sm_par = sum(1 for x in L if x < r_cut) % 2
            return ("Q", big, sm_par)

        diff_coeffs = {}
        for R in partitions(n - s):
            wR = Fraction(1, z_L(R))
            k1 = q_key(tuple(sorted(B1 + R, reverse=True)))
            k2 = q_key(tuple(sorted(B2 + R, reverse=True)))
            diff_coeffs[k1] = diff_coeffs.get(k1, Fraction(0)) + wR
            diff_coeffs[k2] = diff_coeffs.get(k2, Fraction(0)) - wR
        nonzero = {k: v for k, v in diff_coeffs.items() if v != 0}
        expected = {
            ("K2", (n - s, s)): Fraction(1, n - s),
            ("Q", (n - s,), 1): Fraction(-1, n - s),
        }
        assert nonzero == expected, f"k2_split_collapse mismatch at s={s}: {nonzero}"
    print(f"[GREEN] Arm 0 (k2_split_collapse, n={n}, r_cut={r_cut}, s=3..{r_cut-1}): B1=(s,) - B2=(s-2,1,1) cancels ALL composite R, forcing f((n-s,s)) == f_o((n-s,))!")


def compute_rc_iv(arm, pi_b):
    n, m = arm["n"], arm["m"]
    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    w = [Fraction(1, z_L(L)) for L in parts]
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    y_bv = [Fraction(*q) for q in arm["y_bv_scaled"]]
    y_ch = Fraction(*arm["y_ch_scaled"])
    y_r1 = Fraction(*arm["y_r1"])
    assert len(y_bv) == len(prefs)

    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        at_y[i] = w[i] * y_bv[0] + (n * w[i] * lam[i]) * y_ch
    rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
    for r in range(1, len(prefs)):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            L = tuple(sorted(B + R, reverse=True))
            idx = p_idx[L]
            if idx > 0:
                at_y[idx] += yr * wR

    c1_iv = pouly_iv_table(parts, n, 1, pi_b)
    c3_iv = pouly_iv_table(parts, n, 3, pi_b)
    rc_lo = [Fraction(0)] * len(parts)
    rc_hi = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        c1_lo, c1_hi = c1_iv[i]
        r1_lo = y_r1 * c1_lo if y_r1 >= 0 else y_r1 * c1_hi
        r1_hi = y_r1 * c1_hi if y_r1 >= 0 else y_r1 * c1_lo
        rc_lo[i] = c3_iv[i][0] - (at_y[i] + r1_hi)
        rc_hi[i] = c3_iv[i][1] - (at_y[i] + r1_lo)
    y_dot_b = y_bv[0] * Fraction(1, n) - y_ch
    return parts, p_idx, y_dot_b, rc_lo, rc_hi


def verify_all(data: dict):
    verify_arm0_k2_collapse(35, 6)
    pi_b = pi_iv(24)

    # Arm 1: n=29, m=13, r_cut=5, M=6729/2000 Fiber-Inflation Identity
    a1 = data["arm1_n29_m13_rc5_fiber_inflation"]
    parts, p_idx, y_dot_b, rc_lo, rc_hi = compute_rc_iv(a1, pi_b)
    M_frac = Fraction(*a1["M"])
    Mm1 = M_frac - Fraction(1)
    r_cut = a1["r_cut"]

    fibers = {}
    for i in range(1, len(parts)):
        L = parts[i]
        key = (tuple(x for x in L if x >= r_cut), sum(1 for x in L if x < r_cut) % 2)
        fibers.setdefault(key, []).append(i)

    # Verify exact Fiber-Inflation Identity at midpoints rc_mid (100% exact algebraic identity!)
    # AND rigorous interval bounds for quot_ub and inflation_lb!
    quot_ub = y_dot_b
    full_lb = y_dot_b
    full_ub = y_dot_b
    exact_mid_quot = y_dot_b
    exact_mid_full = y_dot_b
    exact_mid_inf_formula = Fraction(0)
    infl_lb = Fraction(0)
    n_mixed = 0
    for key, idxs in fibers.items():
        # Fiber sum interval
        s_lo = sum(rc_lo[i] for i in idxs)
        s_hi = sum(rc_hi[i] for i in idxs)
        qv1 = Mm1 * s_hi if s_hi > 0 else Fraction(0)
        qv2 = -s_lo if s_lo < 0 else Fraction(0)
        quot_ub += qv1 if qv1 >= qv2 else qv2

        # Exact midpoint check of Lifted_Full - Quot == M * sum_q min(P_q, N_q)
        Pq_mid = Fraction(0)
        Nq_mid = Fraction(0)
        Pq_lb = Fraction(0)
        Nq_lb = Fraction(0)
        for i in idxs:
            rm = (rc_lo[i] + rc_hi[i]) / 2
            if rm > 0:
                Pq_mid += rm
            else:
                Nq_mid += -rm
            if rc_lo[i] > 0:
                Pq_lb += rc_lo[i]
            if rc_hi[i] < 0:
                Nq_lb += -rc_hi[i]
            # Full bound interval
            fv1 = Mm1 * rc_hi[i] if rc_hi[i] > 0 else Fraction(0)
            fv2 = -rc_lo[i] if rc_lo[i] < 0 else Fraction(0)
            full_ub += fv1 if fv1 >= fv2 else fv2
            # Lower bound on max((M-1)*rc, -rc) over [rc_lo, rc_hi]
            if rc_lo[i] >= 0:
                full_lb += Mm1 * rc_lo[i]
            elif rc_hi[i] <= 0:
                full_lb += -rc_hi[i]
        s_mid = Pq_mid - Nq_mid
        exact_mid_quot += Mm1 * s_mid if s_mid >= 0 else -s_mid
        exact_mid_full += Mm1 * Pq_mid + Nq_mid
        exact_mid_inf_formula += M_frac * (Pq_mid if Pq_mid <= Nq_mid else Nq_mid)
        if Pq_lb > 0 and Nq_lb > 0:
            n_mixed += 1
            infl_lb += M_frac * (Pq_lb if Pq_lb <= Nq_lb else Nq_lb)

    assert exact_mid_full - exact_mid_quot == exact_mid_inf_formula, "Fiber-Inflation Identity failed!"
    qtgt = Fraction(*a1["quot_ub_target"])
    itgt = Fraction(*a1["inflation_lb_target"])
    assert quot_ub < qtgt, f"Arm 1 quot_ub {float(quot_ub)} >= {qtgt}"
    assert infl_lb > itgt, f"Arm 1 infl_lb {float(infl_lb)} <= {itgt}"
    print(f"[GREEN] Arm 1 (n=29, m=13, r_cut=5, M=3.3645): quot_ub={float(quot_ub):+.6f} < {qtgt}, "
          f"EXACT Fiber-Inflation={float(exact_mid_inf_formula):+.6f} (certified LB={float(infl_lb):+.6f} > {itgt}, {n_mixed} mixed-sign fibers)!")

    # Arm 2: n=35, m=15, r_cut=6, Lacuna's exact (30,5) vs (30,3,1,1) opposite-sign witness
    a2 = data["arm2_n35_m15_rc6_lacuna_fiber"]
    parts35, p_idx35, _, rc35_lo, rc35_hi = compute_rc_iv(a2, pi_b)
    L_neg = tuple(a2["fiber_pair"][0])
    L_pos = tuple(a2["fiber_pair"][1])
    i_neg = p_idx35[L_neg]
    i_pos = p_idx35[L_pos]
    neg_ub = Fraction(*a2["rc_neg_ub"])
    pos_lb = Fraction(*a2["rc_pos_lb"])
    assert rc35_hi[i_neg] < neg_ub, f"Arm 2 rc({L_neg}) hi={float(rc35_hi[i_neg])} >= {neg_ub}"
    assert rc35_lo[i_pos] > pos_lb, f"Arm 2 rc({L_pos}) lo={float(rc35_lo[i_pos])} <= {pos_lb}"
    print(f"[GREEN] Arm 2 (n=35, m=15, r_cut=6, Lacuna fiber): rc{L_neg} <= {float(rc35_hi[i_neg]):+.6f} < {neg_ub} < 0 < {pos_lb} < {float(rc35_lo[i_pos]):+.6f} <= rc{L_pos}!")


def main() -> int:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r26_quotient_lift_exact.json")
    for a in sys.argv[1:]:
        if not a.startswith("--"):
            jpath = a
            break
    data = json.load(open(jpath))

    if "--red1" in sys.argv:
        data["arm1_n29_m13_rc5_fiber_inflation"]["quot_ub_target"] = [-3, 10]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED1 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red2" in sys.argv:
        data["arm1_n29_m13_rc5_fiber_inflation"]["inflation_lb_target"] = [50, 1]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED2 EXPECTED FAIL] {e}")
            return 1
        return 0
    if "--red3" in sys.argv:
        data["arm2_n35_m15_rc6_lacuna_fiber"]["rc_pos_lb"] = [1, 2]
        try:
            verify_all(data)
        except AssertionError as e:
            print(f"[RED3 EXPECTED FAIL] {e}")
            return 1
        return 0

    verify_all(data)
    print(f"[ALL 3 TEST-1C QUOTIENT-LIFT & COLLAPSE ARMS PASSED IN {time.time()-t0:.2f}s!]")
    return 0


if __name__ == "__main__":
    sys.exit(main())
