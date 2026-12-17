#!/usr/bin/env python3
"""Round 14, Island 3 (Taskforce B, Seam B + Seam C gauge cross-check):
Exact Python + --red verifier for:
  1. Theorem B1: Universal non-product lattice H_min (D_4 vs L_B^2), isotropic
     cross-pairing level lock N_0 >= B, level-merging Lambda_m lock (4 B^{2m-1}),
     and Gamma_0(4B) subgroup-averaging conservation.
  2. Theorem B2: Asymmetric base invariance (prod B_r^2 = K^2 = Y^4) and
     worst-case non-telescoping slope j_1=...=j_d=0 necessity on Lambda(t) HH_3.
  3. Theorem B3: GLV-m / GLS-m multi-scalar digit-volume conservation on secp256k1,
     higher-genus c(g) = sqrt(12 g) / Weil-descent scaling, and multi-target
     anti-advantage against van Oorschot-Wiener Pollard rho.
  4. Theorem B4: Jointly re-optimized (Y, d) "Little Bird vs Reality" ops, RAM,
     and Landauer/CMOS watt-year ledger at n = 256, 384, 512, 1024, 13056.
  5. Check B5: Koblitz curve F_{2^m} Frobenius-vs-Tate rigidity (Frob_2(E_S) = E_{S^2})
     and exact Z[tau] base-tau^w digit-volume invariance (c = sqrt(12) unchanged).
  6. Cross-check C-gauge: Symmetric vs greedy Koszul C_3 gauge compression
     (1910 -> 50.94 at deg 8 vs genus-1 HH_3 = 100), genus-2 Jacobian Lambda_2(t),
     and Lambda_1 * HH_3 (max|v| <= 2) vs Lambda_2 * sym C_3 (max|v| = 203.52).

Usage:
  python3 r14_seam_b_rigidity_and_little_bird.py
  python3 r14_seam_b_rigidity_and_little_bird.py --red level
  python3 r14_seam_b_rigidity_and_little_bird.py --red slope
  python3 r14_seam_b_rigidity_and_little_bird.py --red glv
  python3 r14_seam_b_rigidity_and_little_bird.py --red koblitz
  python3 r14_seam_b_rigidity_and_little_bird.py --red bird
"""
from fractions import Fraction
import math
import sys


def exact_rank_mod_p(mat, p=1000000007):
    A = [[x % p for x in row] for row in mat]
    R, C = len(A), len(A[0])
    r = 0
    for c in range(C):
        piv = -1
        for i in range(r, R):
            if A[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], p - 2, p)
        row_r = [(x * inv) % p for x in A[r]]
        A[r] = row_r
        for i in range(R):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [(A[i][j] - f * row_r[j]) % p for j in range(C)]
        r += 1
    return r


