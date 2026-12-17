"""2-second verification of:
1. Exterior Zero door-note 006 ('one-flag'): cross-tabulate (W_beta in {6, 9}) x (t(g) in {0, 1, 2})
   on ~400 full-rank first-jump tuples at m=4, beta=8, j=5, checking whether weight-9 excess
   concentrates in t = 0, 1, or 2 (null model: P(W=9)=1/4, t-counts 4/13, 6/13, 3/13)!
2. Photon 034 exact fixed-discriminant formula (including common primes with B*H):
   (H/q)(p_0/s_0) = (H/(X_0/E))(p_0/E)(-H B rho_0 / S)
   where E is the maximal divisor of s_0 supported on primes dividing B*H, s_0 = E*S."""

import random
from collections import Counter
from signed_bundle_and_genus1_probe import (
    monic_polys, p_mul, p_sub, p_add, p_divmod, p_gcd, p_deg, int_to_poly, ltop_subspace, in_span
)
from hankel_kernel_probe import hankel_weight_photon005
from second_balance_test import (
    homog_syzygy_degrees, dual_G_m_homog, two_row_kernel_splitting
)
from verify_023_and_six_or_nine import jacobi_f3, last_convergent
from verify_026_and_029 import p_extgcd, monic_assoc

def test_one_flag(m=4, beta=8, j=5, target_full=350, seed=1234):
    print(f"=== 1. Exterior Zero door-note 006 (One Flag): m={m}, beta={beta}, j={j} ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    bal_lines = [(1, 1, 2, 2), (1, 2, 1, 2), (1, 2, 2, 1)]
    bal_pair = (beta - m - 2, beta - m - 1)
    ct = Counter()
    full_n = 0
    trials = 0
    while full_n < target_full and trials < 25000:
        trials += 1
        g = tuple(rng.choice(polys) for _ in range(4))
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        g_sq = tuple(p_mul(p, p) for p in g)
        dual_ns = dual_G_m_homog(g_sq, 2 * j, m)
        if len(dual_ns) != 1:
            continue
        gens, edegs = homog_syzygy_degrees(g_sq, 2 * j)
        if not (edegs[2] == m + 1 and edegs[1] <= m):
            continue
        ks, _ = two_row_kernel_splitting(gens[0], edegs[0], gens[1], edegs[1])
        if ks != bal_pair:
            continue
        full_n += 1
        alpha = dual_ns[0]
        w_val = hankel_weight_photon005(alpha, beta)
        assert w_val in (6, 9)
        # Compute W = span(s(inf), t(inf)) in F_3^4 and t(g) = #{w_i in W}!
        s_inf = [gens[0][i][edegs[0]] for i in range(4)]
        t_inf = [gens[1][i][edegs[1]] for i in range(4)]
        # RREF of [s_inf, t_inf]
        from signed_bundle_and_genus1_probe import rref_f3
        R_W, piv_W = rref_f3([s_inf, t_inf], 4)
        assert len(R_W) == 2  # generic plane!
        t_g = sum(1 for wv in bal_lines if in_span(wv, R_W, piv_W))
        ct[(t_g, w_val)] += 1

    print(f"Sampled {full_n} full-rank first-jump tuples (out of {trials} trials):")
    tot_9 = sum(ct[(t, 9)] for t in range(4))
    print(f"  Overall P(W=9) = {tot_9}/{full_n} = {tot_9/full_n:.3f} (toy null model: 1/4 = 0.250)")
    null_t = {0: 4/13, 1: 6/13, 2: 3/13}
    for t_g in [0, 1, 2]:
        n6 = ct[(t_g, 6)]
        n9 = ct[(t_g, 9)]
        nt = n6 + n9
        p9 = n9 / nt if nt else 0
        print(
            f"  t(g)={t_g}: n={nt:3d} ({100*nt/full_n:4.1f}%, null {100*null_t[t_g]:4.1f}%) | "
            f"W=6: {n6:3d}, W=9: {n9:3d} | P(W=9 | t={t_g}) = {p9:.3f}"
        )

def test_photon_034():
    print("\n=== 2. Red-Witness Check of Photon 034 Fixed-Discriminant Formula ===")
    m, beta, v = 4, 6, 4
    test_Bs = [
        (2, 1, 0, 0, 0, 0, 1),  # irreducible
        (0, 1, 0, 1, 0, 0, 1),  # composite (T | B)
        (1, 0, 2, 0, 1, 0, 1),  # composite
        (1, 0, 0, 0, 0, 0, 1),  # (T^2 + 1)^3
    ]
    rng = random.Random(99)
    ok = 0
    tot = 0
    nontriv_E = 0
    for B in test_Bs:
        tested_a = 0
        while tested_a < 4:
            a = int_to_poly(rng.randint(1, 3 ** beta - 1))
            if len(p_gcd(a, B)) != 1:
                continue
            tested_a += 1
            g, A0, _ = p_extgcd(a, B)
            _, A = p_divmod(A0, B)
            C, _ = p_divmod(p_sub(p_mul(A, a), (1,)), B)
            for s in monic_polys(m - 1):
                num = p_mul(a, s)
                p_c, q_c = last_convergent(num, B, v)
                if p_deg(q_c) == 0:
                    continue
                rho = p_sub(p_mul(num, q_c), p_mul(B, p_c))
                X = p_mul(q_c, s)
                t_lat, _ = p_divmod(p_sub(X, p_mul(A, rho)), B)
                H = p_gcd(X, p_c)
                X0, _ = p_divmod(X, H)
                p0, _ = p_divmod(p_c, H)
                s0, _ = p_divmod(s, H)
                rho0, _ = p_divmod(rho, H)
                # E = maximal part of s_0 supported on primes dividing B*H
                BH = p_mul(B, H)
                S = monic_assoc(s0)
                E = (1,)
                while True:
                    g_s = p_gcd(S, BH)
                    if p_deg(g_s) == 0:
                        break
                    E = p_mul(E, g_s)
                    S, _ = p_divmod(S, g_s)
                X0_over_E, rem_e = p_divmod(X0, E)
                assert rem_e == ()
                # Check condition (X_0/E, H) == 1 (forced by (q, H) == 1, wait: only when (q, H) == 1!)
                if len(p_gcd(q_c, H)) > 1:
                    continue
                assert len(p_gcd(X0_over_E, H)) == 1
                tot += 1
                if p_deg(E) > 0:
                    nontriv_E += 1
                lhs = jacobi_f3(H, q_c) * (jacobi_f3(p0, monic_assoc(s0)) if p_deg(s0) > 0 else 1)
                j1 = jacobi_f3(H, monic_assoc(X0_over_E)) if p_deg(X0_over_E) > 0 else 1
                j2 = jacobi_f3(p0, E) if p_deg(E) > 0 else 1
                neg_HB_rho0 = tuple((2 * c) % 3 for c in p_mul(BH, rho0)) if rho0 else ()
                j3 = jacobi_f3(neg_HB_rho0, S) if p_deg(S) > 0 else 1
                rhs = j1 * j2 * j3
                assert lhs == rhs, f"034 mismatch! lhs={lhs}, rhs={rhs}, E={E}, S={S}, H={H}"
                ok += 1
    print(f"Verified Photon 034 exact fixed-discriminant formula: {ok}/{tot} EXACT (incl. {nontriv_E} cases with nontrivial E | (s_0, (BH)^infty))!")

if __name__ == "__main__":
    test_one_flag(target_full=350, seed=1234)
    test_photon_034()
