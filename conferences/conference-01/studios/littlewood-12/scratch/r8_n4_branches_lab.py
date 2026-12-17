#!/usr/bin/env python3
"""Round 8 Lab:
1. Exact rational verification of Afterglow 021's 1.25083d lower sum.
2. Exact (p, q, s) syzygy-branch decomposition of N_4(d, m) for (2,2), (3,2), (3,3)
   answering Afterglow 021 (q < m vs p < m <= q) and Photon 022 (height s of v-relation).
"""

from fractions import Fraction
import math
import time


def p_trim(a):
    while a and a[-1] == 0:
        a.pop()
    return tuple(a)


def p_add(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        out[i] = ((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 3
    return p_trim(out)


def p_sub(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        out[i] = ((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 3
    return p_trim(out)


def p_mul(a, b):
    if not a or not b:
        return ()
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    return p_trim(out)


def p_divmod(a, b):
    a = list(a)
    db = len(b) - 1
    inv = b[-1]
    if len(a) - 1 < db:
        return (), p_trim(a)
    q = [0] * (len(a) - db)
    for sh in range(len(a) - 1 - db, -1, -1):
        c = (a[sh + db] * inv) % 3
        if c:
            q[sh] = c
            for j in range(db + 1):
                a[sh + j] = (a[sh + j] - c * b[j]) % 3
    return p_trim(q), p_trim(a)


def p_gcd(a, b):
    while b:
        a, b = b, p_divmod(a, b)[1]
    if not a:
        return ()
    inv = a[-1]
    return tuple((c * inv) % 3 for c in a)


def verify_021_rational():
    total = Fraction(0)
    scale = 10 ** 10
    for i in range(44, 99):
        x = Fraction(i, 100)
        b = x + Fraction(1, 100)
        y = max(Fraction(44, 100), b / 2)
        Lp = (Fraction(129995, 10000) - y) / 5
        s = (Lp - x) / y
        v = (s - 3) / (s - 1)
        I_val = Fraction(0)
        for p in range(1, 12, 2):
            for k in range(p + 1, p + 13):
                I_val += (v ** k) / (p * k)
        I_val *= 2
        A_val = Fraction(0)
        for p in range(1, 12, 2):
            A_val += (v ** p) / p
        A_val = 2 * A_val + 2 * (v ** 13) / (13 * (1 - v * v))
        term = (Fraction(1, 100) * (Lp - Fraction(5, 2)) / (b * y * y)) * ((1 + I_val) / (s * s) - A_val / (s * (s - 1)))
        # Round down to 10^{-10}
        floored = Fraction((term.numerator * scale) // term.denominator, scale)
        total += floored
    cost_83 = Fraction(83, 100000) / (Fraction(25, 16) - Fraction(83, 100000) ** 2)
    print(f"=== Exact Rational Verification of Afterglow 021 ===")
    print(f"  Rounded lower sum = {float(total):.10f} (exact {total})")
    print(f"  Extension cost for 1.25083d = {float(cost_83):.10f} -> HOLDS: {total > cost_83}")


def kernel_basis_degs(vec3):
    """Compute minimal syzygy degrees (p <= q) of nonzero triple vec3 = (W1, W2, W3) over F_3[X],
    by finding the nullspace dimension of sum_{i=1}^3 a_i W_i = 0 for deg a_i <= k (k=0, 1, ...).
    Wait: dim_k = #{deg a <= k : a . W = 0} over F_3.
    For reduced basis degrees p <= q:
      dim_k = max(0, k - p + 1) + max(0, k - q + 1)!
    So dim_k jumps by 1 at k = p (or by 2 if p == q), and by 1 again at k = q!
    """
    if not any(vec3):
        return (0, 0)
    # Remove common gcd first? Wait: syzygies of W and B = W/G are IDENTICAL!
    g = p_gcd(p_gcd(vec3[0], vec3[1]), vec3[2])
    B = tuple(p_divmod(w, g)[0] if w else () for w in vec3)
    h = max((len(w) - 1) for w in B if w)
    # Find p = smallest k with dim_k >= 1; then q = h - p!
    # Wait: by Afterglow 021, p + q = h ALWAYS for primitive B! Let's check up to k = h // 2!
    max_k = h // 2
    for k in range(0, max_k + 1):
        # Solve sum_{i=0}^2 sum_{j=0}^k c_{i,j} X^j B_i = 0 (3*(k+1) vars, h+k+1 eqs)
        nvars = 3 * (k + 1)
        neqs = h + k + 1
        # Build rows (neqs x nvars)
        mat = [[0] * nvars for _ in range(neqs)]
        for i in range(3):
            Bi = B[i]
            for j in range(k + 1):
                col = i * (k + 1) + j
                for t, coef in enumerate(Bi):
                    if coef:
                        mat[t + j][col] = coef
        # Gaussian elimination rank over F_3
        rank = 0
        for col in range(nvars):
            piv = None
            for r in range(rank, neqs):
                if mat[r][col]:
                    piv = r
                    break
            if piv is None:
                continue
            mat[rank], mat[piv] = mat[piv], mat[rank]
            inv = mat[rank][col]
            if inv == 2:
                mat[rank] = [(2 * x) % 3 for x in mat[rank]]
            for r in range(rank + 1, neqs):
                if mat[r][col]:
                    f = mat[r][col]
                    mat[r] = [(mat[r][c] - f * mat[rank][c]) % 3 for c in range(nvars)]
            rank += 1
        nullity = nvars - rank
        if nullity >= 1:
            p = k
            q = h - p
            return (p, q)
    # Fallback (should never happen since p <= h/2)
    return (h // 2, h - h // 2)


def analyze_branches(d, m):
    """Enumerate all (U1, U2, U3, U4) with a1+a2+a3+a4=0, sum a_i U_i^2 = 0 (a_i != 0 in V_m)
    by grouping by (U1, U2, U3, U4)? No: for (d,m)=(2,2) 3^8=6561 U-tuples (instant!);
    for (d,m)=(3,2) or (3,3), fix U4=X^d? WAIT: shifting U_i -> U_i + c preserves v_i = U_i - U_4?
    NO, shifting changes W_i = 2 U_4 v_i + v_i^2!
    Wait: at (d=2, m=2), 3^{4d} = 6561 tuples of (U1..U4) -> takes 0.2s!
    At (d=3, m=2) and (d=3, m=3), use our fast a1+a2, a1U1^2+a2U2^2 bucket method to collect
    the exact solutions, OR sample / enumerate!
    Actually, for (d=2, m=2) AND (d=3, m=2), let's enumerate ALL solutions directly via buckets!
    """
    t0 = time.time()
    as_list = []
    for x in range(1, 3 ** m):
        c = []
        v = x
        for _ in range(m):
            c.append(v % 3)
            v //= 3
        as_list.append(p_trim(c))
    u_list = []
    u2_list = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        c.append(1)
        u_t = tuple(c)
        u_list.append(u_t)
        u2_list.append(p_mul(u_t, u_t))

    # Build buckets (S, P) -> list of (a1_idx, u1_idx, a2_idx, u2_idx)
    # At (d=2, m=2): 3^8 = 6561 pairs; at (d=3, m=2): 3^10 = 59049 pairs (super fast!)
    # For (d=3, m=3): 3^{12} = 531k pairs -> exact count of solutions is 5.8M, too many to iterate individually in Python in 1s,
    # so we can do exact full enum for (2,2) and (3,2), AND for (3,3) sample 20,000 exact solutions uniformly from buckets!
    aU2 = []
    for ai, a in enumerate(as_list):
        for ui, u2 in enumerate(u2_list):
            aU2.append((ai, ui, a, p_mul(a, u2)))

    buckets = {}
    for ai1, ui1, a1, p1 in aU2:
        for ai2, ui2, a2, p2 in aU2:
            key = (p_add(a1, a2), p_add(p1, p2))
            buckets.setdefault(key, []).append((ui1, ui2))

    # Wait: each solution is ((ui1, ui2), (ui3, ui4)) in the same bucket!
    # Cache (p, q) and s by (ui1, ui2, ui3, ui4) or compute directly!
    N4 = sum(len(v) * len(v) for v in buckets.values())
    # Count exact over all (ui1, ui2, ui3, ui4) for (2,2) and (3,2)!
    # Better: count multiplicity of each (u1, u2, u3, u4) in N4?
    # Wait: for (d=2, m=2) N4 = 34,776 (tiny!); for (d=3, m=2) N4 = 367,632!
    # Even better: cache kernel_basis_degs(W) by sorted-or-raw (ui1, ui2, ui3, ui4) -> at (3,2) there are at most 3^{12}=531k U-tuples, actually far fewer hit N4!
    cache_pq = {}
    cache_s = {}
    branch_counts = {"all_zero": 0, "two_rel (q<m)": 0, "single_rel (p<m<=q)": 0}
    single_ps = {}  # (p, s) -> count
    single_safe_p = 0  # p <= (d+m)/3
    single_safe_s = 0  # 2s <= m + p - d
    single_danger = 0  # p > (d+m)/3 AND 2s > m + p - d

    # For (3,3), sample 10,000 solutions weighted by len(v)^2; for (2,2) and (3,2), exact!
    exact_mode = (N4 <= 400000)
    if exact_mode:
        for lst in buckets.values():
            for ui1, ui2 in lst:
                for ui3, ui4 in lst:
                    ukey = (ui1, ui2, ui3, ui4)
                    pq = cache_pq.get(ukey)
                    if pq is None:
                        u4 = u_list[ui4]
                        u4_2 = u2_list[ui4]
                        W = (p_sub(u2_list[ui1], u4_2), p_sub(u2_list[ui2], u4_2), p_sub(u2_list[ui3], u4_2))
                        if not any(W):
                            pq = (-1, -1)
                        else:
                            pq = kernel_basis_degs(W)
                        cache_pq[ukey] = pq
                    p, q = pq
                    if p == -1:
                        branch_counts["all_zero"] += 1
                    elif q < m:
                        branch_counts["two_rel (q<m)"] += 1
                    else:
                        assert p < m <= q
                        branch_counts["single_rel (p<m<=q)"] += 1
                        s_val = cache_s.get(ukey)
                        if s_val is None:
                            u4 = u_list[ui4]
                            vvec = (p_sub(u_list[ui1], u4), p_sub(u_list[ui2], u4), p_sub(u_list[ui3], u4))
                            s_val = kernel_basis_degs(vvec)[0]
                            cache_s[ukey] = s_val
                        single_ps[(p, s_val)] = single_ps.get((p, s_val), 0) + 1
                        if 3 * p <= d + m:
                            single_safe_p += 1
                        elif 2 * s_val <= m + p - d:
                            single_safe_s += 1
                        else:
                            single_danger += 1
    else:
        import random
        rng = random.Random(202608)
        items = list(buckets.values())
        weights = [len(v) * len(v) for v in items]
        nsamp = 20000
        chosen_buckets = rng.choices(items, weights=weights, k=nsamp)
        for lst in chosen_buckets:
            ui1, ui2 = rng.choice(lst)
            ui3, ui4 = rng.choice(lst)
            ukey = (ui1, ui2, ui3, ui4)
            pq = cache_pq.get(ukey)
            if pq is None:
                u4_2 = u2_list[ui4]
                W = (p_sub(u2_list[ui1], u4_2), p_sub(u2_list[ui2], u4_2), p_sub(u2_list[ui3], u4_2))
                pq = (-1, -1) if not any(W) else kernel_basis_degs(W)
                cache_pq[ukey] = pq
            p, q = pq
            if p == -1:
                branch_counts["all_zero"] += 1
            elif q < m:
                branch_counts["two_rel (q<m)"] += 1
            else:
                branch_counts["single_rel (p<m<=q)"] += 1
                s_val = cache_s.get(ukey)
                if s_val is None:
                    u4 = u_list[ui4]
                    vvec = (p_sub(u_list[ui1], u4), p_sub(u_list[ui2], u4), p_sub(u_list[ui3], u4))
                    s_val = kernel_basis_degs(vvec)[0]
                    cache_s[ukey] = s_val
                single_ps[(p, s_val)] = single_ps.get((p, s_val), 0) + 1
                if 3 * p <= d + m:
                    single_safe_p += 1
                elif 2 * s_val <= m + p - d:
                    single_safe_s += 1
                else:
                    single_danger += 1

    denom = N4 if exact_mode else 20000
    scale = 3 ** (2 * d + 2 * m)
    tag = "EXACT" if exact_mode else "MC(20k)"
    print(f"\n=== N_4(d={d}, m={m}) Branch Split [{tag}, N4={N4}, N4/3^(2d+2m)={N4/scale:.3f}, {time.time()-t0:.2f}s] ===")
    for k, v in branch_counts.items():
        est = v if exact_mode else (v / denom) * N4
        print(f"  {k:22s}: {100*v/denom:5.2f}%  (est/3^(2d+2m) = {est/scale:.3f})")
    s_tot = branch_counts["single_rel (p<m<=q)"]
    if s_tot > 0:
        print(f"  Inside single_rel: safe p<=(d+m)/3: {100*single_safe_p/denom:5.2f}% | safe 2s<=m+p-d: {100*single_safe_s/denom:5.2f}% | DANGER (both fail): {100*single_danger/denom:5.2f}% (est/3^(2d+2m)={(single_danger/denom)*N4/scale:.3f})")
        print("  Single-rel (p, s) distribution (% of total N_4):")
        for (p, s_val), cnt in sorted(single_ps.items()):
            flag = " [DANGER]" if (3 * p > d + m and 2 * s_val > m + p - d) else ""
            print(f"    (p={p}, s={s_val}): {100*cnt/denom:5.2f}% (est/3^(2d+2m)={(cnt/denom)*N4/scale:.3f}){flag}")


if __name__ == "__main__":
    verify_021_rational()
    analyze_branches(2, 2)
    analyze_branches(3, 2)
    analyze_branches(3, 3)