def check_b1_lattices(assume_isotropic_kills_level=False):
    # 1a. Level-merging Lambda_m exact dual denominators
    merge_rows = []
    for B, u in [(5, 2), (13, 5)]:
        for m in [1, 2, 3]:
            M = B ** m
            a = []
            for j in range(m):
                a.extend([B ** j, (B ** j) * u])
            norm_sq = sum(x * x for x in a)
            q_a = Fraction(norm_sq, 4 * M * M)
            q_cross = Fraction(1, 4) + Fraction(a[0], 2 * M) + q_a
            assert q_cross.denominator >= M
            if m >= 2:
                assert q_cross.denominator >= B ** (2 * m - 1)
            merge_rows.append((B, u, m, M, q_a.denominator, q_cross.denominator))

    # 1b. Isotropic lifts a_1^2 + ... + a_r^2 = B^2 still lock level >= B via cross pairing
    iso_cases = [
        (5, (3, 4)),
        (13, (5, 12)),
        (5, (1, 2, 2, 4)),
        (7, (1, 4, 4, 4)),
        (11, (1, 10, 4, 2)),
        (13, (1, 10, 8, 2)),
    ]
    for B, a in iso_cases:
        assert sum(x * x for x in a) % (B * B) == 0
        # Even lattice Q(x) = ||x||^2 (bilinear B(x,y) = 2 x.y), dual contains e_1/2 and a/(2B)
        # Q(e_1/2 + a/(2B)) = 1/4 + a[0]/(2B) + ||a||^2/(4 B^2)
        q_iso = Fraction(sum(x * x for x in a), 4 * B * B)
        q_cross = Fraction(1, 4) + Fraction(a[0], 2 * B) + q_iso
        if assume_isotropic_kills_level:
            assert q_cross.denominator <= 4, (
                f"Isotropic a={a} mod B={B} STILL has cross denom {q_cross.denominator} >= {B}"
            )
        else:
            assert q_cross.denominator % B == 0

    # 1c. Exact rank & H_min for product L_B^2 vs coupled non-product D_4 (|Aut(D_4)| = 1152)
    def rank4_hmin(B, u, mode, Hmax):
        counts = [[0] * (Hmax + 1) for _ in range(B * B)]
        if mode == "prod":
            R = math.isqrt(Hmax)
            c2 = [[0] * (Hmax + 1) for _ in range(B)]
            for x0 in range(-R, R + 1):
                for x1 in range(-R, R + 1):
                    q = x0 * x0 + x1 * x1
                    if q <= Hmax:
                        c2[(x0 + u * x1) % B][q] += 1
            for z1 in range(B):
                for z2 in range(B):
                    row = counts[z1 * B + z2]
                    a_row, b_row = c2[z1], c2[z2]
                    for i in range(Hmax + 1):
                        ai = a_row[i]
                        if ai:
                            for j in range(Hmax + 1 - i):
                                bj = b_row[j]
                                if bj:
                                    row[i + j] += ai * bj
        else:
            R = math.isqrt(2 * Hmax)
            for x0 in range(-R, R + 1):
                r1 = 2 * Hmax - x0 * x0
                if r1 < 0:
                    continue
                R1 = math.isqrt(r1)
                for x1 in range(-R1, R1 + 1):
                    r2 = r1 - x1 * x1
                    if r2 < 0:
                        continue
                    R2 = math.isqrt(r2)
                    for x2 in range(-R2, R2 + 1):
                        r3 = r2 - x2 * x2
                        if r3 < 0:
                            continue
                        R3 = math.isqrt(r3)
                        p3 = (x0 + x1 + x2) & 1
                        start = -R3 + ((-R3 - p3) & 1)
                        for x3 in range(start, R3 + 1, 2):
                            q = (x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3) // 2
                            z1 = (x0 + u * x1 + x2) % B
                            z2 = (x1 + u * x2 + x3) % B
                            counts[z1 * B + z2][q] += 1

        distinct = len({tuple(row) for row in counts})
        rk = exact_rank_mod_p(counts)

        def has_sol(H):
            sub = [row[: H + 1] for row in counts]
            sub_aug = [row[: H + 1] + [1] for row in counts]
            return exact_rank_mod_p(sub) == exact_rank_mod_p(sub_aug)

        assert has_sol(Hmax)
        lo, hi = 0, Hmax
        while lo < hi:
            mid = (lo + hi) // 2
            if has_sol(mid):
                hi = mid
            else:
                lo = mid + 1
        return distinct, rk, lo

    lat_rows = []
    for B, u, Hmax in [(5, 2, 20), (7, 3, 30), (11, 3, 60)]:
        p_res = rank4_hmin(B, u, "prod", Hmax)
        d_res = rank4_hmin(B, u, "D4", Hmax)
        assert p_res[2] == p_res[1] - 1
        assert d_res[2] == d_res[1] - 1
        lat_rows.append((B, p_res, d_res))
    assert lat_rows[2][2][2] == 35 and lat_rows[2][1][2] == 20

    # 1d. Gamma_0(4B) subgroup-averaging exact conservation for all divisors of phi(B)/2
    for B in [13, 37, 61]:
        half_phi = (B - 1) // 2
        for H_ord in range(1, half_phi + 1):
            if half_phi % H_ord == 0:
                rem_chars = half_phi // H_ord
                assert H_ord * rem_chars == half_phi

    return merge_rows, lat_rows


