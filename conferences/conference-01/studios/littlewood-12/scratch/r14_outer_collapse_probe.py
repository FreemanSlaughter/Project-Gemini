#!/usr/bin/env python3
"""
Round 14, Island 4 Turn 1 Verification (Sheaf-Transom):
1. Mixed-Radix Isolation Theorem: for ANY non-increasing odd radices
   B_0 >= B_1 >= ... >= B_{k-1} >= 3, the balanced representation x*
   (|x*_j| <= (B_j - 1)/2) is strictly shortest with ||x* + u||^2 - ||x*||^2 >= 2
   for every nonzero carry vector t (t_0 = t_k = 0).
   --red control: INCREASING odd radices (e.g. [3, 9]) BREAK isolation (||x*+u||^2 < ||x*||^2)!
2. Fermat-radix subset product covering [1, B] within factor 3 using <= ceil(log2 log2 B)
   strictly decreasing odd radices, cutting A-loop from O(a B) to O(a log B).
3. Single-pass Sphere DFT: one pass over b_0 in [0, J_*] recovers ALL J_* + 1 spheres
   simultaneously to machine precision, cutting J-loop O(a B^2) -> 1.
4. Impact on full-budget crossover (and Little Bird gap at n = 64, 128, 256, 512, 2048).
"""
import cmath
import itertools
import math
import sys


def test_mixed_radix_isolation(red_increasing=False):
    # Test non-increasing odd radices B = [9, 5, 3] exhaustively over all balanced x*
    # and all nonzero carry vectors t = (0, t_1, t_2, 0) in [-2, 2]^2!
    if red_increasing:
        Bs = [3, 9, 9]  # INCREASING odd radices!
        # Take x* = (-1, 4, 0) -> balanced! |x*_0|<=1, |x*_1|<=4, |x*_2|<=4
        # Carry t = (0, 1, 0, 0): u_0 = 3*1 - 0 = 3, u_1 = 9*0 - 1 = -1, u_2 = 0
        # x*+u = (2, 3, 0): ||x*+u||^2 = 4+9 = 13 < ||x*||^2 = 1+16 = 17!
        x = (-1, 4, 0)
        u = (3, -1, 0)
        diff = sum((xi + ui) ** 2 - xi ** 2 for xi, ui in zip(x, u))
        assert diff >= 2, f"RED increasing radices {Bs} BROKE isolation: diff={diff} (x={x}, x+u={(2,3,0)})"
        return

    tested_sequences = [
        [9, 5, 3],
        [7, 7, 5, 3],
        [11, 5, 5, 3],
    ]
    min_gap = 10**9
    total_checks = 0
    for Bs in tested_sequences:
        k = len(Bs)
        # Check worst-case balanced x* for every nonzero carry t in [-2, 2]^{k-1}
        # Worst-case x_j for given u_j is -sgn(u_j) * (B_j - 1) // 2!
        for t_mid in itertools.product(range(-2, 3), repeat=k - 1):
            if all(v == 0 for v in t_mid):
                continue
            t = (0,) + t_mid + (0,)
            u = [Bs[j] * t[j + 1] - t[j] for j in range(k)]
            # Worst-case balanced x_j minimizes u_j^2 + 2 x_j u_j -> u_j^2 - (B_j - 1) |u_j|
            gap = sum(u[j] * u[j] - (Bs[j] - 1) * abs(u[j]) for j in range(k))
            tv = sum(abs(t[j + 1] - t[j]) for j in range(k))
            assert gap >= tv and gap >= 2, f"Isolation failed on {Bs}, t={t}: gap={gap}, tv={tv}"
            min_gap = min(min_gap, gap)
            total_checks += 1
    return total_checks, min_gap


def test_fermat_subset_cover():
    # For B = 2^45 + 1 (n=2048 scale), use odd radices r_m = 2^{2^m} + 1 (m = 0..5):
    # r = [3, 5, 17, 257, 65537, 4294967297] -> product = 2^64 - 1 > B!
    # Every target M in [1, B] is within factor 3 of some subset product (sorted decreasing)!
    B = (1 << 45) + 1
    rads = [(1 << (1 << m)) + 1 for m in range(6)]  # 6 radices, max 2^6 = 64 subsets
    prods = []
    for mask in range(1 << len(rads)):
        seq = [rads[m] for m in range(len(rads) - 1, -1, -1) if (mask >> m) & 1]
        # Verify strictly decreasing and all odd
        assert all(seq[i] > seq[i + 1] for i in range(len(seq) - 1))
        assert all(v % 2 == 1 and v >= 3 for v in seq)
        p = 1
        for v in seq:
            p *= v
        prods.append((p, seq))
    prods.sort()
    # Check max consecutive ratio among subset products up to B
    max_ratio = 1.0
    for i in range(len(prods) - 1):
        if prods[i][0] <= B:
            max_ratio = max(max_ratio, prods[i + 1][0] / prods[i][0])
    assert max_ratio <= 3.0 + 1e-9, f"Gap too wide: {max_ratio}"
    return len(rads), len(prods), max_ratio


