#!/usr/bin/env python3
"""Round 8 Island 1 Lab: Triple Sum x*y*z Corner/Middle Budget & Finite Selberg Weights.

Checks Afterglow 001 (splitting at y = b(x) = 4a^2 R / (R^2 + 4a^2)) and
Photon 002 (ordered two-mark bound 2.67 delta + exact finite Selberg lambda_Q on B_1, B_2, B_3).
"""

import concurrent.futures
import math
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M

H1 = 1.276996
C = 0.208


def b_of_x(x):
    R = 1.0 - x
    a = (C - x) / 2.0
    if a <= 0:
        return 0.0
    return (4.0 * a * a * R) / (R * R + 4.0 * a * a)


def integrate_001_002(delta, steps=2000):
    # Numerical check of Afterglow 001 and Photon 002 exact integrals
    dx = delta / steps
    tot_001 = 0.0
    tot_002 = 0.0
    tot_A = 0.0
    tot_true = delta - 1.5 * delta * delta  # exact continuous model in R7 042 units
    for i in range(steps):
        x = (i + 0.5) * dx
        R = 1.0 - x
        a = (C - x) / 2.0
        Ax = (R * R) / (4.0 * a)
        tot_A += Ax * dx
        bx = b_of_x(x)
        # Inner integral on [0, bx] for 001, and [x, bx] for 002
        # Integrate inner via 200 substeps
        n_in = 200
        in1 = 0.0
        if bx > 0:
            dy = bx / n_in
            for j in range(n_in):
                y = (j + 0.5) * dy
                num = R - y - (R * R * y) / (4.0 * a * a)
                if num > 0:
                    in1 += (num / (a - y / 2.0)) * dy
        in2 = 0.0
        if bx > x:
            dy = (bx - x) / n_in
            for j in range(n_in):
                y = x + (j + 0.5) * dy
                num = R - y - (R * R * y) / (4.0 * a * a)
                if num > 0:
                    in2 += (num / (a - y / 2.0)) * dy
        tot_001 += (Ax + in1) * dx
        tot_002 += (Ax + in2) * dx
    return tot_true, tot_A, tot_001, tot_002


