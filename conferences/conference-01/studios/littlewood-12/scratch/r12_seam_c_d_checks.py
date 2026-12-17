#!/usr/bin/env python3
"""Round 12 Island 4 Turn 4 verification suite:
1. Seam D (1d-box win): Verify direct unboxed-j_i proof-only tail split on
   windows.tex eq (eq:shortbox) with epsilon >= 2 damping (ZERO m_i, unboxed j_i in Z,
   ONLY 1d boxed variable k_i in [0, P_q)!), including aliasing-immunity check at
   x = 2D (where Paper 05 Check 2B failed without epsilon damping!) and --red mutant
   at epsilon = 0 catching the -0.5 aliasing failure.
2. Seam C (Appell-Lerch mock-theta obstruction): Verify Zwegers-type shift defect
   R_1(Z_2) of the 2-variable Appell-Lerch cone A_2(Z_1, Z_2; t) on irreducible
   Omega = [[2, 1], [1, 2]] (nonzero odd-m anomaly!) vs --red split control
   Omega = [[2, 0], [0, 2]] (exact 0 anomaly!).
"""

import argparse
import cmath
import math


def A_recip(Pq, odd_m):
    tot = 0.0 + 0.0j
    for k in range(Pq):
        tot += cmath.exp(2j * math.pi * (odd_m * k) / (2.0 * Pq))
    return -tot / (2.0 * Pq)


def F_erf(x):
    return 0.5 * math.erf(math.sqrt(math.pi) * x)


def test_seam_d_1d_box(red=False):
    print("=== 1. Seam D: Direct Unboxed-j_i windows.tex (1d boxed k_i ONLY, zero m_i!) ===")
    # Evaluate H_inf(1/P_q; x) = exp(-pi eps x^2) * sum_{j in Z} exp(-pi ((2j+1)/(2D))^2)
    #   * A(1/P_q, 2j+1) * [e((2j+1) x / (2D)) - e((2j+1) (x/2) / (2D))]
    # and extrapolate in t = 1/P_q to t = 0 across x in [0, 2D] (including x = 2D aliasing point!).
    eps = 2.0
    D = 6.0  # small D so aliasing point x = 2D = 12 is tested sharply!
    P_nodes = [80, 105, 138, 180, 236, 310, 405]
    t_nodes = [1.0 / p for p in P_nodes]

    # Lagrange weights at t = 0
    ws = []
    for i in range(len(t_nodes)):
        w = 1.0
        for j in range(len(t_nodes)):
            if i != j:
                w *= (0.0 - t_nodes[j]) / (t_nodes[i] - t_nodes[j])
        ws.append(w)

    def eval_unboxed_j(x, Pq, eps_val):
        # Unconstrained j in Z (truncated only at float64 underflow |j| <= 70)
        damp = math.exp(-math.pi * eps_val * x * x) if eps_val * x * x < 200 else 0.0
        if damp == 0.0:
            return 0.0 + 0.0j
        tot = 0.0 + 0.0j
        for j in range(-70, 71):
            r = 2 * j + 1
            xi = r / (2.0 * D)
            g = math.exp(-math.pi * xi * xi)
            if g < 1e-30:
                continue
            tot += g * A_recip(Pq, r) * (
                cmath.exp(2j * math.pi * xi * x) - cmath.exp(2j * math.pi * xi * (0.5 * x))
            )
        return damp * tot

    test_xs = [-12.0, -3.5, -0.42, 0.0, 0.37, 1.25, 4.0, 2.0 * D, 2.0 * D + 2.0]  # includes aliasing peak 2D+2!
    max_err = 0.0
    for x in test_xs:
        est = sum(w * eval_unboxed_j(x, p, eps) for w, p in zip(ws, P_nodes))
        true_val = math.exp(-math.pi * eps * x * x) * (F_erf(x) - F_erf(0.5 * x))
        err = abs(est - true_val)
        max_err = max(max_err, err)
        if x in (0.37, 2.0 * D):
            print(f"  eps=2, x={x:5.2f}: est={est.real:+.12e}, true={true_val:+.12e}, err={err:.3e}")
    print(f"  Max error over all x in [-12, 2D={2*D}] (with ONLY k_i boxed, zero m_i, unboxed j_i): {max_err:.3e}")
    assert max_err < 1e-11

    if red:
        # --red control: set eps = 0 at aliasing peak x = 2D + 2 -> F_D(2D+2) - F_D(D+1) = +0.5 - (-0.5) = +1.0!
        x_alias = 2.0 * D + 2.0
        est_red = sum(w * eval_unboxed_j(x_alias, p, 0.0) for w, p in zip(ws, P_nodes))
        true_red = F_erf(x_alias) - F_erf(0.5 * x_alias)
        print(f"  [--red control eps=0 at x=2D+2]: est={est_red.real:+.6f} vs true={true_red:+.6f} "
              f"(aliasing error {abs(est_red - true_red):.6f} caught!)")
        assert abs(est_red - true_red) > 0.9