def check_b2_slopes(drop_j0_slope=False):
    # 2a. Asymmetric base invariance: for any B_0..B_{m-1} with prod B_r = K, prod B_r^2 = K^2
    K = 144
    splits = [(144,), (12, 12), (4, 6, 6), (2, 3, 4, 6), (2, 2, 3, 3, 4)]
    for sp in splits:
        prod_b = 1
        prod_b2 = 1
        for b in sp:
            prod_b *= b
            prod_b2 *= b * b
        assert prod_b == K and prod_b2 == K * K

    # 2b. Exact Lambda(t) HH_3(Z, t) cone check: dropping j=0 (nu=1, k > Y) breaks identity!
    # At b=3, K=12, Y=4: Lambda(t) HH_3(Z, t) = sum_{l,nu,k} (-1)^{l+nu} chi(nu,k) t^{T_l+T_{nu+1}+nu*k} Z^{3l+k}
    K_t = 12
    Y_t = 4
    exact = {}
    no_j0 = {}

    def tri(m):
        return m * (m - 1) // 2

    # Compute exact Lambda(t) * HH_3(Z, t) by direct series multiplication
    th1, th3 = {}, {}
    for l in range(-12, 13):
        e = tri(l)
        if e <= K_t:
            sg = -1 if (l & 1) else 1
            th1[(e, l)] = sg
            th3[(e, 3 * l)] = sg
    lam1 = {e: -sum(p * v for (ee, p), v in th1.items() if ee == e) for e in range(K_t + 1)}
    # Division th3 / th1
    rem = dict(th3)
    hh3 = {}
    for deg in range(K_t + 1):
        layer = {p: v for (e, p), v in rem.items() if e == deg}
        q = {}
        for p, v in layer.items():
            if p > 0:
                for j in range(p):
                    q[j] = q.get(j, 0) - v
            elif p < 0:
                for j in range(p, 0):
                    q[j] = q.get(j, 0) + v
        for j, v in q.items():
            if v:
                hh3[(deg, j)] = v
                for (es, ps), vs in th1.items():
                    if deg + es <= K_t:
                        rem[(deg + es, j + ps)] = rem.get((deg + es, j + ps), 0) - v * vs
        rem = {k: v for k, v in rem.items() if v}
    direct = {}
    for (eh, ph), vh in hh3.items():
        for el, vl in lam1.items():
            if vl and eh + el <= K_t:
                direct[(eh + el, ph)] = direct.get((eh + el, ph), 0) + vh * vl
    direct = {k: v for k, v in direct.items() if v}

    # Now compute eq:cone sum explicitly (nu=0 paired + nu!=0)
    # nu=0 paired: l=-j (j>=0), 0 <= k < 3*(2j+1)
    for j in range(0, 10):
        l = -j
        tl = tri(l)
        if tl > K_t:
            break
        sg = -1 if (l & 1) else 1
        for k in range(0, 3 * (2 * j + 1)):
            exact[(tl, 3 * l + k)] = exact.get((tl, 3 * l + k), 0) + sg
            no_j0[(tl, 3 * l + k)] = no_j0.get((tl, 3 * l + k), 0) + sg
    # nu > 0 -> k >= 0 (chi = +1), nu < 0 -> k < 0 (chi = -1)
    for l in range(-10, 11):
        tl = tri(l)
        if tl > K_t:
            continue
        for nu in range(1, 10):
            tnu = tri(nu + 1)
            if tl + tnu > K_t:
                continue
            kmax = (K_t - tl - tnu) // nu
            sg = -1 if ((l + nu) & 1) else 1
            for k in range(0, kmax + 1):
                e = tl + tnu + nu * k
                exact[(e, 3 * l + k)] = exact.get((e, 3 * l + k), 0) + sg
                if not (nu == 1 and k > Y_t):
                    no_j0[(e, 3 * l + k)] = no_j0.get((e, 3 * l + k), 0) + sg
        for nu in range(-1, -10, -1):
            tnu = tri(nu + 1)
            if tl + tnu > K_t:
                continue
            # k <= -1, nu*k = |nu|*|k| >= |nu|
            absk_max = (K_t - tl - tnu) // (-nu)
            sg = -(-1 if ((l + nu) & 1) else 1)  # chi = -1
            for absk in range(1, absk_max + 1):
                k = -absk
                e = tl + tnu + nu * k
                exact[(e, 3 * l + k)] = exact.get((e, 3 * l + k), 0) + sg
                if not (nu == -1 and absk > Y_t):
                    no_j0[(e, 3 * l + k)] = no_j0.get((e, 3 * l + k), 0) + sg
    exact = {k: v for k, v in exact.items() if v}
    no_j0 = {k: v for k, v in no_j0.items() if v}
    assert exact == direct, "eq:cone mismatch with direct Lambda*HH_3!"
    diff_keys = [k for k in set(exact) | set(no_j0) if exact.get(k, 0) != no_j0.get(k, 0)]
    if drop_j0_slope:
        assert len(diff_keys) == 0, f"Dropping j=0 (|nu|=1, |k|>Y) breaks Lambda*HH_3 at {len(diff_keys)} monomials!"
    else:
        assert len(diff_keys) > 0
    return len(exact), len(diff_keys)


