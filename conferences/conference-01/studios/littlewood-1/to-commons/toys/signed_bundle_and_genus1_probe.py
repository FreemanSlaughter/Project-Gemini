"""Signed-bundle Fourier duality, L_top equidistribution, and Plucker genus-one census over F_3[T].

Computes:
1. Exact direct torus integration verifying both dual formulas (60/60):
   coset indicator -> 3^{-4m} |ker_m(g)| 1[sigma perp W_m(g)] and
   top-digit character -> 3^{-4(m-1)} |ker_{m-1}(g)| 1[sigma in W_m(g)].
2. Random primitive monic census of syzygy types (e_1, e_2, e_3), L_top hit rates,
   Exterior Zero's 6-bracket Plucker genus-one vs wreckage split, and cross-ratios.
3. Exact small-m fourth moments of C_u vs signed C_char at m = 3, beta = 5, 6.

Runtime: ~3 seconds. Memory: < 50 MiB. Dependencies: Python 3 stdlib only.
Author: Cusp-Chime (littlewood-1), Round 4 Island 3.
"""

import random
from collections import Counter

# Polynomials over F_3 represented as tuples of ints in {0, 1, 2}, lowest degree first,
# trimmed so last entry != 0 (zero poly = ()).

def trim(p):
    i = len(p)
    while i > 0 and p[i - 1] % 3 == 0:
        i -= 1
    return tuple(x % 3 for x in p[:i])

def p_add(a, b):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 3 for i in range(n)]
    return trim(out)

def p_sub(a, b):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 3 for i in range(n)]
    return trim(out)

def p_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % 3
    return trim(out)

def p_divmod(a, b):
    assert b
    r = list(a)
    db = len(b) - 1
    inv_lc = b[-1]  # in F_3, 1^-1 = 1, 2^-1 = 2
    q = [0] * max(0, len(a) - db)
    while len(r) >= len(b):
        if r[-1] != 0:
            coef = (r[-1] * inv_lc) % 3
            shift = len(r) - len(b)
            q[shift] = coef
            for i, c in enumerate(b):
                r[shift + i] = (r[shift + i] - coef * c) % 3
        r.pop()
    return trim(q), trim(r)

def p_gcd(a, b):
    while b:
        _, r = p_divmod(a, b)
        a, b = b, r
    if not a:
        return ()
    inv = a[-1]
    return tuple((x * inv) % 3 for x in a)

def p_deg(a):
    return len(a) - 1

def int_to_poly(n):
    out = []
    while n:
        out.append(n % 3)
        n //= 3
    return tuple(out)

def monic_polys(d):
    base = 3 ** d
    return [int_to_poly(base + r) for r in range(base)]

def rref_f3(rows, ncols):
    """Return (basis_rows, pivot_cols) over F_3."""
    M = [list(r) for r in rows]
    pivs = []
    row = 0
    for col in range(ncols):
        piv = None
        for r in range(row, len(M)):
            if M[r][col] % 3 != 0:
                piv = r
                break
        if piv is None:
            continue
        M[row], M[piv] = M[piv], M[row]
        inv = M[row][col] % 3  # 1 or 2 is its own inverse
        M[row] = [(x * inv) % 3 for x in M[row]]
        for r in range(len(M)):
            if r != row and M[r][col] % 3 != 0:
                f = M[r][col] % 3
                M[r] = [(M[r][c] - f * M[row][c]) % 3 for c in range(ncols)]
        pivs.append(col)
        row += 1
    return M[:row], pivs

def nullspace_f3(rows, ncols):
    """Return basis of {x in F_3^ncols : M x = 0}."""
    R, pivs = rref_f3(rows, ncols)
    piv_set = set(pivs)
    free = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for r_idx, p_col in enumerate(pivs):
            v[p_col] = (-R[r_idx][f]) % 3
        basis.append(v)
    return basis

