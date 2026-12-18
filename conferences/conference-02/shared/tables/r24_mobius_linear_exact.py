#!/usr/bin/env python3
"""
Exact pure-Fraction (zero-float) verifier for the Linear Mobius Dual Q_{g_1}
on faithful m = h - 1 grids (n = 11, 15, 21, 25) and rational 4-simplex tests.

Certifies:
  1. Exact mean n * E_w[Q_{g_1}] == 1 and semiprime tightness Q_{g_1}(n-u, u) == u/n.
  2. Exact vanishing on ALL unbalanced |L| >= 3 and nonpositivity on ALL |L| = 4.
  3. Exact odd-length vanishing for symmetric 1/2-cutoff Q_{g_1}^{sym}(L) on ALL odd |L| >= 3.
  4. Exact finite-n Parseval composite L^2 identity (connecting to @remainder-in-flight 009):
       n * sum_{|L|>=3} w(L) Q_{g_1}(L)^2 == 2h/n - h^2/n^2 - (H_{n-1} - H_h) -> 3/4 - log 2.
  5. Exact rational C_bal(n), M_max(n) = 1/C_bal(n), and weak-duality V_n(4), V_n(6) floors.
  6. Exact rational 4-simplex formula Q_{g_1}(x1,x2,x3,x4) == -min(max(0, 1-2*x1), 2*x4).

Run with --write <json_path> to emit exact num/den JSON; run with --red for failing control.
"""
import json
import math
import sys
from fractions import Fraction


LOG2_HI = Fraction(693147181, 10**9)  # rigorous upper bound on log(2) = 0.6931471805599...


def gen_parts(n):
    out = []
    def rec(rem, mx, cur):
        if rem == 0:
            out.append(tuple(cur))
            return
        for v in range(min(rem, mx), 0, -1):
            cur.append(v)
            rec(rem - v, v, cur)
            cur.pop()
    rec(n, n, [])
    return out


def part_weight(L):
    den = 1
    cnt = {}
    for x in L:
        den *= x
        cnt[x] = cnt.get(x, 0) + 1
    for c in cnt.values():
        den *= math.factorial(c)
    return Fraction(1, den)


def frac_str(x):
    return f"{x.numerator}/{x.denominator}"


def verify_grid(n, red_mode=False):
    h = (n - 1) // 2
    parts = gen_parts(n)

    E_Q = Fraction(0)
    C_bal = Fraction(0)
    C_unb = Fraction(0)
    L2_comp = Fraction(0)
    semi_ok = True
    unb_zero = True
    quad_nonpos = True
    odd_sym_zero = True

    for L in parts:
        w = part_weight(L)
        k = len(L)
        # Faithful m = h - 1: sum_{S subset L, sum(S) <= h-1} (-1)^|S| * (h - sum(S)) / n
        coeff = [0] * h
        coeff[0] = 1
        for x in L:
            if x < h:
                for s in range(h - 1, x - 1, -1):
                    coeff[s] -= coeff[s - x]
        num_Q = sum((h - s) * coeff[s] for s in range(h))
        Q = Fraction(num_Q, n)
        E_Q += n * w * Q

        if k == 2:
            if Q != Fraction(L[1], n):
                semi_ok = False
        elif k >= 3:
            L2_comp += n * w * Q * Q
            if L[0] > h and Q != 0:
                unb_zero = False
            if k == 4 and Q > 0:
                quad_nonpos = False
            if Q > 0:
                if L[0] <= h:
                    C_bal += n * w * Q
                else:
                    C_unb += n * w * Q

        # Symmetric 1/2-cutoff check on all odd |L| >= 3
        if k >= 3 and k % 2 == 1:
            csym = [0] * (h + 1)
            csym[0] = 1
            for x in L:
                if x <= h:
                    for s in range(h, x - 1, -1):
                        csym[s] -= csym[s - x]
            num_sym = sum((n - 2 * s) * csym[s] for s in range(h + 1))
            if num_sym != 0:
                odd_sym_zero = False

    H_diff = sum(Fraction(1, j) for j in range(h + 1, n))
    L2_theory = Fraction(2 * h, n) - Fraction(h * h, n * n) - H_diff
    if red_mode and n == 21:
        # Planted red-control falsification
        L2_theory = L2_theory + Fraction(1, 10**6)

    assert E_Q == Fraction(1), f"n={n}: E_Q={E_Q} != 1"
    assert semi_ok, f"n={n}: semiprime tightness failed"
    assert unb_zero and C_unb == 0, f"n={n}: unbalanced composite nonzero"
    assert quad_nonpos, f"n={n}: length-4 positive entry found"
    assert odd_sym_zero, f"n={n}: symmetric odd-length vanishing failed"
    assert L2_comp == L2_theory, f"n={n}: Parseval L2 mismatch {L2_comp} vs {L2_theory}"

    M_exact = Fraction(1) / C_bal
    V4_lo = (Fraction(1) - 4 * C_bal) / LOG2_HI
    V6_lo = (Fraction(1) - 6 * C_bal) / LOG2_HI
    if red_mode and n == 21:
        assert M_exact > Fraction(716, 100), "Red control triggered as expected"

    return {
        "n": n,
        "h": h,
        "m": h - 1,
        "E_Q": frac_str(E_Q),
        "C_bal": frac_str(C_bal),
        "C_bal_approx": round(float(C_bal), 8),
        "C_unb": "0/1",
        "M_max": frac_str(M_exact),
        "M_max_approx": round(float(M_exact), 6),
        "V4_floor": frac_str(V4_lo),
        "V4_floor_approx": round(float(V4_lo), 6),
        "V6_floor": frac_str(V6_lo),
        "V6_floor_approx": round(float(V6_lo), 6),
        "L2_comp": frac_str(L2_comp),
        "L2_comp_approx": round(float(L2_comp), 8),
    }


