"""Red-witness check of:
1. Photon 005 exact Hankel-rank weight formula W_beta(z) = 3^{2beta - N} (1_{rank K = r} - (1/3) 1_{rank H = r})
   exhaustively over ALL 3^N prefixes for beta = 3, 4 and all N in [beta, 2beta - 2].
2. Glint 002 Section 4 + Photon 004/005 question:
   On G_{m-1}(g) for fixed-degree monic g (at m=2, beta=4, j=2 and m=4, beta=8, j=5),
   how do the four Hankel coset weight patterns (6,6,6), (9,9,0), (9,9,9), (0,0,0) distribute across
   G_{m-1}(g) / F_3 e_N, and what is the EXACT Farey-weighted signed sum per syzygy type e?"""

import random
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

def monic_polys(d):
    base = 3 ** d
    return [int_to_poly(base + r) for r in range(base)]

def rank_f3(rows, ncols):
    M = [list(r) for r in rows]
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
        inv = M[row][col] % 3
        M[row] = [(x * inv) % 3 for x in M[row]]
        for r in range(row + 1, len(M)):
            if M[r][col] % 3 != 0:
                f = M[r][col] % 3
                M[r] = [(M[r][c] - f * M[row][c]) % 3 for c in range(ncols)]
        row += 1
    return row

def nullspace_f3(rows, ncols):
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
        inv = M[row][col] % 3
        M[row] = [(x * inv) % 3 for x in M[row]]
        for r in range(len(M)):
            if r != row and M[r][col] % 3 != 0:
                f = M[r][col] % 3
                M[r] = [(M[r][c] - f * M[row][c]) % 3 for c in range(ncols)]
        pivs.append(col)
        row += 1
    piv_set = set(pivs)
    free = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for f in free:
        v = [0] * ncols
        v[f] = 1
        for r_idx, pc in enumerate(pivs):
            v[pc] = (-M[r_idx][f]) % 3
        basis.append(v)
    return basis

def hankel_weight_photon005(z_digits, beta):
    """z_digits = [z_1, ..., z_N] of length N with beta <= N <= 2*beta - 2.
    Returns exact integer W_beta(z) = 3^{2beta - N} * (1_{rank K = r} - (1/3) 1_{rank H = r})."""
    N = len(z_digits)
    r = N - beta + 1
    assert beta <= N <= 2 * beta - 2
    K = [[z_digits[i + j] for j in range(beta)] for i in range(r)]
    H = [row[:beta - 1] for row in K]
    rkK = rank_f3(K, beta)
    rkH = rank_f3(H, beta - 1)
    # 3^{2beta - N} >= 9, so 3^{2beta - N - 1} is an integer!
    scale3 = 3 ** (2 * beta - N - 1)
    return scale3 * (3 * (1 if rkK == r else 0) - (1 if rkH == r else 0))

def frac_digits(a, B, N):
    """First N digits [z_1, ..., z_N] of a / B in F_3((1/T)), B monic of deg beta, deg a < beta."""
    beta = len(B) - 1
    # Maintain remainder r (initially a, len <= beta), multiply by T, reduce mod B!
    rem = list(a) + [0] * (beta - len(a))
    out = []
    for _ in range(N):
        # T * rem: top coeff is rem[beta - 1]
        q = rem[beta - 1]
        out.append(q)
        # new rem = (T * rem - q * B)
        new_rem = [0] * beta
        for i in range(1, beta):
            new_rem[i] = rem[i - 1]
        if q:
            for i in range(beta):
                new_rem[i] = (new_rem[i] - q * B[i]) % 3
        rem = new_rem
    return tuple(out)