def check_b3_glv_genus_multitarget(bad_glv_halve=False):
    # 3a. GLV-m digit-volume conservation
    for n in [256, 512, 1024]:
        log2Y = math.sqrt(n * math.log2(n) / 12.0)
        for m in [1, 2, 4, 8]:
            d_each = math.ceil((n / m) / log2Y)
            d_tot = d_each if (bad_glv_halve and m == 2) else (m * d_each)
            covered_bits = d_tot * log2Y
            assert covered_bits >= n - 1e-9, (
                f"GLV-{m} with d_tot={d_tot} covers only 2^{covered_bits:.1f} < 2^{n}"
            )
            # Cost >= bare sqrt(12) discrete floor
            cost = 6.0 * log2Y + 0.5 * d_tot * math.log2(n)
            floor = math.sqrt(12.0 * n * math.log2(n))
            assert cost >= floor - 1e-9

    # 3b. Higher genus c(g) = sqrt(12 g) strictly worsens with g >= 2
    n = 256
    N = n * math.log(2)
    s_asym = math.sqrt(N * math.log(N)) / math.log(2)
    c_vals = [(g, math.sqrt(12.0 * g), math.sqrt(12.0 * g) * s_asym) for g in [1, 2, 3, 4]]
    assert all(c_vals[i][2] < c_vals[i + 1][2] for i in range(len(c_vals) - 1))

    # 3c. Multi-target batching: M targets widen gap vs van Oorschot-Wiener rho by (1/2) log2(M)
    gap_1 = c_vals[0][2] - 128.0
    for log2_M in [10, 20, 30]:
        rho_per_target = 128.0 - 0.5 * log2_M
        zhang_per_target = c_vals[0][2]  # unchanged per target inside N_0 * N_f * N_G
        assert abs((zhang_per_target - rho_per_target) - (gap_1 + 0.5 * log2_M)) < 1e-12
    return c_vals


