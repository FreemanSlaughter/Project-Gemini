"""Red-witness test of Exterior Zero's 'second balance' prediction (Round 5 door-note 001):
At m = 4, beta = 8, j = 5 (N_digits = 2j + m = 14, binary form deg N = 13 = 2*beta - 3):
For primitive homogeneous g of deg j with e_3 = m + 1 = 5, e_2 <= 4 (so e_1 + e_2 = 5):
1. Compute the unique (up to +-1) dual vector alpha in G_m(g) subset F_3^{14} (dim = 1).
2. Check whether the 7 x 8 rectangular Hankel matrix K(alpha) has full rank 7
   (equivalently, no nonzero apolar homogeneous form h of degree <= beta - 2 = 6).
3. Compute the exact homogeneous kernel splitting (k_1, k_2) of the two short rows (s, t)
   (with k_1 <= k_2, k_1 + k_2 = e_1 + e_2 = 5, where balanced = (2, 3)).
4. Cross-tabulate (full Hankel rank) vs (splitting (k_1, k_2))!"""

import random
from collections import Counter
from signed_bundle_and_genus1_probe import (
    monic_polys, p_mul, p_gcd, reduced_syzygy_basis, rref_f3, nullspace_f3
)
from hankel_kernel_probe import rank_f3

def homog_vec(p, deg_D):
    """Return tuple of length deg_D + 1 representing homogeneous form of degree deg_D:
    coeff of T^k S^{deg_D - k} at index k."""
    assert len(p) - 1 <= deg_D
    return tuple(p[k] if k < len(p) else 0 for k in range(deg_D + 1))

def homog_ker_basis_two_rows(s, ds, t, dt, d_Z):
    """Find basis of homogeneous columns Z = (Z_0, ..., Z_3) in S_{d_Z}^4
    with s . Z = 0 (deg ds + d_Z) and t . Z = 0 (deg dt + d_Z)."""
    sh = [homog_vec(s[i], ds) for i in range(4)]
    th = [homog_vec(t[i], dt) for i in range(4)]
    ncols = 4 * (d_Z + 1)
    rows = []
    # s . Z = 0: degree ds + d_Z -> ds + d_Z + 1 equations
    for deg_out in range(ds + d_Z + 1):
        row = [0] * ncols
        for i in range(4):
            for k in range(d_Z + 1):
                ks = deg_out - k
                if 0 <= ks <= ds and sh[i][ks]:
                    row[i * (d_Z + 1) + k] = sh[i][ks]
        rows.append(row)
    # t . Z = 0: degree dt + d_Z -> dt + d_Z + 1 equations
    for deg_out in range(dt + d_Z + 1):
        row = [0] * ncols
        for i in range(4):
            for k in range(d_Z + 1):
                kt = deg_out - k
                if 0 <= kt <= dt and th[i][kt]:
                    row[i * (d_Z + 1) + k] = th[i][kt]
        rows.append(row)
    return nullspace_f3(rows, ncols)

def two_row_kernel_splitting(s, ds, t, dt):
    """Find minimal splitting degrees (k_1, k_2) of homogeneous ker(s, t) over F_3[S, T].
    Note: for homogeneous forms of degrees ds, dt, dim_F3 ker(d) grows by
    sum_i max(0, d - k_i + 1) as d increases! We can read (k_1, k_2) directly from the Hilbert function!"""
    dims = []
    for d in range(ds + dt + 2):
        dims.append(len(homog_ker_basis_two_rows(s, ds, t, dt, d)))
    # First difference delta[d] = dims[d] - dims[d-1] counts #generators with k_i <= d
    # Second difference delta2[d] = delta[d] - delta[d-1] counts #generators of exact degree d!
    ks = []
    prev_d = 0
    prev_diff = 0
    for d, val in enumerate(dims):
        diff = val - prev_d
        mult = diff - prev_diff
        for _ in range(mult):
            ks.append(d)
        prev_d = val
        prev_diff = diff
        if len(ks) == 2:
            break
    return tuple(ks), dims

def homog_syzygy_degrees(g_sq, deg_g2):
    """Compute exact homogeneous syzygy degrees (e_1, e_2, e_3) and generators (s, t, u)
    of the 4 binary forms g_i^2 of homogeneous degree deg_g2 (so sum e_i = deg_g2 when primitive)."""
    gh = [homog_vec(g_sq[i], deg_g2) for i in range(4)]
    # Read e_1, e_2, e_3 from Hilbert function AND extract minimal homogeneous generators!
    gens = []
    gen_degs = []
    d = 0
    while len(gens) < 3:
        # Solve sum_i s_i g_i^2 = 0 for s_i in S_d
        ncols = 4 * (d + 1)
        rows = []
        for deg_out in range(deg_g2 + d + 1):
            row = [0] * ncols
            for i in range(4):
                for k in range(d + 1):
                    kg = deg_out - k
                    if 0 <= kg <= deg_g2 and gh[i][kg]:
                        row[i * (d + 1) + k] = gh[i][kg]
            rows.append(row)
        ns = nullspace_f3(rows, ncols)
        # Span of homogeneous shifts S^a T^b * gen with a + b = d - gd
        span_vecs = []
        for gen, gd in zip(gens, gen_degs):
            for shift_T in range(d - gd + 1):
                vec = [0] * ncols
                for i in range(4):
                    for k, c in enumerate(gen[i]):
                        if c:
                            vec[i * (d + 1) + k + shift_T] = c
                span_vecs.append(vec)
        R_sp, piv_sp = rref_f3(span_vecs, ncols)
        for v in ns:
            w = list(v)
            for r_idx, pc in enumerate(piv_sp):
                if w[pc] != 0:
                    f = w[pc]
                    w = [(w[c] - f * R_sp[r_idx][c]) % 3 for c in range(ncols)]
            if any(w):
                # Extract 4 tuples of length d+1
                gen = tuple(tuple(v[i * (d + 1) : (i + 1) * (d + 1)]) for i in range(4))
                gens.append(gen)
                gen_degs.append(d)
                span_vecs.append(v)
                R_sp, piv_sp = rref_f3(span_vecs, ncols)
                if len(gens) == 3:
                    break
        d += 1
        assert d <= deg_g2 + 1
    return gens, tuple(gen_degs)

