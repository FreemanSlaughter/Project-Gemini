"""Exact moments sum_{z in F_3^d} R(z)^{2r} (r = 1, 2, 3, 4) for Every-Third-Photon's
centered count R(z) = #{U in V_h : [T^{-1}..T^{-m}](z * U^2) = T^{-m}} - 3^{h-m}.
"""

from collections import Counter
import math
import time


def exact_moments(h, d):
    t0 = time.time()
    m = d - 2 * h
    assert 0 < m <= h
    # Note: deg(U^2) <= 2h - 2, and [T^{-1}..T^{-m}](z * U^2) only reads z_1 .. z_{2h - 2 + m} = z_{d - 2}!
    # Actually let us use L = d - 2 (the exact digits R(z) depends on), then multiply sums by 3^2 = 9 for F_3^d!
    L = d - 2
    # Wait: for each U in V_h (3^h polynomials of deg < h), compute U^2 (deg <= 2h - 2).
    # For a string z = (z_1, ..., z_L) in F_3^L:
    # coeff of T^{-j} (1 <= j <= m) in z * U^2 is sum_{i=0}^{2h-2} u2[i] * z_{i + j} (mod 3).
    # We want this to equal 0 for j = 1..m-1 and 1 for j = m!
    # Precompute all U^2 coefficient arrays (length 2h - 1), excluding U = 0?
    # Note U = 0 gives z*0 = 0 != T^{-m}, so including or excluding U = 0 gives the EXACT SAME count!
    u2_list = []
    for idx in range(3 ** h):
        v = idx
        u = [0] * h
        for i in range(h):
            u[i] = v % 3
            v //= 3
        u2 = [0] * (2 * h - 1)
        for i in range(h):
            if u[i]:
                for j in range(h):
                    if u[j]:
                        u2[i + j] = (u2[i + j] + u[i] * u[j]) % 3
        # Keep nonzero U^2 (and track multiplicity! U and -U give same U^2)
        if any(u2):
            u2_list.append(tuple(u2))
    u2_counts = Counter(u2_list)  # each distinct U^2 with multiplicity (2 for nonzero U)

    # Enumerate all z in F_3^L and count R(z)!
    # Even faster: for each distinct U^2, the set of z in F_3^L hitting T^{-m} is an affine subspace
    # of codimension m (size 3^{L - m})! We can just mark or evaluate directly if 3^L <= 20000.
    N_z = 3 ** L
    mean = 3.0 ** (h - m)
    # Use direct array counts of size 3^L
    counts = [0] * N_z
    p3 = [3 ** i for i in range(L)]

    # For each u2, solve the m linear equations over F_3^L to enumerate the 3^{L - m} solutions z!
    for u2, mult in u2_counts.items():
        # Matrix A (m x L): row r (0..m-1) has u2[i] at col r + i; rhs[r] = 1 if r == m-1 else 0
        mat = [[0] * (L + 1) for _ in range(m)]
        for r in range(m):
            for i, val in enumerate(u2):
                if val:
                    mat[r][r + i] = val
            mat[r][L] = 1 if r == m - 1 else 0
        # RREF over F_3
        piv_cols = []
        row = 0
        for col in range(L):
            if row >= m:
                break
            piv = -1
            for r in range(row, m):
                if mat[r][col] != 0:
                    piv = r
                    break
            if piv == -1:
                continue
            mat[row], mat[piv] = mat[piv], mat[row]
            inv = mat[row][col]
            if inv != 1:
                for c in range(col, L + 1):
                    mat[row][c] = (mat[row][c] * inv) % 3
            for r in range(m):
                if r != row and mat[r][col] != 0:
                    fac = mat[r][col]
                    for c in range(col, L + 1):
                        mat[r][c] = (mat[r][c] - fac * mat[row][c]) % 3
            piv_cols.append(col)
            row += 1
        # Check consistency
        ok = True
        for r in range(row, m):
            if mat[r][L] != 0:
                ok = False
                break
        if not ok:
            continue
        piv_set = set(piv_cols)
        free_cols = [c for c in range(L) if c not in piv_set]
        # Particular solution z0 (free vars = 0)
        z0 = [0] * L
        for r, pc in enumerate(piv_cols):
            z0[pc] = mat[r][L]
        # Basis vectors for each free column
        basis = []
        for fc in free_cols:
            vec = [0] * L
            vec[fc] = 1
            for r, pc in enumerate(piv_cols):
                if mat[r][fc]:
                    vec[pc] = (-mat[r][fc]) % 3
            basis.append(vec)
        # Enumerate all 3^{len(free_cols)} affine combinations as base-3 indices!
        # Wait: base-3 index addition does NOT carry; build list of trits or recursively!
        # Since len(free_cols) = L - m <= 8, just walk!
        cur = list(z0)
        # Convert to index via recursion on basis
        def walk(bidx, vec):
            if bidx == len(basis):
                idx = 0
                for i in range(L):
                    idx += vec[i] * p3[i]
                counts[idx] += mult
                return
            bv = basis[bidx]
            walk(bidx + 1, vec)
            v1 = [(vec[i] + bv[i]) % 3 for i in range(L)]
            walk(bidx + 1, v1)
            v2 = [(vec[i] + 2 * bv[i]) % 3 for i in range(L)]
            walk(bidx + 1, v2)
        walk(0, cur)

    # Compute exact moments over F_3^d (multiply counts by 9 = 3^2!)
    R_vals = [c - mean for c in counts]
    max_abs = max(abs(x) for x in R_vals)
    print(f"=== h={h}, d={d} (m={m}, L={L}, 3^L={N_z}, mean={mean:.1f}, max|R|={max_abs:.1f}, {time.time()-t0:.2f}s) ===")
    for r in [1, 2, 3, 4]:
        mom = 9.0 * sum((x ** (2 * r)) for x in R_vals)
        log3_mom = math.log(mom) / math.log(3.0) if mom > 0 else -1
        gauss_exp = d + r * (h - m)
        # Also compare with exact Gaussian factor (2r-1)!! * 3^{d + r*(h-m)}
        dfac = 1
        for k in range(1, 2 * r, 2):
            dfac *= k
        ratio_gauss = mom / (dfac * (3.0 ** gauss_exp))
        print(f"  2r={2*r}: log3(M_{2*r}) = {log3_mom:7.3f} vs gauss d+r(h-m) = {gauss_exp:5.1f} | M_{2*r} / ((2r-1)!! 3^(d+r(h-m))) = {ratio_gauss:.4f}")


if __name__ == "__main__":
    for h, d in [(3, 7), (3, 8), (3, 9), (4, 9), (4, 10), (4, 11)]:
        exact_moments(h, d)
