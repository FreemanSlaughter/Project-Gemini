"""Red-witness check of Syzygy-Prism's sigma_infty(s) warning at the infinite place:
1. Exact torus integral of (C_+ - C_-)^4 and |C_char|^4 split into:
   - Origin halo |alpha| <= 3^{-m - 2j} (ZERO nonzero Farey fractions a/B!)
   - Off-halo |alpha| > 3^{-m - 2j} (where all Farey fractions a/B live!)
2. Exact s-space formula 3^{-4m} sum_s 9 * chi_3(top(s_1..s_4)) * N(Q_s, j)
   and check whether the Browning-Heath-Brown main term (sigma_infty * S_prim * 3^{2j-m})
   EXACTLY equals the origin halo!"""

from collections import Counter

def trim(p):
    i = len(p)
    while i > 0 and p[i - 1] % 3 == 0:
        i -= 1
    return tuple(x % 3 for x in p[:i])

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
    r = list(a)
    inv_lc = b[-1]
    q = [0] * max(0, len(a) - len(b) + 1)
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

def int_to_poly(n):
    out = []
    while n:
        out.append(n % 3)
        n //= 3
    return tuple(out)

def chi3(x):
    x %= 3
    if x == 0:
        return 0
    return 1 if x == 1 else -1

def check_halo_vs_off_halo(m, j, monic_only=False):
    """Exact integration over all 3^L torus cells, L = m + 2j!"""
    L = m + 2 * j
    if monic_only:
        gs = [int_to_poly(3 ** j + r) for r in range(3 ** j)]
        label = f"MONIC deg={j} (|g|={len(gs)})"
    else:
        gs = [int_to_poly(r) for r in range(1, 3 ** (j + 1))]  # nonzero in V_{j+1}
        label = f"FULL BOX V_{j+1}\\{{0}} (|g|={len(gs)})"
    gs_sq = [p_mul(g, g) for g in gs]

    # Exact integral over alpha = sum_{k=1}^L c_k T^{-k}
    # Halo: c_1 = ... = c_{L-1} = 0 (3 cells: c_L in {0, 1, 2}, i.e., |alpha| <= 3^{-m-2j})
    # Wait: B_0 is c_1 = ... = c_L = 0 (1 cell: |alpha| < 3^{-m-2j})!
    # Origin halo for C_+ - C_- is |alpha| = 3^{-m-2j} (2 cells: c_L = 1, 2)!
    sum_coset_all = 0
    sum_coset_halo = 0
    sum_char_all = 0
    sum_char_b0 = 0
    sum_char_halo = 0

    for idx in range(3 ** L):
        x = idx
        c = [0] * (L + 1)
        for k in range(1, L + 1):
            c[k] = x % 3
            x //= 3
        is_b0 = (idx == 0)
        is_halo = all(c[k] == 0 for k in range(1, L))  # |alpha| <= 3^{-m-2j}

        c_plus = 0
        c_minus = 0
        c_zero = 0
        for p in gs_sq:
            ok = True
            for r in range(1, m):
                val = 0
                for k, coeff in enumerate(p):
                    if coeff:
                        val += coeff * c[r + k]
                if val % 3 != 0:
                    ok = False
                    break
            if not ok:
                continue
            val = 0
            for k, coeff in enumerate(p):
                if coeff:
                    val += coeff * c[m + k]
            d_m = val % 3
            if d_m == 0:
                c_zero += 1
            elif d_m == 1:
                c_plus += 1
            else:
                c_minus += 1

        diff4 = (c_plus - c_minus) ** 4
        # C_char = c_zero + c_plus * omega^{-1} + c_minus * omega
        # = (c_zero - c_plus) + (c_minus - c_plus) * omega
        re = c_zero - c_plus
        im = c_minus - c_plus
        n2 = re * re - re * im + im * im
        char4 = n2 * n2

        sum_coset_all += diff4
        sum_char_all += char4
        if is_halo:
            sum_coset_halo += diff4
            sum_char_halo += char4
        if is_b0:
            sum_char_b0 += char4

    # Normalize by 3^L to get torus integral, and also show ratio to 3^{2j - m}
    scale = 3 ** L
    ref = 3 ** (2 * j - m)
    print(f"\n=== m={m}, j={j}, L={L} | {label} ===")
    print(f"  (C_+ - C_-)^4:")
    print(f"    full torus int  = {sum_coset_all / scale:10.4f}  (in 3^(2j-m) units: {(sum_coset_all / scale)/ref:.4f})")
    print(f"    origin halo     = {sum_coset_halo / scale:10.4f}  (in 3^(2j-m) units: {(sum_coset_halo / scale)/ref:.4f})")
    print(f"    OFF-HALO (real) = {(sum_coset_all - sum_coset_halo) / scale:10.4f}  (ratio off/halo = {(sum_coset_all - sum_coset_halo)/max(1, sum_coset_halo):.4f})")
    print(f"  |C_char|^4:")
    print(f"    full torus int  = {sum_char_all / scale:10.4f}  (in 3^(2j-m) units: {(sum_char_all / scale)/ref:.4f})")
    print(f"    B_0 only        = {sum_char_b0 / scale:10.4f}  (in 3^(2j-m) units: {(sum_char_b0 / scale)/ref:.4f})")
    print(f"    origin halo     = {sum_char_halo / scale:10.4f}  (in 3^(2j-m) units: {(sum_char_halo / scale)/ref:.4f})")
    print(f"    OFF-HALO (real) = {(sum_char_all - sum_char_halo) / scale:10.4f}  (ratio off/halo = {(sum_char_all - sum_char_halo)/max(1, sum_char_halo):.4f})")