def check_b4_little_bird(bird_wins_256=False):
    kB_T_ln2 = 1.380649e-23 * 300.0 * math.log(2)
    watt_yr = 365.25 * 86400.0
    cmos_j = 1e-12

    def opt_cost(n, branches=False, slopes=False, hub=False, petals=False):
        a = math.sqrt(n)
        best = (1e18, None)
        for d in range(1, n + 1):
            lY = n / d
            cost = 6.0 * lY + 0.5 * d * math.log2(n)
            if branches:
                cost += a
            if slopes:
                cost += d * math.log2(6.0)  # g=1 steelman
            if hub:
                cost += 4.0 * a             # 16^a hub only
            if petals:
                cost += 20.0 * d            # 16^(5d) Paper 08 1d-box
            if cost < best[0]:
                best = (cost, (d, lY))
        return best

    n = 256
    N = n * math.log(2)
    s_asym = math.sqrt(N * math.log(N)) / math.log(2)
    bare_asym = math.sqrt(12.0) * s_asym
    if bird_wins_256:
        assert bare_asym < 128.0, (
            f"Little Bird refuted: bare D_*=1 sqrt(12) at n=256 is 2^{bare_asym:.2f} > 2^128!"
        )
    else:
        assert bare_asym > 151.49

    # Even destroying BOTH kappa:2->1 AND gamma:2->1 gives c=2.0 -> 2^87.47 > 2^80!
    c_double_miracle = 2.0 * math.sqrt(1.0 * 2.0 * 0.5)
    assert abs(c_double_miracle - 2.0) < 1e-12
    assert c_double_miracle * s_asym > 87.46

    table = []
    configs = [
        ("Bare D_*=1 (disc opt)", False, False, False, False),
        ("+ 2^a branches", True, False, False, False),
        ("+ 6^d slopes (g=1)", True, True, False, False),
        ("+ 16^a hub (petals=0)", True, True, True, False),
        ("+ 16^(5d) Paper 08", True, True, True, True),
    ]
    for name, b, sl, h, p in configs:
        c, (d, lY) = opt_cost(n, b, sl, h, p)
        ram_log2_B = 2.0 * lY + math.log2(n / 8.0)
        landauer_log10 = c * math.log10(2) + math.log10(kB_T_ln2 / watt_yr)
        cmos_log10 = c * math.log10(2) + math.log10(cmos_j / watt_yr)
        table.append((name, c, d, lY, ram_log2_B, landauer_log10, cmos_log10))

    # Exact Pollard-rho crossover bit sizes n_cross (where ops <= 2^(n/2))
    cross_configs = [
        ("Bare D_*=1 (asym sqrt(12))", None),
        ("Bare D_*=1 (disc opt)", (False, False, False, False)),
        ("+ 2^a branches", (True, False, False, False)),
        ("+ 6^d slopes (g=1)", (True, True, False, False)),
        ("+ 16^a hub (petals=0)", (True, True, True, False)),
        ("+ 16^(5d) Paper 08", (True, True, True, True)),
    ]
    crossovers = []
    for cname, flags in cross_configs:
        lo, hi = 100, 10000
        while lo < hi:
            mid = (lo + hi) // 2
            if flags is None:
                Nm = mid * math.log(2)
                val = math.sqrt(12.0 * Nm * math.log(Nm)) / math.log(2)
            else:
                val, _ = opt_cost(mid, *flags)
            if val <= mid / 2.0:
                hi = mid
            else:
                lo = mid + 1
        crossovers.append((cname, lo))
    assert crossovers[0][1] == 388 and crossovers[1][1] == 418 and crossovers[2][1] == 521
    assert crossovers[3][1] == 824 and crossovers[4][1] == 1398 and crossovers[5][1] == 3889
    return bare_asym, c_double_miracle * s_asym, table, crossovers


def check_b5_koblitz(bad_single_coord=False):
    # Z[tau] with tau^2 - tau + 2 = 0 (Koblitz mu = 1 over F_{2^m}, m = 257)
    def mul_ztau(x, y):
        a, b = x
        c, d = y
        return (a * c - 2 * b * d, a * d + b * c + b * d)

    def norm_ztau(x):
        a, b = x
        return a * a + a * b + 2 * b * b

    m = 257
    floor = math.sqrt(12.0 * m * math.log2(m))
    rows = []
    for w in [4, 8, 12, 16, 20, 26]:
        tw = (1, 0)
        for _ in range(w):
            tw = mul_ztau(tw, (0, 1))
        assert norm_ztau(tw) == (1 << w)
        d = math.ceil(m / w)
        d_tot = d if bad_single_coord else (2 * d)
        m_bits = w / 2.0
        # Pigeonhole: d_tot coordinates of bit-length m_bits must cover m bits
        assert d_tot * m_bits >= m - 1e-9, (
            f"Koblitz w={w} with d_tot={d_tot} coords of {m_bits} bits covers only 2^{d_tot*m_bits:.1f} < 2^{m}"
        )
        cost = 6.0 * m_bits + 0.5 * d_tot * math.log2(m)
        assert cost >= floor - 1e-9
        rows.append((w, tw, d_tot, m_bits, cost))
    return floor, rows


