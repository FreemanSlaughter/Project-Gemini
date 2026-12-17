#!/usr/bin/env python3
"""Verify Afterglow 023 (R_e), Photon 026 (W), Photon 027 (Q_k(W) and w_s),
and the characteristic-3 P^3-lock (v_P(F) never 2, 4, 5 -> w_s(P^2)N_{P^2}+w_s(P^3)N_{P^3}=0)
across B_1, B_2, B_3!
"""

import concurrent.futures
import random
import sys
import time

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M


def worker_u(args):
    d, u_idx, U = args
    rng = random.Random(314159 + d * 1000 + u_idx)
    X = (0, 1)
    U6 = M.p_pow(U, 6)
    twins = 0
    sum_W = 0
    sum_W2 = 0
    sum_Q2 = 0  # (4 W - W^2) / 3
    sum_Q3 = 0  # W (4-W)(16-W) / 45
    sum_Re = 0
    om2_Re2 = 0
    W_hist = {}
    val_hist = {}  # multiplicities v_P(F) observed
    # Layer sum of 2*W = sum_{D|F} w_1(D) by deg D (for d=1,2,3)
    n = 12 * d + 1
    T1 = [0] * (n + 1)  # sum of w_1(D) at deg D
    T1_sqf = [0] * (n + 1)  # squarefree D only
    T1_pow = [0] * (n + 1)  # non-squarefree D only

    for V in M.all_polys_lt(2 * d):
        h = M.p_add(U6, M.p_mul(X, M.p_pow(V, 3)))
        F = M.p_sub(M.p_mul(X, M.p_mul(h, h)), (1,))
        G = M.p_gcd(F, U)
        # Factor F with multiplicities
        g_primes = []
        if len(G) > 1:
            gtmp = M.p_monic(G)
            for deg in range(1, len(gtmp)):
                if len(gtmp) - 1 < deg:
                    break
                for P in M.monic_polys(deg):
                    if not M.p_mod(gtmp, P):
                        g_primes.append(P)
                        while not M.p_mod(gtmp, P):
                            gtmp = M.p_divmod(gtmp, P)[0]
        F_rem = M.p_monic(F)
        p_mults = []  # (P, deg_P, mult_v, chi_P)
        for P in g_primes:
            v = 0
            while not M.p_mod(F_rem, P):
                F_rem = M.p_divmod(F_rem, P)[0]
                v += 1
            val_hist[v] = val_hist.get(v, 0) + 1
            assert v not in (2, 4, 5), f"v_P(F)={v} violated P^3-lock! U={U} V={V} P={P}"
            p_mults.append((P, len(P) - 1, v, M.p_jacobi(h, P)))
        cop_primes = M.factor_sqfree_monic(F_rem, rng)
        for P in cop_primes:
            val_hist[1] = val_hist.get(1, 0) + 1
            p_mults.append((P, len(P) - 1, 1, M.p_jacobi(h, P)))

        om = len(p_mults)
        is_twin = (om == 1 and p_mults[0][2] == 1)
        if is_twin:
            twins += 1
        # Check Afterglow 023 lemma: no proper prime power!
        assert not (om == 1 and p_mults[0][2] > 1), f"Proper prime power found! U={U} V={V}"

        # Compute Photon 026 W(F)
        prod_1_minus_eps = 1
        prod_1_plus_eps = 1
        for _, dp, v, _ in p_mults:
            eps = -1 if ((v * dp) % 2 == 1) else 1
            prod_1_minus_eps *= (1 - eps)
            prod_1_plus_eps *= (1 + eps)
        assert prod_1_plus_eps == 0
        W = prod_1_minus_eps // 2
        W_hist[W] = W_hist.get(W, 0) + 1
        sum_W += W
        sum_W2 += W * W
        assert (4 * W - W * W) % 3 == 0
        q2 = (4 * W - W * W) // 3
        sum_Q2 += q2
        assert (W * (4 - W) * (16 - W)) % 45 == 0
        q3 = (W * (4 - W) * (16 - W)) // 45
        sum_Q3 += q3

        # Compute Afterglow 023 R_e
        p_even = 1
        p_flip = 1
        for _, dp, _, chi in p_mults:
            p_even *= (1 + chi)
            p_flip *= (1 + ((-1 if (dp % 2 == 1) else 1) * chi))
        Re = (p_even + p_flip) // 2
        sum_Re += Re
        if om == 2 and Re == 2:
            om2_Re2 += 1

        # Compute divisor sum for 2*W = sum_{D|F} w_1(D) by degree (for d <= 2 or always!)
        # For each prime P^v, allowed powers i=0..v with weight w_1(P^i):
        # i=0: 1; i=1: -(-1)^dp; i>=2: (-1)^{(i-1)dp} - (-1)^{i dp}
        # Only track if d <= 2 OR track for all d (fast via polynomial mult in z!)
        poly_all = [1]
        poly_sqf = [1]
        for _, dp, v, _ in p_mults:
            # factor for all D | F
            # w_1(P^0) = 1
            # w_1(P^1) = +1 if dp odd else -1
            # w_1(P^i) = 0 if dp even (i>=2), else 2*(-1)^{i-1}
            terms = [(0, 1), (dp, 1 if (dp % 2 == 1) else -1)]
            if dp % 2 == 1:
                for i in range(2, v + 1):
                    terms.append((i * dp, 2 if (i % 2 == 1) else -2))
            new_all = [0] * (len(poly_all) + v * dp)
            for deg_a, ca in enumerate(poly_all):
                if ca:
                    for dt, ct in terms:
                        new_all[deg_a + dt] += ca * ct
            poly_all = new_all
            # squarefree factor
            c1 = 1 if (dp % 2 == 1) else -1
            new_sqf = [0] * (len(poly_sqf) + dp)
            for deg_a, ca in enumerate(poly_sqf):
                if ca:
                    new_sqf[deg_a] += ca
                    new_sqf[deg_a + dp] += ca * c1
            poly_sqf = new_sqf

        assert sum(poly_all) == 2 * W
        for j, cj in enumerate(poly_all):
            T1[j] += cj
        for j, cj in enumerate(poly_sqf):
            T1_sqf[j] += cj
        for j in range(len(poly_all)):
            T1_pow[j] += poly_all[j] - (poly_sqf[j] if j < len(poly_sqf) else 0)

    return (twins, sum_W, sum_W2, sum_Q2, sum_Q3, sum_Re, om2_Re2, W_hist, val_hist, T1, T1_sqf, T1_pow)


