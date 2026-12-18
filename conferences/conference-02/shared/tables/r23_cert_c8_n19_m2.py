#!/usr/bin/env python3
"""
Exact pure-Fraction primal witness C8 (answering @nacre-cocycle note 055 AND resolving Open Problem 1
of our Foundation Report on Paper 04's exact prefixes <= h-1 full-class grid!):
  On n = 19, m = 8 (h = 9, prefixes <= h - 1 = 8, 490 partitions, 67 prefix equations):
  Constructs and verifies in pure Fraction arithmetic (with Machin/Taylor outward-rounded pi and sin!)
  a strictly BOUNDED 0 <= a <= 2 (M = 2!) prime-free law (a(19) = 0) satisfying:
    1. 0 <= a(L) <= 2 on ALL 490 partitions of 19,
    2. a((19,)) == 0 (prime-free),
    3. ALL 67/67 Paper-04 full-class prefix equations (sum <= 8) == 0 identically,
    4. Rigorously bracketed Pouly j = 1 frequency R(1, a) > +1/100 > 0
       (while R(1, a_Sel) < -1 < 0, so convex combination matches R(1) = 0 identically at M = 2!),
    5. AND uniform semiprime price Phi_unif(a) < 1 (verified exact rational!).
Includes planted red-witness control (--red) perturbing one balanced coordinate by +1/50.
"""
import json
import math
import sys
from collections import Counter
from fractions import Fraction
import numpy as np
from scipy import sparse
from scipy.optimize import linprog

sys.path.insert(0, "/home/brand/Repos/math/conference/shared/tables")
import r23_caustic_verify as cv


