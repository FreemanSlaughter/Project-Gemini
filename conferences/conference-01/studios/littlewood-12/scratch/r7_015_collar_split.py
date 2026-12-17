#!/usr/bin/env python3
"""Exact split of B_1, B_2, B_3 sum r(f) by Afterglow 015 ranges:
  - E = 1 (all deg D <= 6d, including non-sqfree (U,V))
  - E != 1, deg M <= 6d (split into omega(E)=1 vs omega(E)>=2; 015 predicts 0 mod 2 and 0 mod 4 for omega(E)>=2!)
  - E != 1, 6d < deg M <= 7d (the collar range!)
Also computes the exact squarefree / non-squarefree breakdown and checks if 015 holds pointwise per (U,V).
"""

import concurrent.futures
import random
import sys
import time

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M


def worker_u(args):
    d, u_idx, U = args
    rng = random.Random(991000 + d * 1000 + u_idx)
    X = (0, 1)
    half = 6 * d
    U6 = M.p_pow(U, 6)

    # Buckets:
    # e1_sqfree, e1_nonsqfree,
    # e_gt1_le6d_om1, e_gt1_le6d_omge2,
    # e_gt1_collar_om1, e_gt1_collar_omge2,
    # plus exact counts of non-sqfree pairs
    e1_sq = 0
    e1_nsq = 0
    le6d_om1 = 0
    le6d_omge2 = 0
    col_om1 = 0
    col_omge2 = 0
    nsq_cnt = 0
    # Also track (h/rad(F)) on non-sqfree pairs!
    nsq_r_mod4 = {}

    for V in M.all_polys_lt(2 * d):
        h = M.p_add(U6, M.p_mul(X, M.p_pow(V, 3)))
        F = M.p_sub(M.p_mul(X, M.p_mul(h, h)), (1,))
        G = M.p_gcd(F, U)
        if len(G) == 1:
            # Squarefree! Only E = 1 divides (F, U)
            facs = M.factor_sqfree_monic(F, rng)
            prod_1s = 1
            for P in facs:
                prod_1s *= (1 + M.p_jacobi(h, P))
            e1_sq += prod_1s // 2
            continue

        nsq_cnt += 1
        # Compute rad(F): in char 3, F' = h * U^6 and gcd(F, h) = 1, so repeated primes of F are EXACTLY primes of G = gcd(F, U)!
        # Divide out all powers of primes in G? Better: rad(F) = F / gcd(F, F') where F' = h * U^6, wait:
        # Actually if P^k || F with 3 | k, P^3 | F' too! Let's compute exact polynomial derivative of F over F_3[X]
        # and iteratively strip factors, or just compute rad(F) cleanly:
        # Since F = X h^2 - 1 and h = U^6 + X V^3, F is NOT a cube (const term -1, deg 12d+1 = 1 mod 3).
        # Repeatedly factor out gcd(F, F') and cube roots if any!
        # Simplest exact rad(F): find all prime factors of F!
        # Wait: every repeated factor of F divides gcd(F, U^6) since f'(T) = U(T^2)^6!
        # Verify by dividing out primes of G:
        G_rad = M.p_monic(G)
        # Factor G_rad (tiny deg <= d <= 3!)
        # First make G_rad squarefree: since deg G <= 3, easy
        g_primes = []
        gtmp = G_rad
        for deg in range(1, len(gtmp)):
            if len(gtmp) - 1 < deg:
                break
            for P in M.monic_polys(deg):
                if not M.p_mod(gtmp, P):
                    g_primes.append(P)
                    while not M.p_mod(gtmp, P):
                        gtmp = M.p_divmod(gtmp, P)[0]
        # Strip all powers of g_primes from F to get F_cop (which MUST be squarefree!)
        F_cop = M.p_monic(F)
        for P in g_primes:
            while not M.p_mod(F_cop, P):
                F_cop = M.p_divmod(F_cop, P)[0]
        # Check F_cop is squarefree (verify gcd(F_cop, F_cop') == 1)
        # Derivative of F_cop over F_3
        dF = M.p_trim([(i * F_cop[i]) % 3 for i in range(1, len(F_cop))])
        assert len(M.p_gcd(F_cop, dF)) == 1, f"F_cop not squarefree! U={U} V={V}"

        cop_primes = M.factor_sqfree_monic(F_cop, rng)
        all_primes = g_primes + cop_primes
        # Signs (h / P)
        g_info = [(P, len(P) - 1, M.p_jacobi(h, P)) for P in g_primes]
        c_info = [(P, len(P) - 1, M.p_jacobi(h, P)) for P in cop_primes]

        # Enumerate all squarefree D | rad(F) with deg D <= 6d
        # Store as (deg_D, sign_D, mask_of_g_primes_in_D)
        divs = [(0, 1, 0)]
        for idx, (_, dp, sp) in enumerate(g_info):
            bit = 1 << idx
            new_d = []
            for dd, sd, msk in divs:
                if dd + dp <= half:
                    new_d.append((dd + dp, sd * sp, msk | bit))
            divs.extend(new_d)
        for _, dp, sp in c_info:
            new_d = []
            for dd, sd, msk in divs:
                if dd + dp <= half:
                    new_d.append((dd + dp, sd * sp, msk))
            divs.extend(new_d)

        # Now enumerate all E | G_rad (bitmask e_mask over g_info)
        ng = len(g_info)
        g_degs = [dp for _, dp, _ in g_info]
        # Precompute E=1 sum
        r_e1 = sum(sd for _, sd, _ in divs)
        e1_nsq += r_e1
        nsq_r_mod4[r_e1 % 4] = nsq_r_mod4.get(r_e1 % 4, 0) + 1

        # For each E != 1 (e_mask from 1 to (1<<ng)-1):
        # deg[D, E] = deg D + sum_{i in E \ D} g_degs[i]
        for em in range(1, 1 << ng):
            om_e = bin(em).count("1")
            mu_e = -1 if (om_e % 2 == 1) else 1
            s_le = 0
            s_col = 0
            for dd, sd, d_msk in divs:
                extra = em & (~d_msk)
                deg_m = dd
                if extra:
                    for i in range(ng):
                        if extra & (1 << i):
                            deg_m += g_degs[i]
                if deg_m <= half:
                    s_le += sd
                else:
                    s_col += sd
            if om_e == 1:
                le6d_om1 += mu_e * s_le
                col_om1 += mu_e * s_col
            else:
                le6d_omge2 += mu_e * s_le
                col_omge2 += mu_e * s_col

    return (e1_sq, e1_nsq, le6d_om1, le6d_omge2, col_om1, col_omge2, nsq_cnt, nsq_r_mod4)