def verify_photon_005():
    print("=== 1. Exhaustive Red-Witness Check of Photon 005 Exact Hankel Weight ===")
    for beta in [3, 4]:
        Bs = monic_polys(beta)
        for N in range(beta, 2 * beta - 1):
            exact_counts = Counter()
            for B in Bs:
                for a_int in range(1, 3 ** beta):
                    a = int_to_poly(a_int)
                    if len(p_gcd(a, B)) != 1:
                        continue
                    exact_counts[frac_digits(a, B, N)] += 1
            # Test ALL 3^N prefixes!
            mismatches = 0
            for idx in range(3 ** N):
                x = idx
                z = []
                for _ in range(N):
                    z.append(x % 3)
                    x //= 3
                z = tuple(z)
                pred = hankel_weight_photon005(z, beta)
                actual = exact_counts.get(z, 0)
                if pred != actual:
                    mismatches += 1
            print(f"  beta={beta}, N={N} (3^N={3**N} prefixes): mismatches = {mismatches}")
            assert mismatches == 0

def G_m1_basis(g_sq, m, N):
    """Find F_3-basis of G_{m-1}(g) = {z in F_3^N : first m-1 digits of z * g_i^2 are 0 for all i}."""
    rows = []
    for i in range(4):
        p = g_sq[i]
        for r in range(1, m):
            row = [0] * N
            for k, c in enumerate(p):
                if c and (r + k - 1) < N:
                    row[r + k - 1] = c
            rows.append(row)
    return nullspace_f3(rows, N)