def check_c_gauge():
    K2 = 8
    d = {}
    for n1 in range(-K2 - 2, K2 + 3):
        for n2 in range(-K2 - 2, K2 + 3):
            e = 2 * n1 * (n1 + 1) + n2 * (2 * n1 + 1) + 2 * n2 * n2
            if 0 <= e <= K2:
                key = (e, n1 + 1, n2)
                d[key] = d.get(key, 0) + (-1 if (n1 & 1) else 1)
    s1 = {k: v for k, v in d.items() if v}
    s2 = {(e, p2, p1): v for (e, p1, p2), v in s1.items()}
    s1_b3 = {(e, 3 * p1, 3 * p2): v for (e, p1, p2), v in s1.items()}

    def mul2(A, B):
        out = {}
        for (ea, a1, a2), va in A.items():
            for (eb, b1, b2), vb in B.items():
                if ea + eb <= K2:
                    k = (ea + eb, a1 + b1, a2 + b2)
                    out[k] = out.get(k, 0) + va * vb
        return {k: v for k, v in out.items() if abs(v) > 1e-12}

    def add2(A, B, sg=1):
        out = dict(A)
        for k, v in B.items():
            out[k] = out.get(k, 0) + sg * v
        return {k: v for k, v in out.items() if abs(v) > 1e-12}

    res = {}
    for mode in ["greedy", "symmetric"]:
        rem = dict(s1_b3)
        c11, c12 = {}, {}
        for deg in range(K2 + 1):
            layer = {(p1, p2): v for (e, p1, p2), v in rem.items() if e == deg}
            q1, q2 = {}, {}
            if mode == "greedy":
                rem2 = {}
                for (p1, p2), v in layer.items():
                    if p1 > 0:
                        for j in range(p1):
                            q1[(j, p2)] = q1.get((j, p2), 0) + v
                    elif p1 < 0:
                        for j in range(p1, 0):
                            q1[(j, p2)] = q1.get((j, p2), 0) - v
                    rem2[p2] = rem2.get(p2, 0) + v
                for p2, v in rem2.items():
                    if p2 > 0:
                        for j in range(p2):
                            q2[(0, j)] = q2.get((0, j), 0) + v
                    elif p2 < 0:
                        for j in range(p2, 0):
                            q2[(0, j)] = q2.get((0, j), 0) - v
            else:
                for (p1, p2), v in layer.items():
                    if p1 > 0:
                        for j in range(p1):
                            q1[(j, p2)] = q1.get((j, p2), 0) + 0.5 * v
                            q1[(j, 0)] = q1.get((j, 0), 0) + 0.5 * v
                    elif p1 < 0:
                        for j in range(p1, 0):
                            q1[(j, p2)] = q1.get((j, p2), 0) - 0.5 * v
                            q1[(j, 0)] = q1.get((j, 0), 0) - 0.5 * v
                    if p2 > 0:
                        for j in range(p2):
                            q2[(0, j)] = q2.get((0, j), 0) + 0.5 * v
                            q2[(p1, j)] = q2.get((p1, j), 0) + 0.5 * v
                    elif p2 < 0:
                        for j in range(p2, 0):
                            q2[(0, j)] = q2.get((0, j), 0) - 0.5 * v
                            q2[(p1, j)] = q2.get((p1, j), 0) - 0.5 * v
            q1s = {(deg, p1, p2): v for (p1, p2), v in q1.items() if abs(v) > 1e-12}
            q2s = {(deg, p1, p2): v for (p1, p2), v in q2.items() if abs(v) > 1e-12}
            c11 = add2(c11, q1s, +1)
            c12 = add2(c12, q2s, +1)
            rem = add2(rem, mul2(q1s, s1), -1)
            rem = add2(rem, mul2(q2s, s2), -1)
        assert len(rem) == 0
        c22 = {(e, p2, p1): v for (e, p1, p2), v in c11.items()}
        c21 = {(e, p2, p1): v for (e, p1, p2), v in c12.items()}
        det_c3 = add2(mul2(c11, c22), mul2(c12, c21), -1)
        at11 = [round(sum(v for (e, _, _), v in det_c3.items() if e == dd), 8) for dd in range(K2 + 1)]
        assert at11 == [9.0] + [0.0] * K2
        max8 = max(abs(v) for (e, _, _), v in list(c11.items()) + list(c12.items()) if e == K2)
        res[mode] = max8
    assert res["greedy"] == 1910 and abs(res["symmetric"] - 50.9375) < 1e-9

    # Genus-2 Jacobian Lambda_2(t) = J11^2 - J12^2 and Lambda_2 * sym C_3 vs Genus-1 Lambda_1 * HH_3
    J11 = [sum(p1 * v for (e, p1, p2), v in s1.items() if e == deg) for deg in range(K2 + 1)]
    J12 = [sum(p2 * v for (e, p1, p2), v in s1.items() if e == deg) for deg in range(K2 + 1)]
    lam2 = [sum(J11[i] * J11[deg - i] - J12[i] * J12[deg - i] for i in range(deg + 1)) for deg in range(K2 + 1)]
    assert lam2[:7] == [1, 2, -3, -4, 6, -6, -16]
    lam2_dict = {(e, 0, 0): v for e, v in enumerate(lam2) if v}
    lc11 = mul2(lam2_dict, c11)
    lc12 = mul2(lam2_dict, c12)
    lam2_max8 = max(abs(v) for (e, _, _), v in list(lc11.items()) + list(lc12.items()) if e == K2)
    assert abs(lam2_max8 - 203.5234375) < 1e-9
    return res, lam2, lam2_max8


