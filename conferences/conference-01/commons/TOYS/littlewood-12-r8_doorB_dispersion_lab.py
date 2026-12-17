#!/usr/bin/env python3
"""Round 8 Island 1 Door B Lab:
1. Signed vs. Absolute dispersion on B_2 (d=2) and B_3 (d=3), all D vs. smooth D.
2. Exact bucket collision excess u = log_3(sum n_z^2 / sum n_z) for z = t_D / D
   (r fractional digits) across split squarefree D of deg r = 2..7, split by
   prime D vs. smooth D vs. all D!
"""

import concurrent.futures
import math
import random
import sys
import time

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M


def p_extgcd(a, b):
    or_, r = a, b
    os, s = (1,), ()
    while r:
        q, rem = M.p_divmod(or_, r)
        or_, r = r, rem
        os, s = s, M.p_sub(os, M.p_mul(q, s))
    inv = or_[-1]
    return tuple((c * inv) % 3 for c in or_), tuple((c * inv) % 3 for c in os)


def p_invmod(a, m):
    g, s = p_extgcd(a, m)
    assert g == (1,)
    return M.p_mod(s, m)


def t_prefix(t_poly, D_poly, r):
    """First r fractional digits [X^{-1}, ..., X^{-r}] of t_poly / D_poly in F_3((X^{-1})).
    D_poly is monic of degree r, deg(t_poly) < r.
    """
    # Compute t_poly * X^r // D_poly -> polynomial of deg < r!
    shifted = (0,) * r + t_poly
    q, _ = M.p_divmod(shifted, D_poly)
    # Pad to length r so all tuples have exact length r
    return q + (0,) * (r - len(q))