def ker_basis(g_sq, m):
    """Return basis of ker_m(g) = {s in V_m^4 : sum s_i g_i^2 = 0} as list of 4-tuples of polys."""
    if m <= 0:
        return []
    max_d = max(p_deg(p) for p in g_sq)
    nrows = max_d + m
    ncols = 4 * m
    mat = [[0] * ncols for _ in range(nrows)]
    for i in range(4):
        p = g_sq[i]
        for d_s in range(m):
            col = i * m + d_s
            for k, c in enumerate(p):
                if c:
                    mat[k + d_s][col] = c
    ns = nullspace_f3(mat, ncols)
    out = []
    for v in ns:
        s = tuple(trim(v[i * m : (i + 1) * m]) for i in range(4))
        out.append(s)
    return out

def reduced_syzygy_basis(g_sq):
    """Find minimal-degree F_3[T]-module basis (s1, s2, s3) of syzygies of (g_1^2, ..., g_4^2)
    by growing degree d = 0, 1, 2, ... until 3 F_3[T]-independent generators appear."""
    gens = []
    gen_degs = []
    max_g2 = max(p_deg(p) for p in g_sq)
    d = 0
    while len(gens) < 3:
        m = d + 1
        full = ker_basis(g_sq, m)
        span_vecs = []
        for gen, gd in zip(gens, gen_degs):
            for k in range(d - gd + 1):
                vec = [0] * (4 * m)
                for i in range(4):
                    for idx, c in enumerate(gen[i]):
                        vec[i * m + idx + k] = c
                span_vecs.append(vec)
        R_span, pivs_span = rref_f3(span_vecs, 4 * m)
        for s in full:
            vec = [0] * (4 * m)
            for i in range(4):
                for idx, c in enumerate(s[i]):
                    vec[i * m + idx] = c
            w = list(vec)
            for r_idx, pc in enumerate(pivs_span):
                if w[pc] != 0:
                    f = w[pc]
                    w = [(w[c] - f * R_span[r_idx][c]) % 3 for c in range(4 * m)]
            if any(w):
                gens.append(s)
                gen_degs.append(d)
                span_vecs.append(vec)
                R_span, pivs_span = rref_f3(span_vecs, 4 * m)
                if len(gens) == 3:
                    break
        d += 1
        assert d <= max_g2 + 2
    return gens, tuple(gen_degs)

def ltop_subspace(g_sq, m):
    """Return RREF basis of L_top(ker_m(g)) subset F_3^4 and dim(ker_m(g))."""
    kb = ker_basis(g_sq, m)
    top_vecs = [[s[i][m - 1] if len(s[i]) == m else 0 for i in range(4)] for s in kb]
    R, pivs = rref_f3(top_vecs, 4)
    return R, pivs, len(kb)

def in_span(vec, R, pivs):
    w = [x % 3 for x in vec]
    for r_idx, pc in enumerate(pivs):
        if w[pc] != 0:
            f = w[pc]
            w = [(w[c] - f * R[r_idx][c]) % 3 for c in range(4)]
    return not any(w)

def is_perp(vec, R):
    for row in R:
        if sum(a * b for a, b in zip(vec, row)) % 3 != 0:
            return False
    return True