def probe_hankel_on_G_m1(m, beta, j, n_samples=400, seed=42):
    """For random primitive monic g of deg j at N = m + 2j = 2*beta - 2:
    Compute the exact subspace G_{m-1}(g) subset F_3^N, decompose into cosets of F_3 e_N,
    classify each coset into Photon 004's patterns (6,6,6), (9,9,0), (9,9,9), (0,0,0),
    and compute BOTH unweighted and Farey-weighted signed sums!"""
    N = m + 2 * j
    assert beta <= N <= 2 * beta - 2
    print(f"\n=== 2. Hankel Patterns & Farey-Weighted Signed Sum on G_{{m-1}}(g): m={m}, beta={beta}, j={j}, N={N} ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    sigma = (1, 1, 2, 2)  # (1, 1, -1, -1)

    # Also compute syzygy dim at m-1 and m via ker_basis
    def ker_dim(g_sq, mm):
        if mm <= 0:
            return 0
        max_d = max(len(p) - 1 for p in g_sq)
        nrows = max_d + mm
        ncols = 4 * mm
        mat = [[0] * ncols for _ in range(nrows)]
        for i in range(4):
            p = g_sq[i]
            for ds in range(mm):
                col = i * mm + ds
                for k, c in enumerate(p):
                    if c:
                        mat[k + ds][col] = c
        return ncols - rank_f3(mat, ncols)

    stats = {}
    pat_counts = Counter()
    prim = 0
    # Wait: if |G_{m-1}| is too large (> 3^6 = 729), skip full enumeration?
    # At m=2, beta=4, j=2: N=6, 4(m-1)=4, dim G_{m-1} = 2 or 3 (9 or 27 vectors!).
    # At m=3, beta=5, j=2: N=7, 4(m-1)=8, dim G_{m-1} <= 3!
    # At m=4, beta=8, j=5: N=14, 4(m-1)=12, dim G_{m-1} = 2 + dim ker_3(g) (2, 3, or 4 -> 9, 27, 81 vectors!).
    # SUPER FAST!!
    while prim < n_samples:
        g = tuple(rng.choice(polys) for _ in range(4))
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        prim += 1
        g_sq = tuple(p_mul(p, p) for p in g)
        dk_m1 = ker_dim(g_sq, m - 1)
        dk_m = ker_dim(g_sq, m)
        basis = G_m1_basis(g_sq, m, N)
        dim_G = len(basis)
        assert dim_G == N - 4 * (m - 1) + dk_m1
        # Classify by (dim_G, dk_m) -> at m=4, j=5 (2j=10, 3m=12): balanced has dk_m = 2, jumped has dk_m >= 3!
        key = (dim_G, dk_m)
        if dim_G > 6:
            # rare very deep jump
            continue

        # Enumerate all 3^{dim_G} vectors in G_{m-1}(g), group by prefix z[:N-1] (cosets of F_3 e_N)!
        cosets = {}
        for idx in range(3 ** dim_G):
            x = idx
            z = [0] * N
            for b in basis:
                c = x % 3
                x //= 3
                if c:
                    for t in range(N):
                        z[t] = (z[t] + c * b[t]) % 3
            pref = tuple(z[:-1])
            cosets.setdefault(pref, []).append(tuple(z))

        # For each coset, check pattern of W_beta(z) across its 3 members (since e_N in G_{m-1}, every coset has size 3!)
        sum_unw_re = 0
        sum_far_re = 0
        sum_far_diff4 = 0
        for pref, members in cosets.items():
            assert len(members) == 3
            ws = [hankel_weight_photon005(z, beta) for z in members]
            pat = tuple(sorted(ws))
            if any(pref):  # non-halo coset
                pat_counts[(key, pat)] += 1
            # Phase for z (same for all 3 members for |Z|^4, i.e., sigma=(1,1,-1,-1)!):
            # Check dot product <sigma, [T^{-m}](z g^2)> for first member
            z0 = members[0]
            digs = []
            for i in range(4):
                p = g_sq[i]
                val = 0
                for k, coeff in enumerate(p):
                    if coeff:
                        val += coeff * z0[m + k - 1]
                digs.append(val % 3)
            dot = (-sum(a * b for a, b in zip(sigma, digs))) % 3
            # Re(omega^dot) is 1 if dot==0, -1/2 if dot in {1, 2}. Store 2 * Re in integers: +2 or -1!
            ph2 = 2 if dot == 0 else -1
            sum_unw_re += 3 * ph2  # 3 members * ph2
            sum_far_re += sum(ws) * ph2

            # Also check exact real-sign sum sum_z W(z) * prod_i chi_3(dig_i(z))!
            for z, w in zip(members, ws):
                prod_chi = 1
                for i in range(4):
                    p = g_sq[i]
                    val = 0
                    for k, coeff in enumerate(p):
                        if coeff:
                            val += coeff * z[m + k - 1]
                    v = val % 3
                    if v == 0:
                        prod_chi = 0
                        break
                    elif v == 2:
                        prod_chi = -prod_chi
                sum_far_diff4 += w * prod_chi

        st = stats.setdefault(key, [0, 0, 0, 0])
        st[0] += 1
        st[1] += sum_unw_re  # 2 * sum_{z in G} Re(omega^{-<sig, dig>})
        st[2] += sum_far_re  # 2 * sum_{z in G} W(z) Re(omega^{-<sig, dig>})
        st[3] += sum_far_diff4

    tot_n = sum(v[0] for v in stats.values())
    tot_far_re = sum(v[2] for v in stats.values()) / (2 * tot_n)
    tot_far_d4 = sum(v[3] for v in stats.values()) / tot_n
    print(f"Sampled {tot_n} primitive monic tuples (N={N}, 2beta-N={2*beta-N}):")
    print(f"  OVERALL mean Farey |Z|^4 contrib = {tot_far_re:+.4f},  mean Farey (C_+-C_-)^4 contrib = {tot_far_d4:+.4f}")
    for key, (n, su, sf, sd) in sorted(stats.items()):
        print(
            f"  (dim_G={key[0]}, dim_ker_m={key[1]}) n={n:4d} ({100*n/tot_n:5.1f}%) | "
            f"avg_unw={su/(2*n):+7.3f} | avg_Farey_|Z|^4={sf/(2*n):+8.3f} | avg_Farey_D^4={sd/n:+8.3f}"
        )
    print("  Non-halo coset weight-pattern distribution by (dim_G, dim_ker_m):")
    by_k = {}
    for (k, pat), c in pat_counts.items():
        by_k.setdefault(k, Counter())[pat] += c
    for k, pc in sorted(by_k.items()):
        t = sum(pc.values())
        s = ", ".join(f"{p}:{100*c/t:.1f}%" for p, c in pc.most_common())
        print(f"    {k}: {s}")

if __name__ == "__main__":
    verify_photon_005()
    probe_hankel_on_G_m1(m=2, beta=4, j=2, n_samples=1000, seed=11)
    probe_hankel_on_G_m1(m=4, beta=7, j=4, n_samples=600, seed=13)
    probe_hankel_on_G_m1(m=4, beta=8, j=5, n_samples=600, seed=12)