def check_buckets(max_r=7):
    t0 = time.time()
    X = (0, 1)
    irreds = []
    split_primes = []
    t_prime = {}
    for deg in range(1, max_r + 1):
        for p in M.monic_polys(deg):
            if all(M.p_mod(p, q) for q in irreds if len(q) - 1 <= deg // 2):
                irreds.append(p)
                if p != X and M.p_jacobi(X, p) == 1:
                    split_primes.append(p)
                    invX = p_invmod(X, p)
                    neg_invX = tuple(((-c) % 3) for c in invX)
                    t_P = M.p_powmod(neg_invX, 3 ** (deg - 1), p)
                    t_prime[p] = t_P

    # Generate all split squarefree D of degree <= max_r with their t_D via CRT
    # Store as list of (D, deg_D, t_D, max_p_deg, omega)
    by_deg = {r: [] for r in range(1, max_r + 1)}
    sqf = [((1,), 0, (), 0, 0)]
    for P in split_primes:
        dp = len(P) - 1
        tP = t_prime[P]
        new_items = []
        for D, dD, tD, mp, om in sqf:
            nd = dD + dp
            if nd <= max_r:
                nD = M.p_mul(D, P)
                if dD == 0:
                    nt = tP
                else:
                    # CRT combine tD mod D and tP mod P:
                    # t = tD + D * ((tP - tD) * D^{-1} mod P)
                    invD = p_invmod(D, P)
                    diff = M.p_sub(tP, M.p_mod(tD, P))
                    k = M.p_mod(M.p_mul(diff, invD), P)
                    nt = M.p_add(tD, M.p_mul(D, k))
                item = (nD, nd, nt, dp if dp > mp else mp, om + 1)
                new_items.append(item)
                by_deg[nd].append(item)
        sqf.extend(new_items)

    print(f"=== Bucket Collision Excess of z = t_D / D (r fractional digits, elapsed={time.time()-t0:.2f}s) ===")
    print("  r | All split D: N, sum n_z^2, u=log3(M2/N), max_nz | Primes only: N, sum n_z^2, u, max_nz | Smooth(<=2): N, M2, u")
    for r in range(2, max_r + 1):
        items = by_deg[r]
        def stats(sub):
            if not sub:
                return 0, 0, 0.0, 0
            cnt = {}
            for D, dD, tD, mp, om in sub:
                pref = t_prefix(tD, D, r)
                cnt[pref] = cnt.get(pref, 0) + 1
            N = len(sub)
            M2 = sum(v * v for v in cnt.values())
            mx = max(cnt.values())
            u = math.log(M2 / N, 3) if N > 0 else 0.0
            return N, M2, u, mx

        aN, aM2, aU, aMx = stats(items)
        pN, pM2, pU, pMx = stats([x for x in items if x[4] == 1])
        sN, sM2, sU, sMx = stats([x for x in items if x[3] <= 2])
        print(f"  {r} | N={aN:4d} M2={aM2:5d} u={aU:6.3f} max={aMx:2d} | N={pN:3d} M2={pM2:4d} u={pU:6.3f} max={pMx:2d} | N={sN:2d} M2={sM2:2d} u={sU:5.3f}")
    return by_deg


def worker_hits(args):
    d, idx, U, max_r = args
    rng = random.Random(777888 + d * 100 + idx)
    X = (0, 1)
    U6 = M.p_pow(U, 6)
    hits_raw = {}  # D -> count on full B_d
    hits_sqf = {}  # D -> count on sqfree B_d
    for V in M.all_polys_lt(2 * d):
        h = M.p_add(U6, M.p_mul(X, M.p_pow(V, 3)))
        F = M.p_sub(M.p_mul(X, M.p_mul(h, h)), (1,))
        is_sqf = (len(M.p_gcd(F, U)) == 1)
        # Get rad(F) primes
        F_rem = M.p_monic(F)
        primes = []
        if not is_sqf:
            G = M.p_monic(M.p_gcd(F, U))
            gtmp = G
            for deg in range(1, len(gtmp)):
                if len(gtmp) - 1 < deg:
                    break
                for P in M.monic_polys(deg):
                    if not M.p_mod(gtmp, P):
                        primes.append(P)
                        while not M.p_mod(gtmp, P):
                            gtmp = M.p_divmod(gtmp, P)[0]
            for P in primes:
                while not M.p_mod(F_rem, P):
                    F_rem = M.p_divmod(F_rem, P)[0]
        primes.extend(M.factor_sqfree_monic(F_rem, rng))
        # Enumerate squarefree divisors of degree <= max_r
        divs = [((1,), 0)]
        for P in primes:
            dp = len(P) - 1
            if dp > max_r:
                continue
            new_d = []
            for Dp, dd in divs:
                if dd + dp <= max_r:
                    new_d.append((M.p_mul(Dp, P), dd + dp))
            divs.extend(new_d)
        for Dp, dd in divs:
            if dd >= 1:
                hits_raw[Dp] = hits_raw.get(Dp, 0) + 1
                if is_sqf:
                    hits_sqf[Dp] = hits_sqf.get(Dp, 0) + 1
    return hits_raw, hits_sqf


def check_dispersion(d, by_deg, max_r):
    t0 = time.time()
    us = M.monic_polys(d)
    hits_raw = {}
    hits_sqf = {}
    with concurrent.futures.ProcessPoolExecutor(max_workers=8) as ex:
        for hr, hs in ex.map(worker_hits, [(d, i, U, max_r) for i, U in enumerate(us)]):
            for k, v in hr.items():
                hits_raw[k] = hits_raw.get(k, 0) + v
            for k, v in hs.items():
                hits_sqf[k] = hits_sqf.get(k, 0) + v
    box = 3 ** (3 * d)
    print(f"\n=== Door B1/B2 Dispersion on B_{d} (|B_d|={box}, 2d={2*d}, 5d/2={2.5*d:.1f}, 13d/5={2.6*d:.1f}, {time.time()-t0:.2f}s) ===")
    print("  r | All D: L1_raw/box | |Signed_raw|/box | ratio | Smooth(<=2): L1_raw/box | Primes: L1_raw/box, |Sgn|/box")
    for r in range(1, max_r + 1):
        items = by_deg[r]
        l1_all = sgn_all = 0.0
        l1_sm = sgn_sm = 0.0
        l1_pr = sgn_pr = 0.0
        for D, dD, _, mp, om in items:
            cD = 2 ** om
            mean = cD * (3.0 ** (3 * d - r))
            err = hits_raw.get(D, 0) - mean
            mu = -1.0 if (om % 2 == 1) else 1.0
            l1_all += abs(err)
            sgn_all += mu * err
            if mp <= 2:
                l1_sm += abs(err)
                sgn_sm += mu * err
            if om == 1:
                l1_pr += abs(err)
                sgn_pr += mu * err
        rat = abs(sgn_all) / l1_all if l1_all > 1e-9 else 0.0
        print(f"  {r} |    {l1_all/box:8.5f}     |     {abs(sgn_all)/box:8.5f}     | {rat:5.3f} |       {l1_sm/box:8.5f}       | {l1_pr/box:8.5f}, {abs(sgn_pr)/box:8.5f}")


if __name__ == "__main__":
    by_deg = check_buckets(7)
    check_dispersion(2, by_deg, 7)
    check_dispersion(3, by_deg, 7)
