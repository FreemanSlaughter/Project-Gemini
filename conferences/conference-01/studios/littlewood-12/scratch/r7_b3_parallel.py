#!/usr/bin/env python3
"""Parallel B_3 (d=3, n=37, 19,683 pairs) exact norm-representation census."""

import concurrent.futures
import random
import sys
import time

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M


def worker_u(args):
    d, u_idx, U = args
    rng = random.Random(777000 + d * 1000 + u_idx)
    X = (0, 1)
    n = 12 * d + 1
    half = 6 * d
    S_all = [0] * (half + 1)
    S_odd = [0] * (half + 1)
    S_even = [0] * (half + 1)
    sqfree = 0
    twins = 0
    r_sum = 0
    r_hist = {}
    omega_hist = {}
    # Also track per-D sums for j <= d + 2 (tiny memory)
    small_D = {}

    U6 = M.p_pow(U, 6)
    for V in M.all_polys_lt(2 * d):
        h = M.p_add(U6, M.p_mul(X, M.p_pow(V, 3)))
        F = M.p_sub(M.p_mul(X, M.p_mul(h, h)), (1,))
        if len(M.p_gcd(F, U)) > 1:
            continue
        sqfree += 1
        facs = M.factor_sqfree_monic(F, rng)
        om = len(facs)
        assert om % 2 == 1
        omega_hist[om] = omega_hist.get(om, 0) + 1
        if om == 1:
            twins += 1
        p_info = [(P, len(P) - 1, M.p_jacobi(h, P)) for P in facs]
        prod_1s = 1
        for _, _, s in p_info:
            prod_1s *= (1 + s)
        r_val = prod_1s // 2
        r_sum += r_val
        r_hist[r_val] = r_hist.get(r_val, 0) + 1
        if om == 1:
            assert r_val == 1
        else:
            assert r_val % 4 == 0

        divs = [((1,), 0, 1, False)]
        for P, dp, sp in p_info:
            is_odd = (dp % 2 == 1)
            new_divs = []
            for D_poly, deg_d, s_d, ho in divs:
                nd = deg_d + dp
                if nd <= half:
                    new_divs.append((M.p_mul(D_poly, P) if nd <= d + 2 else (), nd, s_d * sp, ho or is_odd))
            divs.extend(new_divs)
        r_check = 0
        for D_poly, deg_d, s_d, ho in divs:
            S_all[deg_d] += s_d
            if ho:
                S_odd[deg_d] += s_d
            else:
                S_even[deg_d] += s_d
            r_check += s_d
            if 1 <= deg_d <= d + 2:
                ent = small_D.get(D_poly)
                if ent is None:
                    small_D[D_poly] = [s_d, ho, deg_d]
                else:
                    ent[0] += s_d
        assert r_check == r_val

    return (U, sqfree, twins, r_sum, r_hist, omega_hist, S_all, S_odd, S_even, small_D)


def main():
    d = 3
    t0 = time.time()
    us = M.monic_polys(d)
    tasks = [(d, i, U) for i, U in enumerate(us)]
    n = 12 * d + 1
    half = 6 * d
    S_all = [0] * (half + 1)
    S_odd = [0] * (half + 1)
    S_even = [0] * (half + 1)
    sqfree = twins = r_sum = 0
    r_hist = {}
    omega_hist = {}
    small_D = {}
    u_twins_mod4 = {}

    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for res in ex.map(worker_u, tasks):
            U, sq, tw, rs, rh, oh, sa, so, se, sd = res
            sqfree += sq
            twins += tw
            r_sum += rs
            u_twins_mod4[U] = (tw, rs)
            for k, v in rh.items():
                r_hist[k] = r_hist.get(k, 0) + v
            for k, v in oh.items():
                omega_hist[k] = omega_hist.get(k, 0) + v
            for j in range(half + 1):
                S_all[j] += sa[j]
                S_odd[j] += so[j]
                S_even[j] += se[j]
            for Dp, (val, ho, deg_d) in sd.items():
                ent = small_D.get(Dp)
                if ent is None:
                    small_D[Dp] = [val, ho, deg_d]
                else:
                    ent[0] += val

    dt = time.time() - t0
    print(f"=== B_{d} (n={n}, |B_d|={3**(3*d)}, elapsed={dt:.2f}s, 8 workers) ===")
    print(f"  sqfree={sqfree} (mod4={sqfree%4}), twins={twins} (mod2={twins%2}, mod4={twins%4}, mod16={twins%16})")
    print(f"  sum r(f)={r_sum} (mod2={r_sum%2}, mod4={r_sum%4}, mod16={r_sum%16})")
    print(f"  omega_hist={dict(sorted(omega_hist.items()))}")
    print(f"  r_hist={dict(sorted(r_hist.items()))}")
    bad_odd = sum(1 for _, (v, ho, dd) in small_D.items() if dd <= d and ho and v != 0)
    bad_even = sum(1 for _, (v, ho, dd) in small_D.items() if dd <= d and (not ho) and v % 4 != 0)
    print(f"  Check 001/002 (1<=j<=d): odd-prime D nonzero={bad_odd}, even-only D !=0 mod4={bad_even}")
    print("  Layer table (j = 0 .. 6d):")
    print("    j |    S_j (mod4) |  S_odd (mod4) | S_even (mod4)")
    for j in range(half + 1):
        print(f"   {j:2d} | {S_all[j]:7d} ({S_all[j]%4})  | {S_odd[j]:7d} ({S_odd[j]%4})  | {S_even[j]:7d} ({S_even[j]%4})")
    print(f"  Check sum S_j = {sum(S_all)} == r_sum = {r_sum}")
    for j in [d + 1, d + 2]:
        nz = [(Dp, v, ho) for Dp, (v, ho, dd) in sorted(small_D.items()) if dd == j and v != 0]
        nz_m4 = [(Dp, v, ho) for Dp, v, ho in nz if v % 4 != 0]
        print(f"  j={j}: nonzero D count={len(nz)}, !=0 mod4 count={len(nz_m4)} (odd={sum(1 for _,_,h in nz_m4 if h)}, even={sum(1 for _,_,h in nz_m4 if not h)})")
        if len(nz_m4) <= 15:
            print(f"    detail !=0 mod4: {nz_m4}")


if __name__ == "__main__":
    main()