def dual_G_m_homog(g_sq, deg_g2, m):
    """Compute the homogeneous dual G_m(g) = {alpha in S_N^* : alpha(T^a S^b g_i^2) = 0 for all a+b = m-1}
    where N = deg_g2 + m - 1 (so dim S_N = deg_g2 + m)."""
    N = deg_g2 + m - 1
    ncols = N + 1
    gh = [homog_vec(g_sq[i], deg_g2) for i in range(4)]
    rows = []
    for i in range(4):
        for a in range(m):  # T^a S^{m-1-a}
            row = [0] * ncols
            for k in range(deg_g2 + 1):
                if gh[i][k]:
                    row[k + a] = gh[i][k]
            rows.append(row)
    return nullspace_f3(rows, ncols)

def run_test(m=4, beta=8, j=5, target_hits=120, seed=77):
    print(f"=== Testing Exterior Zero's Second Balance: m={m}, beta={beta}, j={j} (N_form={2*j+m-1}, dim={2*j+m}) ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    hits = 0
    trials = 0
    table = Counter()
    # Balanced target: (beta - m - 2, beta - m - 1) = (2, 3) at m=4, beta=8!
    bal_pair = (beta - m - 2, beta - m - 1)
    while hits < target_hits and trials < 8000:
        trials += 1
        g = tuple(rng.choice(polys) for _ in range(4))
        # Check primitive (in F_3[T]; since all monic of deg j, also primitive at infinity!)
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        g_sq = tuple(p_mul(p, p) for p in g)
        # Fast pre-filter: dim dual_G_m_homog must be 1!
        dual_ns = dual_G_m_homog(g_sq, 2 * j, m)
        if len(dual_ns) != 1:
            continue
        gens, edegs = homog_syzygy_degrees(g_sq, 2 * j)
        assert sum(edegs) == 2 * j
        if not (edegs[2] == m + 1 and edegs[1] <= m):
            continue
        hits += 1
        alpha = dual_ns[0]  # length N + 1 = 14
        # Rectangular Hankel matrix K(alpha) of size (beta - 1) x beta = 7 x 8 (tests apolar deg <= beta - 2 = 6!)
        r = (2 * j + m) - beta + 1  # 14 - 8 + 1 = 7
        K = [[alpha[row_i + col_j] for col_j in range(beta)] for row_i in range(r)]
        rkK = rank_f3(K, beta)
        full_rk = (rkK == r)
        # Also check exact smallest apolar degree b_min (smallest b such that (N+1-b) x (b+1) Hankel drops rank!)
        b_min = None
        for b in range(1, beta):
            nr = len(alpha) - b
            nc = b + 1
            Hb = [[alpha[ri + cj] for cj in range(nc)] for ri in range(nr)]
            if rank_f3(Hb, nc) < nc:
                b_min = b
                break

        # Compute homogeneous kernel splitting (k_1, k_2) of (s, t)
        s_poly = tuple(g_i for g_i in gens[0])
        t_poly = tuple(g_i for g_i in gens[1])
        ks, _ = two_row_kernel_splitting(s_poly, edegs[0], t_poly, edegs[1])
        # Exterior Zero also predicts exact formula: b_min = m + 1 + k_1 (when k_1 <= beta - m - 2)!
        pred_bmin = m + 1 + ks[0] if (m + 1 + ks[0] <= beta - 1) else None
        table[(edegs, ks, full_rk, b_min)] += 1

    print(f"Found {hits} homogeneous tuples with e_3 = {m+1}, e_2 <= {m} (out of {trials} trials):")
    print(f"Expected balanced splitting for full rank (rkK = {beta-1}): {bal_pair}")
    matches = 0
    bmin_matches = 0
    for (edegs, ks, full_rk, b_min), cnt in sorted(table.items()):
        is_bal = (ks == bal_pair)
        ok_str = "EXACT MATCH" if (is_bal == full_rk) else "MISMATCH!!!"
        if is_bal == full_rk:
            matches += cnt
        # Check b_min == m + 1 + ks[0] when not full_rk
        if (not full_rk and b_min == m + 1 + ks[0]) or (full_rk and b_min >= beta - 1):
            bmin_matches += cnt
        print(f"  e={edegs} | ker(s,t)={ks} | full_rk={str(full_rk):5s} | b_min={b_min} (m+1+k1={m+1+ks[0]}) | n={cnt:3d}  [{ok_str}]")
    print(f"Summary: full_rk <-> balanced ker(s,t): {matches}/{hits} | exact b_min formula: {bmin_matches}/{hits}")

if __name__ == "__main__":
    run_test(m=4, beta=8, j=5, target_hits=120, seed=77)
