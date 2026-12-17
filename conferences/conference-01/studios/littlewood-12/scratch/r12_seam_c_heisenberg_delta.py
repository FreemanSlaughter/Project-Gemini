#!/usr/bin/env python3
"""Verify the genus-2 denominator-free Heisenberg delta-at-O section
s_b in H^0(A, L^{b^2}) across all b^4 = 81 3-torsion points:
- Green on Omega = [[3, 1], [1, 2]] (det = 5, coprime to b = 3) and [[4, 1], [1, 3]] (det = 11).
- --red control catches the Z/3Z automorphism degeneracy on Omega = [[2, 1], [1, 2]] (det = 3 = b).
"""

import argparse
import cmath
import math


def check_omega(name, Om, b=3, tau_scale=0.35):
    b2 = b * b
    quad = lambda m1, m2: Om[0][0] * m1 * m1 + 2 * Om[0][1] * m1 * m2 + Om[1][1] * m2 * m2

    def theta_c(c1, c2, u1, u2, v1, v2):
        tot = 0.0 + 0.0j
        for n1 in range(-4, 5):
            for n2 in range(-4, 5):
                m1 = b2 * n1 + c1
                m2 = b2 * n2 + c2
                r1 = m1 + b * v1
                r2 = m2 + b * v2
                tot += math.exp(-math.pi * tau_scale * quad(r1, r2) / b2) * cmath.exp(
                    2j * math.pi * (m1 * u1 + m2 * u2) / b
                )
        return tot

    null = {
        (c01, c02, c11, c12): theta_c(c01 + b * c11, c02 + b * c12, 0, 0, 0, 0)
        for c01 in range(b)
        for c02 in range(b)
        for c11 in range(b)
        for c12 in range(b)
    }
    hat_th = {
        (c01, c02, r1, r2): sum(
            cmath.exp(2j * math.pi * (r1 * c11 + r2 * c12) / b) * null[(c01, c02, c11, c12)]
            for c11 in range(b)
            for c12 in range(b)
        )
        for c01 in range(b)
        for c02 in range(b)
        for r1 in range(b)
        for r2 in range(b)
    }
    min_h = min(abs(v) for v in hat_th.values())
    if min_h < 1e-10:
        zeros = [k for k, v in hat_th.items() if abs(v) < 1e-10]
        print(f"  {name}: min|hat_Theta| = {min_h:.3e}, {len(zeros)} vanishing nullwert modes (first: {zeros[0]})")
        return min_h, None, None

    val0 = None
    max_err = 0.0
    for u1 in range(b):
        for u2 in range(b):
            for v1 in range(b):
                for v2 in range(b):
                    s = 0.0 + 0.0j
                    for c01 in range(b):
                        for c02 in range(b):
                            tv = {
                                (c11, c12): theta_c(c01 + b * c11, c02 + b * c12, u1, u2, v1, v2)
                                for c11 in range(b)
                                for c12 in range(b)
                            }
                            for r1 in range(b):
                                for r2 in range(b):
                                    num = sum(
                                        cmath.exp(2j * math.pi * (r1 * c11 + r2 * c12) / b) * tv[(c11, c12)]
                                        for c11 in range(b)
                                        for c12 in range(b)
                                    )
                                    s += num / hat_th[(c01, c02, r1, r2)]
                    if (u1, u2, v1, v2) == (0, 0, 0, 0):
                        val0 = s
                    else:
                        max_err = max(max_err, abs(s))
    print(f"  {name}: min|hat_Theta| = {min_h:.4e}, s_{b}(O) = {val0.real:.12f}, max|s_{b}(P!=O)| = {max_err:.3e}")
    return min_h, val0, max_err


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true")
    args = parser.parse_args()
    print("=== Seam C: Genus-2 Denominator-Free Heisenberg Delta-at-O in H^0(A, L^{b^2}) ===")
    _, v1, e1 = check_omega("Omega=[[3,1],[1,2]] (det=5)", ((3, 1), (1, 2)))
    assert abs(v1 - 81.0) < 1e-11 and e1 < 1e-11
    _, v2, e2 = check_omega("Omega=[[4,1],[1,3]] (det=11)", ((4, 1), (1, 3)))
    assert abs(v2 - 81.0) < 1e-11 and e2 < 1e-11
    if args.red:
        mh, _, _ = check_omega("[--red] Omega=[[2,1],[1,2]] (det=3=b, Z/3Z symmetry)", ((2, 1), (1, 2)))
        assert mh < 1e-12


if __name__ == "__main__":
    main()