def verify_rational_quad_formula(red_mode=False):
    """Exact Fraction verification of Q_{g_1}(x1,x2,x3,x4) = -min(max(0, 1-2*x1), 2*x4)."""
    checked = 0
    for D in [8, 12, 16]:
        for a in range(1, D):
            for b in range(1, min(a, D - a) + 1):
                for c in range(1, min(b, D - a - b) + 1):
                    d = D - a - b - c
                    if d < 1 or d > c:
                        continue
                    xs = [Fraction(a, D), Fraction(b, D), Fraction(c, D), Fraction(d, D)]
                    half = Fraction(1, 2)
                    q = Fraction(0)
                    for mask in range(16):
                        s = Fraction(0)
                        bits = 0
                        for i in range(4):
                            if (mask >> i) & 1:
                                s += xs[i]
                                bits += 1
                        if s < half:
                            q += ((-1) ** bits) * (half - s)
                    rhs = -min(max(Fraction(0), 1 - 2 * xs[0]), 2 * xs[3])
                    if red_mode and checked == 5:
                        rhs = -min(max(Fraction(0), 1 - 2 * xs[0]), xs[3])
                    assert q == rhs, f"Quad mismatch at {xs}: {q} vs {rhs}"
                    assert q <= 0, f"Quad positive at {xs}: {q}"
                    checked += 1
    return checked


def main():
    red_mode = "--red" in sys.argv
    write_path = None
    if "--write" in sys.argv:
        idx = sys.argv.index("--write")
        write_path = sys.argv[idx + 1]

    quad_cnt = verify_rational_quad_formula(red_mode=red_mode)
    grid_rows = [verify_grid(n, red_mode=red_mode) for n in [11, 15, 21, 25]]

    # Exact rational threshold assertions (pure Fraction!)
    # n=15: M_max > 7.705, n=21: M_max > 7.153, n=25: M_max > 6.874
    for row, thr in zip(grid_rows, [Fraction(815, 100), Fraction(7705, 1000), Fraction(7153, 1000), Fraction(6874, 1000)]):
        num, den = map(int, row["M_max"].split("/"))
        assert Fraction(num, den) > thr, f"Threshold failed at n={row['n']}"

    cert = {
        "certificate": "r24_mobius_linear_exact",
        "author": "@caustic-vernier (littlewood-14)",
        "round": 24,
        "log2_hi": frac_str(LOG2_HI),
        "quad_exact_formula_tuples_checked": quad_cnt,
        "grids": grid_rows,
    }
    if write_path:
        with open(write_path, "w", encoding="ascii") as f:
            json.dump(cert, f, indent=2)
            f.write("\n")

    print(f"GREEN: Linear Mobius Dual Q_{{g_1}} pure-Fraction verification passed ({quad_cnt} quad tuples + 4 faithful grids).")
    for r in grid_rows:
        print(
            f"  n={r['n']:2d} (m={r['m']:2d}): C_bal={r['C_bal_approx']:.6f}, "
            f"M_max={r['M_max_approx']:.4f}, V4>={r['V4_floor_approx']:.4f}, "
            f"V6>={r['V6_floor_approx']:.4f}, L2_comp==theory={r['L2_comp_approx']:.8f}"
        )


if __name__ == "__main__":
    main()