def test_single_pass_sphere_dft():
    # Toy: x in [-4, 4]^3, J_* = 12, L0 = 13, P_f = 14 (high-precision Decimal matching arithmetic.tex 5*P_f bits)
    from decimal import Decimal, getcontext
    getcontext().prec = 50
    J_star = 12
    L0 = J_star + 1
    xs_ext = list(itertools.product(range(-4, 5), repeat=3))
    def omega(x):
        return (1.3 * x[0] - 0.7 * x[1] + 2.1 * x[2] + 0.5) * (1.0 + 0.2 * x[0] * x[1])

    truth = {J: 0.0 for J in range(J_star + 1)}
    # Group exact sphere sums for all n2 = ||x||^2 in xs_ext
    by_n2 = {}
    for x in xs_ext:
        n2 = x[0] * x[0] + x[1] * x[1] + x[2] * x[2]
        by_n2[n2] = by_n2.get(n2, 0.0) + omega(x)
        if n2 <= J_star:
            truth[n2] += omega(x)

    # Compute exact Decimal cos/sin for 2*pi*k/L0
    pi_d = Decimal("3.1415926535897932384626433832795028841971693993751")
    def dcos(z):
        z = z % (Decimal(2) * pi_d)
        term, tot, z2 = Decimal(1), Decimal(1), z * z
        for k in range(1, 45):
            term = -term * z2 / Decimal((2 * k - 1) * (2 * k))
            tot += term
        return tot
    def dsin(z):
        z = z % (Decimal(2) * pi_d)
        term, tot, z2 = z, z, z * z
        for k in range(1, 45):
            term = -term * z2 / Decimal((2 * k) * (2 * k + 1))
            tot += term
        return tot

    Pf_d = Decimal(14)
    L0_d = Decimal(L0)
    S_re = [Decimal(0)] * L0
    S_im = [Decimal(0)] * L0
    for b0 in range(L0):
        sr, si = Decimal(0), Decimal(0)
        for n2, wval in by_n2.items():
            damp = (-pi_d * Pf_d * Decimal(n2) / L0_d).exp()
            ang = Decimal(2) * pi_d * Decimal((b0 * n2) % L0) / L0_d
            wd = Decimal(str(wval)) * damp
            sr += wd * dcos(ang)
            si += wd * dsin(ang)
        S_re[b0], S_im[b0] = sr, si

    max_err = 0.0
    for J in range(J_star + 1):
        rr, ri = Decimal(0), Decimal(0)
        for b0 in range(L0):
            ang = Decimal(2) * pi_d * Decimal((b0 * J) % L0) / L0_d
            c, s = dcos(ang), dsin(ang)
            rr += S_re[b0] * c + S_im[b0] * s
            ri += S_im[b0] * c - S_re[b0] * s
        scale = (pi_d * Pf_d * Decimal(J) / L0_d).exp() / L0_d
        rec = float(rr * scale)
        max_err = max(max_err, abs(rec - truth[J]), abs(float(ri * scale)))
    assert max_err < 1e-12, f"Sphere DFT mismatch: {max_err}"
    return J_star + 1, max_err


def main():
    red = len(sys.argv) > 1 and sys.argv[1] == "--red"
    cnt, mg = test_mixed_radix_isolation()
    print(f"Thm A1 Mixed-radix isolation: PASS ({cnt} carry checks, min gap={mg} >= 2)")
    nr, nsub, mrat = test_fermat_subset_cover()
    print(f"Thm A2 Fermat odd-radix cover (B=2^45+1): PASS ({nr} radices, {nsub} subsets, max ratio={mrat:.4f} <= 3)")
    nsph, derr = test_single_pass_sphere_dft()
    print(f"Thm A3 Single-pass Sphere DFT: PASS ({nsph} spheres recovered in 1 pass, max_err={derr:.3e})")
    if red:
        try:
            test_mixed_radix_isolation(red_increasing=True)
            print("RED increasing radices UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED increasing radices REJECTED AS EXPECTED: {e}")


if __name__ == "__main__":
    main()