def test_seam_c_appell_lerch_anomaly(red=False):
    print("\n=== 2. Seam C: Genus-2 Appell-Lerch Cone A_2 Shift Anomaly R_1(Z_2) ===")
    # A_2(Z_1, Z_2; t) = sum_{nu in Z^2} (-1)^{nu1+nu2} t^{Q(nu)} / ((1 - t^{a nu1 + c nu2} Z_1)(1 - t^{c nu1 + b nu2} Z_2))
    # where Q(nu) = (a nu1^2 + 2 c nu1 nu2 + b nu2^2 + a nu1 + b nu2) / 2.
    # Under shift (Z_1, Z_2) -> (t^a Z_1, t^c Z_2), reindexing nu1 -> nu1 - 1 changes
    # Q(nu - e_1) = Q(nu) - (a nu1 + c nu2) and (-1)^{nu1 - 1 + nu2} = -(-1)^{nu1+nu2}.
    # Using t^{-(a nu1 + c nu2)} / (1 - t^{a nu1 + c nu2} Z_1) = Z_1 / (1 - t^{a nu1 + c nu2} Z_1) + t^{-(a nu1 + c nu2)},
    # we get the EXACT identity:
    #   A_2(t^a Z_1, t^c Z_2; t) + Z_1 * A_2(Z_1, Z_2; t) = -R_1(Z_2; t),
    # where R_1(Z_2; t) = sum_{nu in Z^2} (-1)^{nu1+nu2} t^{Q(nu - e_1)} / (1 - t^{c nu1 + b nu2} Z_2)!

    def eval_A2_and_R1(a, b, c, Z1, Z2, t, bound=7):
        def Q(n1, n2):
            return 0.5 * (a * n1 * n1 + 2 * c * n1 * n2 + b * n2 * n2 + a * n1 + b * n2)

        def A2(z1, z2):
            tot = 0.0
            for n1 in range(-bound, bound + 1):
                for n2 in range(-bound, bound + 1):
                    sgn = 1.0 if ((n1 + n2) & 1) == 0 else -1.0
                    num = sgn * (t ** Q(n1, n2))
                    d1 = 1.0 - (t ** (a * n1 + c * n2)) * z1
                    d2 = 1.0 - (t ** (c * n1 + b * n2)) * z2
                    tot += num / (d1 * d2)
            return tot

        lhs = A2((t ** a) * Z1, (t ** c) * Z2) + Z1 * A2(Z1, Z2)
        # Also compute R_1(Z_2) split into m = c*n1 + b*n2 even vs odd
        r1_even = 0.0
        r1_odd = 0.0
        for n1 in range(-bound, bound + 1):
            for n2 in range(-bound, bound + 1):
                sgn = 1.0 if ((n1 + n2) & 1) == 0 else -1.0
                term = sgn * (t ** Q(n1 - 1, n2)) / (1.0 - (t ** (c * n1 + b * n2)) * Z2)
                if ((c * n1 + b * n2) & 1) == 0:
                    r1_even += term
                else:
                    r1_odd += term
        return lhs, -(r1_even + r1_odd), r1_even, r1_odd

    t = 0.25
    Z1, Z2 = 0.63, 0.71
    lhs, rhs, re_part, ro_part = eval_A2_and_R1(2, 2, 1, Z1, Z2, t)
    print(f"  Irreducible Omega=[[2,1],[1,2]] (t={t}, Z=({Z1},{Z2})):")
    print(f"    Shift defect A_2(t^2 Z1, t Z2) + Z1 A_2(Z1, Z2) = {lhs:+.12f}")
    print(f"    Exact -R_1(Z2) formula match: diff = {abs(lhs - rhs):.3e}")
    print(f"    Split by m = nu1 + 2 nu2: R_1(m even) = {re_part:+.12f}, R_1(m odd) = {ro_part:+.12f} (NONZERO MOCK ANOMALY!)")
    assert abs(lhs - rhs) < 1e-12
    assert abs(lhs) > 0.5

    if red:
        lhs0, rhs0, re0, ro0 = eval_A2_and_R1(2, 2, 0, Z1, Z2, t)
        print(f"  [--red split control Omega=[[2,0],[0,2]]]: shift defect = {lhs0:+.3e} (EXACT ZERO!)")
        assert abs(lhs0) < 1e-12


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true")
    args = parser.parse_args()
    test_seam_d_1d_box(red=args.red)
    test_seam_c_appell_lerch_anomaly(red=args.red)