def run_d(d):
    t0 = time.time()
    us = M.monic_polys(d)
    tasks = [(d, i, U) for i, U in enumerate(us)]
    e1_sq = e1_nsq = le1 = le2 = col1 = col2 = nsq = 0
    nsq_hist = {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for r in ex.map(worker_u, tasks):
            e1_sq += r[0]
            e1_nsq += r[1]
            le1 += r[2]
            le2 += r[3]
            col1 += r[4]
            col2 += r[5]
            nsq += r[6]
            for k, v in r[7].items():
                nsq_hist[k] = nsq_hist.get(k, 0) + v
    dt = time.time() - t0
    e1_tot = e1_sq + e1_nsq
    tot = e1_tot + le1 + le2 + col1 + col2
    assert tot == e1_sq, f"Cancellation check failed: {tot} != {e1_sq}"
    print(f"=== Afterglow 015 Split on B_{d} (n={12*d+1}, elapsed={dt:.2f}s) ===")
    print(f"  Actual sqfree sum r(f)      = {e1_sq:6d} (mod2={e1_sq%2}, mod4={e1_sq%4})")
    print(f"  E = 1 total (all B_d)       = {e1_tot:6d} (mod2={e1_tot%2}, mod4={e1_tot%4})  [non-sqfree part = {e1_nsq} (mod4={e1_nsq%4})]")
    print(f"  E != 1, deg M <= 6d, om=1   = {le1:6d} (mod2={le1%2}, mod4={le1%4})  [015 predicts 0 mod 2]")
    print(f"  E != 1, deg M <= 6d, om>=2  = {le2:6d} (mod2={le2%2}, mod4={le2%4})  [015 predicts 0 mod 4]")
    print(f"  E != 1, 6d<deg M<=7d, om=1  = {col1:6d} (mod2={col1%2}, mod4={col1%4})")
    print(f"  E != 1, 6d<deg M<=7d, om>=2 = {col2:6d} (mod2={col2%2}, mod4={col2%4})")
    col_tot = col1 + col2
    print(f"  COLLAR TOTAL (6d<deg M<=7d) = {col_tot:6d} (mod2={col_tot%2}, mod4={col_tot%4})")
    print(f"  Check mod 2: E=1 ({e1_tot%2}) + collar ({col_tot%2}) = {(e1_tot+col_tot)%2} == sqfree ({e1_sq%2})")
    print(f"  Check mod 4: E=1 ({e1_tot%4}) + le_om1 ({le1%4}) + collar ({col_tot%4}) = {(e1_tot+le1+col_tot)%4} == sqfree ({e1_sq%4})")
    print(f"  non-sqfree pairs={nsq}, their R_(<=6d) mod 4 hist={dict(sorted(nsq_hist.items()))}")


if __name__ == "__main__":
    for d in [1, 2, 3]:
        run_d(d)