def compute_finite_selberg_1_plus_lambda(d, x_deg, a_deg):
    """Exact finite unthinned Selberg weights 1 + lambda_Q for primes Q of deg y_deg <= a_deg
    away from a marked prime P of deg x_deg (using exact F_3[X] local densities g_P^0).
    """
    X = (0, 1)
    # Collect all irreducibles up to a_deg
    irreds = []
    for deg in range(1, max(1, a_deg) + 1):
        for p in M.monic_polys(deg):
            if all(M.p_mod(p, q) for q in irreds if len(q) - 1 <= deg // 2):
                irreds.append(p)
    # Build split prime odds h_P = g_P^0 / (1 - g_P^0)
    # g_P^0 = c_P * (1 - 1/p) / (p * (1 - c_P / p^2))
    # For P != X, c_P = 2 if (X/P) == 1 else 0.
    split_h_by_deg = {}
    split_cnt = {}
    for P in irreds:
        if P == X:
            continue
        dp = len(P) - 1
        if M.p_jacobi(X, P) == 1:
            p = 3 ** dp
            g0 = 2.0 * (1.0 - 1.0 / p) / (p * (1.0 - 2.0 / (p * p)))
            h0 = g0 / (1.0 - g0)
            split_h_by_deg[dp] = h0
            split_cnt[dp] = split_cnt.get(dp, 0) + 1

    # Compute J_0(m) away from one prime of deg x_deg (remove 1 prime of deg x_deg if x_deg <= a_deg)
    def calc_J(max_m, skip_degs):
        # Product over split primes of (1 + h_P z^{deg P}) truncated to max_m
        cnt = dict(split_cnt)
        for sd in skip_degs:
            if sd in cnt and cnt[sd] > 0:
                cnt[sd] -= 1
        poly = [1.0] + [0.0] * max_m
        for dp, c in sorted(cnt.items()):
            h0 = split_h_by_deg[dp]
            for _ in range(c):
                for j in range(max_m, dp - 1, -1):
                    poly[j] += poly[j - dp] * h0
        return sum(poly)

    J_all = calc_J(a_deg, [x_deg])
    res = {}
    for y_deg in sorted(split_h_by_deg.keys()):
        if y_deg > a_deg:
            continue
        # For a prime Q != P of deg y_deg:
        # Optimal Selberg lambda_Q = - J(a_deg - y_deg, away from P, Q) / J_all  * (1 / (1 - g_Q))?
        # Wait: exact Selberg formula (Friedlander-Iwaniec):
        # lambda_D = mu(D) * (1 / g(D)) * (1 / J) * sum_{E: DE <= z, (E, D)=1} g(DE)/phi(DE)
        # Wait: for D = Q prime: g(Q)/phi(Q) = g_Q / (1 - g_Q) = h_Q.
        # So lambda_Q = - (1 / g_Q) * (h_Q / J_all) * J(a_deg - y_deg, away from P, Q)
        #             = - (1 / (1 - g_Q)) * J(a_deg - y_deg, away from P, Q) / J_all
        # Check: if y_deg == a_deg, J(0) = 1 -> lambda_Q = -1 / ((1 - g_Q) * J_all).
        # Wait: check standard Selberg sum_{D|n} lambda_D = 1 + lambda_Q for n = Q:
        # Let's check with D = 1 and D = Q on a single prime Q:
        # Standard Selberg minimizes sum_{D1, D2} lambda_{D1} lambda_{D2} g([D1, D2]):
        # With y_D = mu(D) g(D) sum_{D|E} lambda_E = h(D) / J ->
        # lambda_D = (mu(D) / g(D)) * sum_{D|E} (g(E) / h(E)?) No:
        # Invert y_D = g(D) sum_{D|E} lambda_E (since sum_{d|D} mu(d) ...):
        # Actually z_d = sum_{d|e} lambda_e g(e) -> sum_{d|e} g(e) lambda_e = mu(d) / (h(d) ...)?
        # Exact standard formula: lambda_d = mu(d) * prod_{p|d} (1 / (1 - g_p)) * (1 / J) * sum_{m <= z/d, (m, d)=1} h(m)
        # Check for d=1: lambda_1 = 1 * (1/J) * J = 1!
        # Check for d=Q: lambda_Q = - (1 / (1 - g_Q)) * J(a_deg - y_deg, away from P, Q) / J_all!
        # Wait: check for a 1-prime universe {Q} with a_deg = y_deg:
        # J = 1 + h_Q = 1 / (1 - g_Q).
        # Then lambda_Q = -(1/(1-g_Q)) * 1 / (1/(1-g_Q)) = -1 -> 1 + lambda_Q = 0! EXACT!
        p = 3 ** y_deg
        gQ = 2.0 * (1.0 - 1.0 / p) / (p * (1.0 - 2.0 / (p * p)))
        J_sub = calc_J(a_deg - y_deg, [x_deg, y_deg])
        lam_Q = -(1.0 / (1.0 - gQ)) * J_sub / J_all
        res[y_deg] = (1.0 + lam_Q, y_deg / a_deg if a_deg > 0 else 1.0)
    return J_all, res


def worker_box(args):
    d, idx, U = args
    rng = random.Random(202608 + d * 100 + idx)
    X = (0, 1)
    n = 12 * d + 1
    U6 = M.p_pow(U, 6)
    triples = []  # list of (dx, dy, dz) sorted
    tw = 0
    for V in M.all_polys_lt(2 * d):
        h = M.p_add(U6, M.p_mul(X, M.p_pow(V, 3)))
        F = M.p_sub(M.p_mul(X, M.p_mul(h, h)), (1,))
        if len(M.p_gcd(F, U)) > 1:
            continue
        facs = M.factor_sqfree_monic(F, rng)
        if len(facs) == 1:
            tw += 1
        elif len(facs) == 3:
            degs = tuple(sorted(len(P) - 1 for P in facs))
            triples.append(degs)
    return tw, triples


def main():
    # 1. Exact x_* where x = b(x)
    lo, hi = 0.0, 0.1
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if b_of_x(mid) > mid:
            lo = mid
        else:
            hi = mid
    print(f"=== Exact x_* where x = b(x) (C={C}): x_* = {lo:.6f} (b(0) = {b_of_x(0.0):.6f}) ===")

    # 2. Check 001 & 002 integrals for delta = 0.02, 0.03, 0.04, 0.06, 0.08, 0.10
    print("=== Continuous Model vs. Afterglow 001 vs. Photon 002 Bounds (in R7 042 units) ===")
    print("  delta | true sum xyz | A-only (1st sq) | 001 (2-mark) | 002 (ordered) | 002/delta | 002/true")
    for delta in [0.02, 0.03, 0.04, 0.06, 0.08, 0.10, 0.12]:
        tr, tA, t1, t2 = integrate_001_002(delta)
        print(f"  {delta:5.2f} |   {tr:8.5f}   |    {tA:8.5f}     |   {t1:8.5f}   |    {t2:8.5f}   |  {t2/delta:7.4f}  |  {t2/tr:6.3f}x")

    # 3. Finite Selberg weight 1 + lambda_Q check at B_3 (d=3, n=37, a_deg=3)
    print("\n=== Exact Finite Selberg 1 + lambda_Q at B_3 (n=37, x=1/37, a_deg=3) ===")
    J_all, f_res = compute_finite_selberg_1_plus_lambda(3, 1, 3)
    print(f"  J_all(a_deg=3, away from X-1) = {J_all:.5f}")
    for y_deg, (val, asymp) in sorted(f_res.items()):
        print(f"  y_deg={y_deg} (y={y_deg/37:.4f}): finite (1+lam_Q)={val:+.5f}, (1+lam_Q)^2={val*val:.5f} vs asymp y/a={asymp:.4f} ((y/a)^2={asymp*asymp:.4f})")

    # 4. Exact B_1, B_2, B_3 triple census split across regimes!
    print("\n=== Exact B_1, B_2, B_3 Triple Sum x*y*z Budget (in R7 042 units H(1)*3^(3d)/n) ===")
    for d in [1, 2, 3]:
        n = 12 * d + 1
        unit = H1 * (3 ** (3 * d)) / n
        us = M.monic_polys(d)
        tw = 0
        triples = []
        with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
            for r in ex.map(worker_box, [(d, i, U) for i, U in enumerate(us)]):
                tw += r[0]
                triples.extend(r[1])
        tot = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples)
        c_04 = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dx / n <= 0.04)
        c_08 = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dx / n <= 0.08)
        c_20 = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dx / n <= 0.20)
        mid  = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dx / n > 0.20)
        # Check y <= b(x) and y <= a(x) counts
        cnt_le_b = sum(1 for dx, dy, dz in triples if dy / n <= b_of_x(dx / n))
        cnt_le_a = sum(1 for dx, dy, dz in triples if dy / n <= (C - dx / n) / 2.0)
        sum_le_a = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dy / n <= (C - dx / n) / 2.0)
        # Also check Afterglow's coffee-table criterion 1 - x - y < 3y (i.e. z < 3y) vs z >= 3y
        cnt_z_ge_3y = sum(1 for dx, dy, dz in triples if dz >= 3 * dy)
        sum_z_ge_3y = sum((dx * dy * dz) / (n ** 3) for dx, dy, dz in triples if dz >= 3 * dy)
        print(f"  B_{d} (n={n}, #tri={len(triples)}, unit={unit:.2f}):")
        print(f"    total sum xyz = {tot/unit:.5f} (model 1/6=0.16667) | x<=0.04: {c_04/unit:.5f} | 0.04<x<=0.08: {(c_08-c_04)/unit:.5f} | 0.08<x<=0.20: {(c_20-c_08)/unit:.5f} | balanced x>0.20: {mid/unit:.5f}")
        print(f"    y<=b(x) count={cnt_le_b}, y<=a(x) count={cnt_le_a} (sum xyz={sum_le_a/unit:.5f}) | z>=3y count={cnt_z_ge_3y} (sum={sum_z_ge_3y/unit:.5f})")
        # Print by smallest degree dx for B_3
        if d == 3:
            by_dx = {}
            for dx, dy, dz in triples:
                by_dx[dx] = by_dx.get(dx, 0.0) + (dx * dy * dz) / (n ** 3)
            print("    B_3 breakdown by smallest degree dx (dx, x=dx/37, norm sum xyz):")
            for dx in sorted(by_dx.keys()):
                print(f"      dx={dx:2d} (x={dx/n:.4f}): {by_dx[dx]/unit:.5f}  (cnt={sum(1 for t in triples if t[0]==dx)})")


if __name__ == "__main__":
    main()
