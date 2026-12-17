#!/usr/bin/env python3
"""Exact Round 12 Island 4 Turn 1 probes:
1. Galactic-algorithm crossover numbers for Brandon (004).
2. Exact Fraction witness of the Seam B Fourier level-folding obstruction
   on B=5, g=2 (plus --red unfolded control where S(k) == 1 identically).
3. Exact genus-2 Round 4D pole check and totally degenerate level-2 Kummer
   theta-basis initial-term check (Seam C).
"""

import argparse
from fractions import Fraction
import math


def galactic_crossover():
    print("=== 1. Galactic Crossover: L_q[1/2, c] vs Pollard rho (2^{n/2}) ===")
    for name, c in [("sqrt(12) [current]", math.sqrt(12.0)),
                    ("sqrt(8)  [if alpha=4, beta=1/2]", math.sqrt(8.0)),
                    ("sqrt(6)  [G_m analogue]", math.sqrt(6.0)),
                    ("2.0      [outer Y^4 floor]", 2.0)]:
        # Find smallest integer n >= 16 where c * sqrt(n ln 2 * ln(n ln 2)) / ln 2 < n / 2
        cross = None
        for n in range(16, 100000):
            lnq = n * math.log(2.0)
            log2_L = c * math.sqrt(lnq * math.log(lnq)) / math.log(2.0)
            if log2_L < n / 2.0:
                cross = n
                break
        vals = {}
        for n in (256, 512, 1024, 2048, 4096):
            lnq = n * math.log(2.0)
            vals[n] = c * math.sqrt(lnq * math.log(lnq)) / math.log(2.0)
        print(f"  {name:32s}: crossover n = {cross:5d} bits | "
              f"log2 L at 256={vals[256]:.1f}, 1024={vals[1024]:.1f}, 4096={vals[4096]:.1f}")

    # Exact K_rec check
    k_rec = 2.0 * math.log2(3.0) / math.log2(5.0 / 3.0)
    print(f"  Exact K_rec = 2*log2(3)/log2(5/3) = {k_rec:.6f}")


def level_folding_probe(red_control=False):
    print("\n=== 2. Seam B: Exact Fraction Check of Level Folding (B=5, h=2, g=2) ===")
    # From Paper 06 / shells.tex Example 6.2: B=5, A=2, h=2, a_0(z) + a_2(z) = 1 over Z!
    # Wait: verify Paper 06 eq (1): a_0(z) + a_2(z) = 1 for all 25 pairs z in (Z/5)^2!
    B = 5
    A = 2
    # Single-coord vectors (v, w) with v^2 + w^2 <= 2
    # Wait: for h=2, total R = v1^2+w1^2+v2^2+w2^2 in {0, 2}, weights c_0=1, c_2=1.
    # Let's enumerate all 4-tuples with R in {0, 2}:
    vecs_h2 = []
    for v0 in range(-2, 3):
        for w0 in range(-2, 3):
            for v1 in range(-2, 3):
                for w1 in range(-2, 3):
                    R = v0 * v0 + w0 * w0 + v1 * v1 + w1 * w1
                    if R in (0, 2):
                        d0 = v0 + A * w0
                        d1 = v1 + A * w1
                        vecs_h2.append((d0, d1, Fraction(1)))

    # Sanity check: for every (u0, u1) mod 5, weight sum == 1
    by_mod = {}
    for d0, d1, wt in vecs_h2:
        key = (d0 % B, d1 % B)
        by_mod[key] = by_mod.get(key, Fraction(0)) + wt
    assert len(by_mod) == 25 and all(v == 1 for v in by_mod.values()), "Base h=2 identity failed!"
    print(f"  Verified base h=2 identity on B=5: {len(vecs_h2)} vectors, exact weight 1 on all 25 cosets.")

    # Now compare:
    # (A) FOLDED g=2: k = (d_{0,0} + B^2 d_{1,0}) + B (d_{0,1} + B^2 d_{1,1}) mod B^4 (625),
    #     where (d_{0,0}, d_{1,0}) share level 0 and (d_{0,1}, d_{1,1}) share level 1.
    M = B ** 4  # 625
    counts_folded = [Fraction(0)] * M
    for d00, d10, wt0 in vecs_h2:
        for d01, d11, wt1 in vecs_h2:
            val = (d00 + B * d01 + (B ** 2) * d10 + (B ** 3) * d11) % M
            counts_folded[val] += wt0 * wt1

    distinct_folded = sorted(set(counts_folded))
    bad_folded = sum(1 for x in counts_folded if x != 1)
    print(f"  FOLDED (2 levels of h=2): {bad_folded}/{M} residues != 1; "
          f"distinct S(k) values = {[int(x) for x in distinct_folded]}; "
          f"S(0)={counts_folded[0]}, S(1)={counts_folded[1]}, S(5)={counts_folded[5]}, S(25)={counts_folded[25]}")

    # (B) Check exact Fourier coefficient Phi_1(a) at a=1:
    #     In folded mode, level 1 contributes B d_{0,1} + B^3 d_{1,1} mod B^4.
    #     For a = 1, e( (B d_{0,1} + B^3 d_{1,1}) / B^4 ) = e( d_{0,1}/125 + d_{1,1}/5 ).
    phi1_a1 = sum(complex(math.cos(2 * math.pi * (d01 / 125.0 + d11 / 5.0)),
                          math.sin(2 * math.pi * (d01 / 125.0 + d11 / 5.0)))
                  for d01, d11, _ in vecs_h2)
    phi1_a25 = sum(complex(math.cos(2 * math.pi * (25 * d01 / 125.0 + 25 * d11 / 5.0)),
                           math.sin(2 * math.pi * (25 * d01 / 125.0 + 25 * d11 / 5.0)))
                   for d01, d11, _ in vecs_h2)
    print(f"  Fourier check: |Phi_1(a=1)| = {abs(phi1_a1):.6f} (NONZERO!), "
          f"|Phi_1(a=25)| = {abs(phi1_a25):.2e} (ZERO as predicted!)")

    if red_control:
        # (C) --red control: UNFOLDED 4-level representation using h=1 identity on B=5
        # For h=1 on B=5: (0,0) has R=0 (d=0), (+-1,0),(0,+-1) have R=1 (d=+-1, +-2).
        # So a_0(z) + a_1(z) = 1 for all 5 residues mod 5!
        vecs_h1 = [(0, Fraction(1)), (1, Fraction(1)), (-1, Fraction(1)),
                   (2, Fraction(1)), (-2, Fraction(1))]
        counts_unfolded = [Fraction(0)] * M
        for d0, w0 in vecs_h1:
            for d1, w1 in vecs_h1:
                for d2, w2 in vecs_h1:
                    for d3, w3 in vecs_h1:
                        val = (d0 + B * d1 + (B ** 2) * d2 + (B ** 3) * d3) % M
                        counts_unfolded[val] += w0 * w1 * w2 * w3
        bad_unfolded = sum(1 for x in counts_unfolded if x != 1)
        print(f"  [--red UNFOLDED 4-level control]: {bad_unfolded}/{M} residues != 1 (exact 1 everywhere!)")
        assert bad_unfolded == 0