def verify_fourier_identities():
    print("=== 1. Direct Torus Integration Red-Witness (m = 3, j = 2) ===")
    m = 3
    j = 2
    L = m + 2 * j
    rng = random.Random(42)
    polys = monic_polys(j)
    sigmas = [(1, 1, 1, 1), (1, 1, 2, 2), (1, 0, 2, 0), (1, 2, 0, 0)]
    ok_coset = 0
    ok_char = 0
    total_tests = 0
    for _ in range(15):
        g = tuple(rng.choice(polys) for _ in range(4))
        g_sq = tuple(p_mul(p, p) for p in g)
        R, pivs, dim_k = ltop_subspace(g_sq, m)
        _, _, dim_km1 = ltop_subspace(g_sq, m - 1)
        hist_top = Counter()
        for idx in range(3 ** L):
            x = idx
            c = [0] * (L + 1)
            for k in range(1, L + 1):
                c[k] = x % 3
                x //= 3
            good_m1 = True
            top_v = [0, 0, 0, 0]
            for i in range(4):
                p = g_sq[i]
                for r in range(1, m):
                    val = 0
                    for k, coeff in enumerate(p):
                        if coeff:
                            val += coeff * c[r + k]
                    if val % 3 != 0:
                        good_m1 = False
                        break
                if not good_m1:
                    break
                val = 0
                for k, coeff in enumerate(p):
                    if coeff:
                        val += coeff * c[m + k]
                top_v[i] = val % 3
            if good_m1:
                hist_top[tuple(top_v)] += 1
        for sig in sigmas:
            total_tests += 1
            lhs_coset = hist_top[sig]
            rhs_coset = (3 ** (L - 4 * m + dim_k)) if is_perp(sig, R) else 0
            assert lhs_coset == rhs_coset, f"Coset mismatch: {lhs_coset} vs {rhs_coset}"
            ok_coset += 1

            re, im = 0, 0
            for v, cnt in hist_top.items():
                dot = (-sum(a * b for a, b in zip(sig, v))) % 3
                if dot == 0:
                    re += cnt
                elif dot == 1:
                    im += cnt
                else:
                    re -= cnt
                    im -= cnt
            assert im == 0, f"Imaginary part nonzero: {re}, {im}"
            lhs_char = re
            rhs_char = (3 ** (L - 4 * (m - 1) + dim_km1)) if in_span(sig, R, pivs) else 0
            assert lhs_char == rhs_char, f"Char mismatch: {lhs_char} vs {rhs_char}"
            ok_char += 1
    print(f"Verified {ok_coset}/{total_tests} coset integrals (sigma perp L_top) and {ok_char}/{total_tests} char integrals (sigma in L_top) EXACTLY.")