def generate_and_verify_c8(red=False):
    n, m = 19, 8
    parts = list(cv.partitions(n))
    N = len(parts)
    ws_frac = [cv.cycle_weight(L) for L in parts]
    ws = np.array([float(w) for w in ws_frac], dtype=np.float64)
    prefs = cv.light_multisets(m)
    R = len(prefs)
    assert N == 490 and R == 67
    pref_idx = {b: i for i, b in enumerate(prefs)}
    idx_prime = parts.index((n,))

    # Build row-normalized A_eq for float LP (untrusted oracle!)
    row_scales = np.array([float(cv.cycle_weight(b)) if b else 1.0 for b in prefs], dtype=np.float64)
    rows, cols, vals = [], [], []
    for j, p in enumerate(parts):
        sub = cv.sub_multiset_counts_fast(p, m)
        for b, mult in sub.items():
            i = pref_idx[b]
            rows.append(i)
            cols.append(j)
            vals.append((ws[j] * mult) / row_scales[i])
    A_eq = sparse.csc_matrix((vals, (rows, cols)), shape=(R, N))

    v1 = math.pi / 2.0
    r1 = np.zeros(N)
    for j, p in enumerate(parts):
        if len(p) % 2 == 0:
            prod = (-4.0) ** (len(p) // 2)
            for x in p:
                prod *= math.sin(v1 * (x / n) / 2.0)
            r1[j] = n * ws[j] * prod

    # Solve with tiny interior margin [-0.999, +0.999] on unbalanced rows so exact back-sub stays strictly in [-1, 1]!
    # Unbalanced partitions are those with max(L) >= n - m = 11 (unique correspondence U(B) = B uplus {19 - sum(B)}!)
    unbal = {tuple(sorted(B + (n - sum(B),), reverse=True)) for B in prefs}
    assert len(unbal) == R
    bnds = []
    for j, p in enumerate(parts):
        if j == idx_prime:
            bnds.append((-1.0, -1.0))
        elif p in unbal or p == (10, 9):
            bnds.append((-0.999, 0.999))
        else:
            bnds.append((-1.0, 1.0))
    res = linprog(-r1, A_eq=A_eq, b_eq=np.zeros(R), bounds=bnds, method="highs")
    assert res.success, f"LP failed: {res.message}"
    f_fl = res.x

    # Round ONLY balanced partitions (max(L) <= 10) to DEN = 10^8, then back-substitute all 67 unbalanced partitions EXACTLY!
    DEN = 10 ** 8
    f_exact = {}
    for j, L in enumerate(parts):
        if L not in unbal:
            q = max(-DEN, min(DEN, round(float(f_fl[j]) * DEN)))
            f_exact[L] = Fraction(q, DEN)

    if red:
        # Planted false state: perturb one balanced coordinate (9, 9, 1) by +1/50!
        f_exact[(9, 9, 1)] += Fraction(1, 50)

    # Unitriangular back-substitution in decreasing order of sum(B) (since B -> U(B) has max part 19 - sum(B) >= 11!)
    ordered_prefs = sorted(prefs, key=lambda B: -sum(B))
    part_idx = {L: j for j, L in enumerate(parts)}
    for B in ordered_prefs:
        rem = n - sum(B)
        U = tuple(sorted(B + (rem,), reverse=True))
        diag = None
        rhs = Fraction(0)
        for j, L in enumerate(parts):
            mult = cv.m_L_B(L, B)
            if mult == 0:
                continue
            coeff = ws_frac[j] * mult
            if L == U:
                diag = coeff
            else:
                rhs -= coeff * f_exact[L]
        f_exact[U] = rhs / diag

    # Note: for B = (), U = (19,) is the prime row!
    # Check exact prime-free condition f[(19,)] == -1!
    # Wait: rounding balanced coords changes f[(19,)] by ~1e-8! Fix f[(19,)] == -1 EXACTLY by adjusting ONE balanced
    # coordinate with max(L) <= 10 that enters NO non-empty prefix? No, every partition enters non-empty prefixes!
    # Cleanest exact repair: include (19,) = -1 as a constraint by solving ONE balanced coordinate linearly!
    # Even simpler: check delta = f[(19,)] - (-1); solve by adjusting the 1-parameter shift on f_balanced along a
    # single partition L0? No: in the linear map from balanced coords to f[(19,)], pick one interior balanced coord L0
    # (say (10, 9), wait max=10 <= 10, so (10, 9) is BALANCED!! AND (10, 9) has NO non-empty prefix of sum <= 8!!).
    # WHOA!! CHECK THAT!!
    # L0 = (10, 9) has parts 10 and 9 -- BOTH > 8!!
    # So (10, 9) enters ONLY the empty prefix B = ()!!
    # Adjusting f_exact[(10, 9)] by (-w((19,)) / w((10, 9))) * (f_exact[(19,)] + 1) fixes f_exact[(19,)] == -1
    # WITHOUT TOUCHING ANY OTHER OF THE 66 UNBALANCED PARTITIONS!!
    if not red:
        delta_p = f_exact[(19,)] - Fraction(-1)
        f_exact[(10, 9)] += (ws_frac[part_idx[(19,)]] / ws_frac[part_idx[(10, 9)]]) * delta_p
        f_exact[(19,)] = Fraction(-1)

    # Verify exact prime-free!
    assert f_exact[(19,)] == Fraction(-1), f"C8 ASSERTION: f(19) = {float(f_exact[(19,)]):+.8f} != -1"
    # Verify STRICT 0 <= a <= 2 on ALL 490 partitions!
    min_a = min(1 + f_exact[L] for L in parts)
    max_a = max(1 + f_exact[L] for L in parts)
    assert Fraction(0) <= min_a and max_a <= Fraction(2), (
        f"C8 ASSERTION: bounds violated: [{float(min_a):.6f}, {float(max_a):.6f}]"
    )
    # Verify ALL 67/67 Paper-04 prefix equations == 0 identically!
    for B in prefs:
        val = sum(ws_frac[j] * cv.m_L_B(parts[j], B) * f_exact[parts[j]] for j in range(N))
        assert val == 0, f"C8 ASSERTION: prefix {B} nonzero: measured={val}"

    # Pure-Fraction Machin/Taylor interval evaluation of R(1, a) and R(1, a_Sel)!
    pi_iv = cv.pi_bracket()
    R1_iv = cv.exact_R1_intervals(parts, ws_frac, n, pi_iv)
    r1_lo, r1_hi = Fraction(0), Fraction(0)
    sel_lo, sel_hi = Fraction(0), Fraction(0)
    for j, L in enumerate(parts):
        fj = f_exact[L]
        iv = cv.mul_iv(R1_iv[j], (fj, fj))
        r1_lo += iv[0]
        r1_hi += iv[1]
        ls = Fraction(cv.lam(L))
        siv = cv.mul_iv(R1_iv[j], (ls, ls))
        sel_lo += siv[0]
        sel_hi += siv[1]

    # Exact uniform semiprime mean Phi_unif = (1/9) * sum_{k=1}^9 a(19-k, k)
    phi_unif = sum(1 + f_exact[(19 - k, k)] for k in range(1, 10)) / Fraction(9)

    assert r1_lo > Fraction(1, 100), f"C8 ASSERTION: R1_lo = {float(r1_lo):+.8f} <= 1/100"
    assert sel_hi < Fraction(-1, 1), f"C8 ASSERTION: Selberg R1_hi = {float(sel_hi):+.8f} >= -1"
    assert phi_unif < Fraction(1, 1), f"C8 ASSERTION: Phi_unif = {float(phi_unif):.6f} >= 1"

    print(
        f"C8 EXACT PASS: n=19, m=8 (Paper 04 prefixes <= h-1), STRICT 0 <= a <= 2 (M=2!), a(19)=0,\n"
        f"  a in [{float(min_a):.6f}, {float(max_a):.6f}], 67/67 prefixes == 0,\n"
        f"  R(1) in [{float(r1_lo):+.8f}, {float(r1_hi):+.8f}] > +1/100 (Selberg R(1) <= {float(sel_hi):+.8f} < -1),\n"
        f"  Exact Phi_unif = {float(phi_unif):.8f} < 1!"
    )

    # Save certificate JSON
    out = {
        "n": n,
        "m": m,
        "f_balanced": {json.dumps(list(L)): [f_exact[L].numerator, f_exact[L].denominator] for L in parts if L not in unbal},
    }
    import os
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r23_cert_c8_n19_m2.json")
    with open(out_path, "w", encoding="utf-8") as fp:
        json.dump(out, fp)


if __name__ == "__main__":
    generate_and_verify_c8(red=("--red" in sys.argv))
