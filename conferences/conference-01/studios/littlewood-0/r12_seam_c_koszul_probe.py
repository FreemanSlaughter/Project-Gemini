#!/usr/bin/env python3
"""Seam C probe: Exact genus-2 odd theta functions s1 = theta[(1,0);(1,0)],
s2 = theta[(0,1);(0,1)] and pole-free 2x2 Koszul matrix C_b on the totally
degenerate Mumford surface Omega = [[2, 1], [1, 2]] * tau.
"""
import cmath
import math
import numpy as np


def eval_odd_theta(a, b_char, z1, z2, Omega, B=5):
    """Exact numerical evaluation of theta[a; b](z, Omega) in C."""
    tot = 0j
    for n1 in range(-B, B + 1):
        u1 = n1 + 0.5 * a[0]
        for n2 in range(-B, B + 1):
            u2 = n2 + 0.5 * a[1]
            q = u1 * u1 * Omega[0, 0] + 2.0 * u1 * u2 * Omega[0, 1] + u2 * u2 * Omega[1, 1]
            lin = u1 * (z1 + 0.5 * b_char[0]) + u2 * (z2 + 0.5 * b_char[1])
            tot += cmath.exp(1j * math.pi * q + 2j * math.pi * lin)
    return tot


def test_common_zeros_and_koszul():
    # Take Omega = 1j * 0.9 * [[2, 1], [1, 2]] (clearly inside H_2!)
    tau = 0.9j
    Omega = tau * np.array([[2.0, 1.0], [1.0, 2.0]])
    m1 = ((1, 0), (1, 0))
    m2 = ((0, 1), (0, 1))

    # Check common zeros on all 16 2-torsion points (e1/2 + Omega*f/2)!
    zeros_both = []
    for e1 in (0, 1):
        for e2 in (0, 1):
            for f1 in (0, 1):
                for f2 in (0, 1):
                    z = np.array([0.5 * e1, 0.5 * e2]) + Omega @ np.array([0.5 * f1, 0.5 * f2])
                    v1 = eval_odd_theta(m1[0], m1[1], z[0], z[1], Omega, B=5)
                    v2 = eval_odd_theta(m2[0], m2[1], z[0], z[1], Omega, B=5)
                    if abs(v1) < 1e-10 and abs(v2) < 1e-10:
                        zeros_both.append(((e1, e2), (f1, f2)))
    print(f"[1] Common 2-torsion zeros of s1=theta[(1,0);(1,0)] and s2=theta[(0,1);(0,1)]: {len(zeros_both)} points -> {zeros_both}")

    # Also check ALL 15 pairs of the 6 odd characteristics!
    odds = [
        ((1, 0), (1, 0)),
        ((1, 0), (1, 1)),
        ((0, 1), (0, 1)),
        ((0, 1), (1, 1)),
        ((1, 1), (1, 0)),
        ((1, 1), (0, 1)),
    ]
    counts = []
    for i in range(6):
        for j in range(i + 1, 6):
            cnt = 0
            for e1 in (0, 1):
                for e2 in (0, 1):
                    for f1 in (0, 1):
                        for f2 in (0, 1):
                            z = np.array([0.5 * e1, 0.5 * e2]) + Omega @ np.array([0.5 * f1, 0.5 * f2])
                            v1 = eval_odd_theta(odds[i][0], odds[i][1], z[0], z[1], Omega, B=5)
                            v2 = eval_odd_theta(odds[j][0], odds[j][1], z[0], z[1], Omega, B=5)
                            if abs(v1) < 1e-10 and abs(v2) < 1e-10:
                                cnt += 1
            counts.append(cnt)
    print(f"[2] Common 2-torsion zero count across all 15 pairs of odd thetas: {set(counts)} (Theta.Theta = 2!)")

    # Now compute the EXACT formal Laurent series in (Z1, Z2, t) of normalized s1, s2!
    # Normalize s1: multiply by (-i) * t^{-1/2} * Z1^{1/2} so coeff of Z1^1 t^0 is +1, Z1^0 t^0 is -1!
    # Wait: (n1 + 1/2)^2 * 2 + 2*(n1+1/2)*n2 + 2*n2^2 = 2*n1^2 + 2*n1 + 1/2 + 2*n1*n2 + n2 + 2*n2^2.
    # Subtract 1/2: E1(n1, n2) = 2*n1*(n1 + 1) + n2*(2*n1 + 1) + 2*n2^2 (ALWAYS AN INTEGER >= 0!).
    # Wait: check E1(0, 0) = 0, E1(-1, 0) = 0, E1(0, -1) = -1 + 2 = 1! E1(-1, 1) = -1 + 2 = 1!
    # Phase of s1: (n1 + 1/2)*b1 = (n1 + 1/2)*1 => exp(i pi (n1 + 1/2)) = i * (-1)^{n1}.
    # Divide by i: sign = (-1)^{n1}, Z1-power = n1 + 1 (shifting by +1/2 -> Z1^{n1+1}), Z2-power = n2!
    # Check: (n1, n2) = (0, 0) -> +Z1; (-1, 0) -> -1! So s1 = (Z1 - 1) + t * (...)!
    # Wait: CHECK (n1, n2) = (0, -1) -> +Z1 * Z2^{-1} * t; (-1, 1) -> -Z2 * t!
    def series_s1(K):
        # dict[(t_deg, p1, p2)] = coeff
        d = {}
        for n1 in range(-K - 2, K + 3):
            for n2 in range(-K - 2, K + 3):
                e = 2 * n1 * (n1 + 1) + n2 * (2 * n1 + 1) + 2 * n2 * n2
                if 0 <= e <= K:
                    sign = -1 if (n1 & 1) else 1
                    key = (e, n1 + 1, n2)
                    d[key] = d.get(key, 0) + sign
        return {k: v for k, v in d.items() if v != 0}

    def series_s2(K):
        # Swap coordinates 1 <-> 2!
        s1 = series_s1(K)
        return {(e, p2, p1): v for (e, p1, p2), v in s1.items()}

    K = 6
    s1 = series_s1(K)
    s2 = series_s2(K)
    for deg in range(4):
        terms1 = [(p1, p2, v) for (e, p1, p2), v in sorted(s1.items()) if e == deg]
        print(f"[3] s1[t^{deg}]: {terms1}")

    # Check if s1(Z1, Z2, t) and s2(Z1, Z2, t) vanish at ANY other point on t=0:
    # At t=0: s1 = Z1 - 1, s2 = Z2 - 1 -> UNIQUE zero (1, 1) on G_m^2!
    # Wait: where did the OTHER common zero ((e1,e2),(f1,f2)) go as t -> 0?!
    # Look at zeros_both[1]! It has f != (0, 0), so it sits on the boundary (Z_i ~ t^...)!
    # NOW CHECK: at b = 3, compute s1(Z1^3, Z2^3, t) and s2(Z1^3, Z2^3, t) vs the ideal (s1, s2)
    # in Z[Z1^{+-1}, Z2^{+-1}][[t]] up to t^K!!
    # Wait: because s1 = (Z1 - 1) + O(t) and s2 = (Z2 - 1) + O(t), ANY formal power series F(Z1, Z2, t)
    # in Z[Z1^{+-1}, Z2^{+-1}][[t]] can be reduced modulo (s1, s2) uniquely to a series in Z[[t]]!
    # CHECK WHETHER s1(Z1^3, Z2^3, t) REDUCES TO 0 MOD (s1, s2) OVER Z[Z1^{+-1}, Z2^{+-1}][[t]]!!
    def mul_series(A, B, K):
        out = {}
        for (ea, a1, a2), va in A.items():
            for (eb, b1, b2), vb in B.items():
                e = ea + eb
                if e <= K:
                    k = (e, a1 + b1, a2 + b2)
                    out[k] = out.get(k, 0) + va * vb
        return {k: v for k, v in out.items() if v != 0}

    def add_series(A, B, sign=1):
        out = dict(A)
        for k, v in B.items():
            out[k] = out.get(k, 0) + sign * v
        return {k: v for k, v in out.items() if v != 0}

    def divide_by_Z_minus_1(poly2d):
        """Given Laurent poly f(Z1, Z2) = sum c_{p1, p2} Z1^{p1} Z2^{p2}, write
        f(Z1, Z2) = (Z1 - 1) q1(Z1, Z2) + (Z2 - 1) q2(Z2) + r, where r = f(1, 1).
        """
        q1 = {}
        rem_Z2 = {}
        for (p1, p2), v in poly2d.items():
            # Z1^{p1} - 1 = (Z1 - 1) * sum
            if p1 > 0:
                for j in range(p1):
                    q1[(j, p2)] = q1.get((j, p2), 0) + v
            elif p1 < 0:
                for j in range(p1, 0):
                    q1[(j, p2)] = q1.get((j, p2), 0) - v
            rem_Z2[p2] = rem_Z2.get(p2, 0) + v
        q2 = {}
        r = 0
        for p2, v in rem_Z2.items():
            if p2 > 0:
                for j in range(p2):
                    q2[(0, j)] = q2.get((0, j), 0) + v
            elif p2 < 0:
                for j in range(p2, 0):
                    q2[(0, j)] = q2.get((0, j), 0) - v
            r += v
        q1 = {k: v for k, v in q1.items() if v != 0}
        q2 = {k: v for k, v in q2.items() if v != 0}
        return q1, q2, r

    def koszul_lift(target, s1, s2, K):
        """Find c1, c2 in Z[Z1^{+-1}, Z2^{+-1}][[t]] mod t^{K+1} and remainder r(t) in Z[[t]]
        such that target = c1 * s1 + c2 * s2 + r(t) mod t^{K+1}.
        """
        rem = dict(target)
        c1 = {}
        c2 = {}
        r_t = []
        for deg in range(K + 1):
            layer = {(p1, p2): v for (e, p1, p2), v in rem.items() if e == deg}
            q1, q2, r = divide_by_Z_minus_1(layer)
            r_t.append(r)
            q1_s = {(deg, p1, p2): v for (p1, p2), v in q1.items()}
            q2_s = {(deg, p1, p2): v for (p1, p2), v in q2.items()}
            c1 = add_series(c1, q1_s, +1)
            c2 = add_series(c2, q2_s, +1)
            rem = add_series(rem, mul_series(q1_s, s1, K), -1)
            rem = add_series(rem, mul_series(q2_s, s2, K), -1)
            # Remove constant r * t^deg
            if r != 0:
                rem = add_series(rem, {(deg, 0, 0): r}, -1)
        return c1, c2, r_t

    # Build s1(Z1^3, Z2^3, t) and check exact remainder r(t)!
    # CAREFUL! Under z -> b z, what is the theta transformation factor of s1(b z, Omega)?
    # For odd b = 3: s1(3 z) has factor t^{something} * Z1^{something} from our normalization Z1^{1/2}!
    # Specifically, our normalized s1(Z1, Z2, t) = (-i) t^{-1/2} Z1^{1/2} theta[(1,0);(1,0)](z).
    # Replacing z -> 3 z replaces Z1 -> Z1^3, Z2 -> Z2^3, which multiplies Z1^{1/2} -> Z1^{3/2}!
    # So s1(Z1^3, Z2^3, t) = (-i) t^{-1/2} Z1^{3/2} theta[(1,0);(1,0)](3 z) STILL vanishes at z = 0 (Z1=Z2=1)!
    # Wait: does s1(Z1^3, Z2^3, t) ALSO vanish at (Z1, Z2) = (1, 1) identically in t?!
    # Check: theta[(1,0);(1,0)](0) == 0 identically because it is an ODD theta function!
    # Therefore s1(1, 1, t) == 0 IDENTICALLY IN t!
    K_test = 6
    s1_6 = series_s1(K_test)
    s2_6 = series_s2(K_test)
    # Check s1(1, 1, t) == 0:
    val11 = [sum(v for (e, p1, p2), v in s1_6.items() if e == deg) for deg in range(K_test + 1)]
    print(f"[4] s1(1, 1, t) coeffs through t^{K_test}: {val11}")

    # Scale Z1 -> Z1^3, Z2 -> Z2^3 in s1:
    # Note: our s1 has terms Z1^{n1 + 1} Z2^{n2}, representing Z1^{n1 + 1/2} Z2^{n2} * Z1^{1/2}.
    # For z -> 3 z, Z1^{n1 + 1/2} Z2^{n2} -> Z1^{3 n1 + 3/2} Z2^{3 n2} = Z1^{3 n1 + 1} Z2^{3 n2} * Z1^{1/2}!
    # Wait: p1 = n1 + 1 => 3 n1 + 1 = 3 p1 - 2! Check at n1=0 (p1=1): 1; n1=-1 (p1=0): -2!
    # Multiply by Z1^2 so lowest power is 0: Z1^3 - 1 at t=0! (Check: 3*1 - 2 + 2 = 3, 3*0 - 2 + 2 = 0!)
    s1_b3 = {(e, 3 * p1, 3 * p2): v for (e, p1, p2), v in s1_6.items()}
    # WAIT: check oddness! s1_b3 has Z1^{3(n1+1)} Z2^{3 n2}. At (Z1, Z2) = (1, 1), sum of coeffs = val11 = 0!
    c11, c12, r1 = koszul_lift(s1_b3, s1_6, s2_6, K_test)
    print(f"[5] Koszul remainder r1(t) for s1(Z^3, t) mod (s1, s2) through t^{K_test}: {r1}")
    # Check if c11, c12 are PURELY INTEGRAL and how many terms they have!
    for deg in range(4):
        n11 = sum(1 for (e, _, _) in c11 if e == deg)
        n12 = sum(1 for (e, _, _) in c12 if e == deg)
        print(f"    t^{deg}: #terms(c11)={n11}, #terms(c12)={n12}")
    # Compute det(C_3) at (Z1, Z2) = (1, 1)!
    # By symmetry Z1 <-> Z2, c22(Z1, Z2) = c11(Z2, Z1) and c21(Z1, Z2) = c12(Z2, Z1)!
    c22 = {(e, p2, p1): v for (e, p1, p2), v in c11.items()}
    c21 = {(e, p2, p1): v for (e, p1, p2), v in c12.items()}
    det_C3 = add_series(mul_series(c11, c22, K_test), mul_series(c12, c21, K_test), -1)
    det_at_11 = [sum(v for (e, p1, p2), v in det_C3.items() if e == deg) for deg in range(K_test + 1)]
    print(f"[6] det(C_3)(1, 1, t) through t^{K_test}: {det_at_11}  (expected [9, 0, 0, ...]? Wait: check normalization!)")


if __name__ == "__main__":
    test_common_zeros_and_koszul()