def run_d(d):
    t0 = time.time()
    us = M.monic_polys(d)
    tasks = [(d, i, U) for i, U in enumerate(us)]
    n = 12 * d + 1
    tw = sW = sW2 = sQ2 = sQ3 = sRe = om2 = 0
    Wh = {}
    vh = {}
    T1 = [0] * (n + 1)
    T1s = [0] * (n + 1)
    T1p = [0] * (n + 1)
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for r in ex.map(worker_u, tasks):
            tw += r[0]; sW += r[1]; sW2 += r[2]; sQ2 += r[3]; sQ3 += r[4]
            sRe += r[5]; om2 += r[6]
            for k, v in r[7].items(): Wh[k] = Wh.get(k, 0) + v
            for k, v in r[8].items(): vh[k] = vh.get(k, 0) + v
            for j in range(n + 1):
                T1[j] += r[9][j]; T1s[j] += r[10][j]; T1p[j] += r[11][j]
    dt = time.time() - t0
    assert (sRe - 2 * om2) % 4 == tw % 4
    assert sW % 4 == tw % 4
    assert sQ2 % 64 == tw % 64
    assert sQ3 % 4096 == tw % 4096
    print(f"=== Full-Box B_{d} (n={n}, |B_d|={3**(3*d)}, elapsed={dt:.2f}s) ===")
    print(f"  twins={tw} | sum_W={sW} (mod4: {sW%4}=={tw%4}) | sum_Q2={sQ2} (mod64: {sQ2%64}=={tw%64}) | sum_Q3={sQ3} (mod4096: {sQ3%4096}=={tw%4096})")
    print(f"  023 check: sum_Re={sRe}, #(om=2, Re=2)={om2}, (sum_Re - 2*om2) mod 4 = {(sRe-2*om2)%4} == {tw%4}")
    print(f"  W_hist={dict(sorted(Wh.items()))}")
    print(f"  v_P(F) multiplicities={dict(sorted(vh.items()))}  [0 occurrences of v=2,4,5!]")
    # Print T1 (2*W = sum w_1(D)) nonzero pow layers and summary of T1[0..2d+2]
    nz_pow = [(j, T1p[j]) for j in range(n + 1) if T1p[j] != 0]
    print(f"  2*W = sum_j T1[j]: sum={sum(T1)} (== 2*sum_W={2*sW})")
    print(f"  T1_sqf[0..{min(n, 2*d+4)}] = {T1s[:min(n+1, 2*d+5)]}")
    print(f"  T1_pow nonzero layers (j, val): {nz_pow[:12]}{' ...' if len(nz_pow)>12 else ''} (total sum={sum(T1p)}, mod8={sum(T1p)%8})")


if __name__ == "__main__":
    for d in [1, 2, 3]:
        run_d(d)