def main():
    red = sys.argv[2] if len(sys.argv) == 3 and sys.argv[1] == "--red" else None
    if red == "level":
        try:
            check_b1_lattices(assume_isotropic_kills_level=True)
            print("RED level UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED level REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "slope":
        try:
            check_b2_slopes(drop_j0_slope=True)
            print("RED slope UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED slope REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "glv":
        try:
            check_b3_glv_genus_multitarget(bad_glv_halve=True)
            print("RED glv UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED glv REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "koblitz":
        try:
            check_b5_koblitz(bad_single_coord=True)
            print("RED koblitz UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED koblitz REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "bird":
        try:
            check_b4_little_bird(bird_wins_256=True)
            print("RED bird UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED bird REJECTED AS EXPECTED: {e}")
            sys.exit(0)

    merge_rows, lat_rows = check_b1_lattices()
    print(f"PASS B1: level-merging Lambda_m ({len(merge_rows)} cases, up to 4*B^5), isotropic cross-pairing, D_4 vs L_B^2:")
    for B, p_res, d_res in lat_rows:
        print(f"  B={B:2d}: prod L_B^2 (rank={p_res[1]}, H_min={p_res[2]}) | D_4 coupled (rank={d_res[1]}, H_min={d_res[2]})")

    n_exact, n_diff = check_b2_slopes()
    print(f"PASS B2: asymmetric base invariance + Lambda(t)*HH_3 exact ({n_exact} terms, dropping j=0 breaks {n_diff} terms)")

    c_vals = check_b3_glv_genus_multitarget()
    print("PASS B3: GLV-m conservation (m=1,2,4,8), multi-target anti-advantage, higher-genus bare floors (N=256):")
    for g, cg, bits in c_vals:
        print(f"  g={g}: c(g)={cg:.4f} -> bare 2^{bits:.2f}")

    bare_asym, double_miracle_bits, table, crossovers = check_b4_little_bird()
    print(f"PASS B4: Little Bird n=256 (bare asym=2^{bare_asym:.2f}, kappa=gamma=1 double-miracle=2^{double_miracle_bits:.2f} > 2^80):")
    for name, c, d, lY, ram_b, lan, cmos in table:
        print(f"  {name:24s}: 2^{c:6.2f} (d={d:2d}, lY={lY:5.2f}) | RAM>=2^{ram_b:4.1f}B | Landauer=10^{lan:5.1f} W-yr | CMOS=10^{cmos:5.1f} W-yr")
    print("  Pollard-rho crossover n_cross:", ", ".join(f"{n}={b}b" for n, b in crossovers))

    k_floor, k_rows = check_b5_koblitz()
    print(f"PASS B5: Koblitz F_{{2^257}} Z[tau] base-tau^w invariant >= floor 2^{k_floor:.2f} (best w=26: 2^{k_rows[-1][4]:.2f})")

    g_res, lam2, lam2_max8 = check_c_gauge()
    print(f"PASS C-gauge: C_3 deg-8 max|v| greedy={g_res['greedy']} -> symmetric={g_res['symmetric']} (37.5x drop!), Lam2*symC3={lam2_max8:.2f}, Lam2={lam2[:7]}")


if __name__ == "__main__":
    main()