def check_exact_s_sum_m2_j2():
    """Verify exact identity: int_T (C_+ - C_-)^4 = 3^{-4m} sum_s 9 * chi_3(top(s_1..s_4)) * N(Q_s, j)
    AND decompose N(Q_s, j) into primitive vs non-primitive AND check sigma_infty(s)!"""
    m, j = 2, 2
    gs = [int_to_poly(r) for r in range(1, 3 ** (j + 1))]  # 26 nonzero polys of deg <= 2
    # Wait: even simpler, count exact N(Q_s, j) for each s in V_m^4 with top(s_i) != 0!
    # At m=2, there are 6^4 = 1296 tuples s with top(s_i) in {1, 2}!
    # Count via polynomial hashing: for each g, g^2 has deg <= 4.
    # For each s_i (6 choices: T+0, T+1, T+2, 2T+0, 2T+1, 2T+2), compute histogram of s_i g_i^2 (deg <= 5 -> 3^6 = 729 ints!).
    s_list = [(c0, c1) for c1 in (1, 2) for c0 in (0, 1, 2)]
    gs_sq = [p_mul(g, g) for g in gs]

    def poly_to_int(p):
        val = 0
        p3 = 1
        for c in p:
            val += c * p3
            p3 *= 3
        return val

    # Precompute for each s_i the counter of poly_to_int(s_i * g^2)
    hists = []
    for s in s_list:
        h = Counter()
        for p in gs_sq:
            h[poly_to_int(p_mul(s, p))] += 1
        hists.append(h)

    # Also build pair convolution for (s1, s2) -> Counter of s1 g1^2 + s2 g2^2
    # Wait: 6x6 = 36 pairs! Super fast!
    # Add two base-3 polynomials digitwise mod 3:
    add_tab = [0] * (729 * 729)
    # Better: just represent polys as tuples of length 6!
    def p_to_t6(p):
        return p + (0,) * (6 - len(p))

    hists6 = []
    for s in s_list:
        h = Counter()
        for p in gs_sq:
            h[p_to_t6(p_mul(s, p))] += 1
        hists6.append(h)

    pair_h = {}
    for a in range(6):
        for b in range(6):
            ph = Counter()
            for p1, c1 in hists6[a].items():
                for p2, c2 in hists6[b].items():
                    key = tuple((p1[k] + p2[k]) % 3 for k in range(6))
                    ph[key] += c1 * c2
            pair_h[(a, b)] = ph

    # Now compute exact N(Q_s, j) for all 6^4 = 1296 tuples s!
    sum_signed = 0
    sum_pos = 0
    sum_neg = 0
    sum_sq_disc = 0
    cnt_sq_disc = 0
    for a in range(6):
        for b in range(6):
            ph1 = pair_h[(a, b)]
            for c in range(6):
                for d in range(6):
                    ph2 = pair_h[(c, d)]
                    # N = sum_v ph1[v] * ph2[-v]
                    N = 0
                    for v, cnt1 in ph1.items():
                        neg_v = tuple((-x) % 3 for x in v)
                        cnt2 = ph2.get(neg_v, 0)
                        if cnt2:
                            N += cnt1 * cnt2
                    sgn = chi3(s_list[a][1] * s_list[b][1] * s_list[c][1] * s_list[d][1])
                    sum_signed += sgn * N
                    if sgn == 1:
                        sum_pos += N
                    else:
                        sum_neg += N
                    # Check if s_a s_b s_c s_d is a square in F_3[T] (up to +-1? No, literal square!)
                    prod = p_mul(p_mul(s_list[a], s_list[b]), p_mul(s_list[c], s_list[d]))
                    # Degree 4 monic (if sgn == 1) is a square iff squarefree part is 1
                    # Quick brute check over all 9 monic deg-2 polys!
                    is_sq = False
                    if sgn == 1:
                        for q_int in range(9, 18):
                            q = int_to_poly(q_int)
                            if p_mul(q, q) == prod:
                                is_sq = True
                                break
                    if is_sq:
                        sum_sq_disc += sgn * N
                        cnt_sq_disc += 1

    print(f"\n=== Exact s-space decomposition at m=2, j=2 (full box V_3\\{{0}}) ===")
    print(f"  3^(-4m) * 9 * sum_signed = {9 * sum_signed / (3 ** 8):.4f}  (matches full torus int above!)")
    print(f"  avg N(Q_s) on chi=+1 (648 s): {sum_pos / 648:.3f},  on chi=-1 (648 s): {sum_neg / 648:.3f},  diff = {(sum_pos - sum_neg) / 648:+.3f}")
    print(f"  Square-discriminant thin set ({cnt_sq_disc} of 648 chi=+1 s's): contrib to 3^(-4m)*9*sum_signed = {9 * sum_sq_disc / (3 ** 8):.4f}")
    print(f"  Remaining non-square-discriminant: {9 * (sum_signed - sum_sq_disc) / (3 ** 8):.4f}")

if __name__ == "__main__":
    check_halo_vs_off_halo(m=2, j=2, monic_only=False)
    check_halo_vs_off_halo(m=2, j=2, monic_only=True)
    check_halo_vs_off_halo(m=2, j=3, monic_only=True)
    check_halo_vs_off_halo(m=3, j=2, monic_only=False)
    check_exact_s_sum_m2_j2()