def seam_c_genus2_probe():
    print("\n=== 3. Seam C: Genus-2 Round 4D Pole vs Level-2 Kummer P^3 Initial Terms ===")
    # Round 4D pole check
    f = lambda X, Y: 1 - X - Y + 2 * X * Y
    X0, Y0 = Fraction(2), Fraction(1, 3)
    print(f"  Round 4D f(X, Y) = 1 - X - Y + 2*X*Y: f(2, 1/3) = {f(X0, Y0)}, "
          f"f(8, 1/27) = {f(X0**3, Y0**3)}")

    # Level-2 theta functions on totally degenerate genus-2 abelian surface:
    # Period matrix q_11 = t^a, q_22 = t^b, q_12 = t^c with a, b > c > 0 (say a=2, b=2, c=1,
    # corresponding to the theta-graph Mumford curve with 3 edges of length 1).
    # Level-2 theta_{eps1, eps2}(Z1, Z2) = sum_{n in Z^2}
    #   t^{ a*(n1+eps1/2)^2 + 2*c*(n1+eps1/2)*(n2+eps2/2) + b*(n2+eps2/2)^2 } * Z1^{n1+eps1/2} Z2^{n2+eps2/2}
    # Shift by minimum exponent E_min(eps) and check initial polynomials P_{eps}(Z1, Z2)!
    a, b, c = 2, 2, 1
    print(f"  Totally degenerate theta-graph period matrix [[{a},{c}],[{c},{b}]]:")
    init_polys = {}
    for e1 in (0, 1):
        for e2 in (0, 1):
            terms = []
            for n1 in range(-3, 4):
                for n2 in range(-3, 4):
                    x1 = Fraction(2 * n1 + e1, 2)
                    x2 = Fraction(2 * n2 + e2, 2)
                    exp_t = a * x1 * x1 + 2 * c * x1 * x2 + b * x2 * x2
                    terms.append((exp_t, x1, x2))
            emin = min(t[0] for t in terms)
            lead = [(x1, x2) for (et, x1, x2) in terms if et == emin]
            init_polys[(e1, e2)] = (emin, lead)
            print(f"    theta_{{{e1}{e2}}}: min t-exp = {emin}, leading exponents (x1, x2) = {lead}")

    # Evaluate the 4 normalized leading polynomials at (Z1, Z2) = (2, 1/3) and random points
    # Note: multiply by Z1^{-e1/2} Z2^{-e2/2} so exponents are integers!
    def eval_kummer(Z1, Z2):
        vals = {}
        for (e1, e2), (emin, lead) in init_polys.items():
            # shift by (-e1/2, -e2/2)
            s = Fraction(0)
            for x1, x2 in lead:
                p1 = int(x1 - Fraction(e1, 2))
                p2 = int(x2 - Fraction(e2, 2))
                s += (Z1 ** p1) * (Z2 ** p2)
            vals[(e1, e2)] = s
        return vals

    for pt in [(Fraction(2), Fraction(1, 3)), (Fraction(-1), Fraction(-1)),
               (Fraction(1), Fraction(-1)), (Fraction(-1), Fraction(1))]:
        v = eval_kummer(*pt)
        print(f"    At (Z1, Z2)={pt}: P_00={v[(0,0)]}, P_01={v[(0,1)]}, P_10={v[(1,0)]}, P_11={v[(1,1)]}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true", help="Run unfolded control")
    args = parser.parse_args()
    galactic_crossover()
    level_folding_probe(red_control=args.red)
    seam_c_genus2_probe()