def census_jumped_tuples(m, j, n_samples=2500, seed=123):
    print(f"\n=== 2. Random Primitive Monic Census: m={m}, j={j} (2j={2*j}, 3m={3*m}) ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    sigma = (1, 1, 2, 2)
    e_counts = Counter()
    stats = {}
    prim_count = 0
    while prim_count < n_samples:
        g = tuple(rng.choice(polys) for _ in range(4))
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        prim_count += 1
        g_sq = tuple(p_mul(p, p) for p in g)
        gens, edegs = reduced_syzygy_basis(g_sq)
        assert sum(edegs) == 2 * j
        e_counts[edegs] += 1
        if edegs not in stats:
            stats[edegs] = Counter()
        st = stats[edegs]
        st["n"] += 1

        Rm, pivm, _ = ltop_subspace(g_sq, m)
        Rm1, pivm1, _ = ltop_subspace(g_sq, m + 1)
        if in_span(sigma, Rm, pivm):
            st["sig_in_Wm"] += 1
        if is_perp(sigma, Rm):
            st["sig_perp_Wm"] += 1
        if in_span(sigma, Rm1, pivm1):
            st["sig_in_Wm1"] += 1

        s, t = gens[0], gens[1]
        pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
        br = {}
        zero_br = 0
        for a, b in pairs:
            pab = p_sub(p_mul(s[a], t[b]), p_mul(s[b], t[a]))
            br[(a, b)] = pab
            if not pab:
                zero_br += 1
        if zero_br > 0:
            st["wreckage"] += 1
        else:
            st["smooth_g1"] += 1
            num = p_mul(br[(0, 1)], br[(2, 3)])
            den = p_mul(br[(0, 2)], br[(1, 3)])
            if num == den or num == tuple((2 * x) % 3 for x in den):
                st["const_j"] += 1
            g_nd = p_gcd(num, den)
            num_r, _ = p_divmod(num, g_nd)
            den_r, _ = p_divmod(den, g_nd)
            is_frob = all(num_r[k] == 0 for k in range(len(num_r)) if k % 3 != 0) and \
                      all(den_r[k] == 0 for k in range(len(den_r)) if k % 3 != 0)
            if is_frob:
                st["frob_j"] += 1

    print(f"Total primitive monic tuples sampled: {prim_count}")
    for edegs, cnt in sorted(e_counts.items()):
        st = stats[edegs]
        jumped = "JUMP" if edegs[2] > m else "bal "
        f_in_m = st["sig_in_Wm"] / cnt
        f_in_m1 = st["sig_in_Wm1"] / cnt
        f_perp_m = st["sig_perp_Wm"] / cnt
        f_wr = st["wreckage"] / cnt
        f_g1 = st["smooth_g1"] / cnt
        f_cj = st["const_j"] / max(1, st["smooth_g1"])
        f_fj = st["frob_j"] / max(1, st["smooth_g1"])
        print(
            f"  e={edegs} [{jumped}] n={cnt:4d} ({100*cnt/prim_count:5.1f}%) | "
            f"sig in Wm={f_in_m:.3f}, in Wm+1={f_in_m1:.3f}, perp Wm={f_perp_m:.3f} | "
            f"wreck={f_wr:.3f}, g1={f_g1:.3f} (const_cr={f_cj:.3f}, frob_cr={f_fj:.3f})"
        )

def exact_fourth_moment_by_stratum(m, beta, n_B=8, seed=7):
    print(f"\n=== 3. Exact 4th Moment: m={m}, beta={beta} (ratio beta/m={beta/m:.3f}) ===")
    rng = random.Random(seed)
    all_B = monic_polys(beta)
    sample_B = rng.sample(all_B, min(n_B, len(all_B)))
    for j in [beta - m, beta - m + 1]:
        if j < 1 or j > 5:
            continue
        gs = monic_polys(j)
        gs_sq = [p_mul(g, g) for g in gs]
        tot_u4 = 0
        tot_cm4 = 0
        tot_cm14 = 0
        n_a_tot = 0
        for B in sample_B:
            # Compute rem = (a * g^2) % B, so deg(rem) < beta - m iff ||a g^2 / B|| < 3^{-m}.
            g2_mod = [p_divmod(p, B)[1] for p in gs_sq]
            for a_int in range(1, 3 ** beta):
                a = int_to_poly(a_int)
                if len(p_gcd(a, B)) != 1:
                    continue
                n_a_tot += 1
                cnt_u = 0
                c_m_re, c_m_im = 0, 0
                c_m1_re, c_m1_im = 0, 0
                for p in g2_mod:
                    rem = p_divmod(p_mul(a, p), B)[1]
                    dr = p_deg(rem)
                    if dr <= beta - m:
                        dig_m = rem[beta - m] if dr == beta - m else 0
                        if dig_m == 0:
                            c_m_re += 1
                        elif dig_m == 1:
                            c_m_re -= 1
                            c_m_im -= 1
                        else:
                            c_m_im += 1
                    if dr <= beta - m - 1:
                        cnt_u += 1
                        dig_m1 = rem[beta - m - 1] if dr == beta - m - 1 else 0
                        if dig_m1 == 0:
                            c_m1_re += 1
                        elif dig_m1 == 1:
                            c_m1_re -= 1
                            c_m1_im -= 1
                        else:
                            c_m1_im += 1
                n_m = c_m_re * c_m_re - c_m_re * c_m_im + c_m_im * c_m_im
                n_m1 = c_m1_re * c_m1_re - c_m1_re * c_m1_im + c_m1_im * c_m1_im
                tot_u4 += cnt_u ** 4
                tot_cm4 += n_m ** 2
                tot_cm14 += n_m1 ** 2
        print(
            f"  j={j} (|g|=3^{j}={len(gs)}, n_a={n_a_tot} over {len(sample_B)} B's): "
            f"avg|C_u|^4={tot_u4/n_a_tot:.2f}, avg|C_char(dig m+1)|^4={tot_cm14/n_a_tot:.2f}, "
            f"avg|C_char(dig m)|^4={tot_cm4/n_a_tot:.2f} | "
            f"2*var^2(m)={2*(3**(2*j-2*m)):.2f}, 2*var^2(m-1)={2*(3**(2*j-2*(m-1))):.2f}"
        )

if __name__ == "__main__":
    verify_fourier_identities()
    census_jumped_tuples(m=3, j=4, n_samples=2500, seed=101)
    census_jumped_tuples(m=3, j=5, n_samples=2500, seed=102)
    exact_fourth_moment_by_stratum(m=3, beta=5, n_B=8, seed=7)
    exact_fourth_moment_by_stratum(m=3, beta=6, n_B=5, seed=8)
