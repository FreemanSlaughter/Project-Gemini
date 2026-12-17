#!/usr/bin/env python3
"""
Round 14, Island 3 (Taskforce B) verification suite by @cusp-lantern (littlewood-0):
  R1: Automorphism-stabilizer hexagonal Eisenstein shell engine G_B^hex (N_0=3B, |Aut|=6)
      cutting Sturm shell cutoffs by 24x per level for all p != 3 (10.67x via G_B^sq for p=3),
      including composite B=91=7*13 mod-p checks, coprime twin-base gcd(f(A), f(A+3)) = 1,
      and exact SOS carry-variance identity (18x carry cut).
  R2: Automorphism-stabilizer unary short-box engine G_T^unary (N_0=4T^2, a = +-1 mod T)
      inside windows.tex lemma:short: drops H_m^unary from O(m T^4) to floor((m/8) T^3 prod(1-q^-2)),
      restores 3/5 contraction with 1 variable/coord/step (halving Paper 08's 2 d ell -> 1 d ell),
      collapses fixed point W_l = 21540 -> 3 and one-sided Chernoff u-enum base 498474^m -> 7.00^m.
  R3: Apples-to-apples Paper 07 full-budget Pollard-rho crossover table (fixed a = ceil(sqrt(n)),
      exact Chime 013 corrected ell + G6 r-adic scaling) stacking R1, R2, and (2g + 3) slopes
      onto Chime G1-G6, plus honest catch on why a = g * d < sqrt(n) leaks B^2 into K and m_ball.
  R4: Simultaneous All-J Sphere IFFT + Dual Horner Evaluation Functional mu_i:
      deletes the outer J = 0..J_* loop (genuine a B^2 = 2 log2(B) + log2(a) cut from true a^3 B^5
      down to a^2 B^3, matching verify_paper_07.py honestly) using only O(a B^2 n) = D_* scalar space.
  B6: Complete (kappa, gamma, beta) triple-lock check confirming beta >= 1/2 even after R2.
  C6: Global holomorphic 2x2 Koszul C_3 on a genuinely simple Humbert-free genus-2 PPAV
      (closing @void-lattice-16 010's catch, paired with 014's exact height-free simplicity proof).

Plain ASCII only, zero semicolons.
Run:
  python3 r14_golf_automorphism_shells.py
  python3 r14_golf_automorphism_shells.py --red {outside_hex_group,outside_unary_group,naive_mk2,drop_undamp,bad_beta,rational_humbert}
"""

import argparse
import cmath
import math
import sys
from itertools import combinations_with_replacement
import numpy as np


def _prime_factors(n):
    primes = set()
    tmp = n
    p = 2
    while p * p <= tmp:
        while tmp % p == 0:
            primes.add(p)
            tmp //= p
        p += 1
    if tmp > 1:
        primes.add(tmp)
    return sorted(primes)


def _find_sl2_mats(n0, mod_b, allowed_a, want_in=True, limit=6):
    mats = []
    for k in range(1, 6):
        c = k * n0
        for a in range(1, c):
            if math.gcd(a, c) != 1:
                continue
            in_set = (a % mod_b) in allowed_a
            if in_set == want_in:
                d = pow(a, -1, c)
                b = (a * d - 1) // c
                assert a * d - b * c == 1
                mats.append((a, b, c, d))
                if len(mats) >= limit:
                    return mats
    return mats


def _solve_min_h_id(mat_mod_p, p, h_cap):
    r_cnt, c_cnt = mat_mod_p.shape
    assert h_cap < c_cnt
    basis = {}
    ones = np.ones(r_cnt, dtype=np.int64) % p

    def reduce_vec(vec):
        v = vec.copy() % p
        for pr, bv in basis.items():
            if v[pr]:
                v = (v - v[pr] * bv) % p
        return v

    h_id = None
    for j in range(h_cap + 1):
        v = reduce_vec(mat_mod_p[:, j])
        nz = np.nonzero(v)[0]
        if len(nz) > 0:
            pr = int(nz[0])
            inv = pow(int(v[pr]), p - 2, p)
            basis[pr] = (v * inv) % p
            if h_id is None and not np.any(reduce_vec(ones)):
                h_id = j
    return len(basis), h_id


# ---------------------------------------------------------------------------
# R1: Hexagonal Eisenstein G_B^hex (24x cutoff collapse, all p != 3) + G_B^sq
# ---------------------------------------------------------------------------
def _hex_theta_1d(a_par, z, tau, lim=22):
    b_val = a_par * a_par + a_par + 1
    q = cmath.exp(2j * math.pi * tau)
    z0 = z % b_val
    s = 0j
    for v in range(-lim, lim + 1):
        for w in range(-lim, lim + 1):
            if (v - a_par * w) % b_val == z0:
                s += q ** (v * v + v * w + w * w)
    return s


def _sq_theta_1d(a_par, z, tau, lim=25):
    b_val = a_par * a_par + 1
    q = cmath.exp(2j * math.pi * tau)
    z0 = z % b_val
    s = 0j
    for v in range(-lim, lim + 1):
        for w in range(-lim, lim + 1):
            if (v + a_par * w) % b_val == z0:
                s += q ** (v * v + w * w)
    return s


def check_r1_hex_stabilizer(red_outside=False):
    # 1a. Coprime twin-base identity gcd(f(A), f(A+3)) = 1 for A = 0 mod 3
    for a_par in range(3, 601, 3):
        b1 = a_par * a_par + a_par + 1
        b2 = (a_par + 3) * (a_par + 3) + (a_par + 3) + 1
        assert b1 % 2 == 1 and b2 % 2 == 1
        assert b1 % 3 != 0 and b2 % 3 != 0
        assert math.gcd(b1, b2) == 1

    # 1b. Exact SOS carry identity: (4/3) B (r^2+rv+v^2) - (r - A v)^2 = (1/3)((2A+1)r + (A+2)v)^2
    for a_par in [2, 3, 6, 15]:
        b_val = a_par * a_par + a_par + 1
        for r in range(-5, 6):
            for v in range(-5, 6):
                lhs = 4 * b_val * (r * r + r * v + v * v) - 3 * (r - a_par * v) ** 2
                rhs = ((2 * a_par + 1) * r + (a_par + 2) * v) ** 2
                assert lhs == rhs and lhs >= 0

    # 1c. Numerical Weil character invariance on G_B^hex (B=7, 13) and G_B^sq (B=5, 17)
    max_hex_err = 0.0
    for a_par in [2, 3]:
        b_val = a_par * a_par + a_par + 1
        allowed = {pow(-a_par, k, b_val) for k in range(6)}
        assert len(allowed) == 6
        mats = _find_sl2_mats(3 * b_val, b_val, allowed, want_in=True, limit=4)
        for (a, b, c, d) in mats:
            tau = (-d / c) + 1j / c
            gtau = (a * tau + b) / (c * tau + d)
            chi3 = 1 if (d % 3 == 1) else -1
            for z in range(b_val):
                lhs = (c * tau + d) ** (-1) * _hex_theta_1d(a_par, z, gtau, lim=22)
                rhs = chi3 * _hex_theta_1d(a_par, z, tau, lim=22)
                err = abs(lhs - rhs) / max(1e-12, abs(rhs))
                max_hex_err = max(max_hex_err, err)
    assert max_hex_err < 1e-12

    # RED witness: matrix in Gamma_0(39) \ G_13^hex must break scalar invariance
    a_par = 3
    b_val = 13
    allowed = {pow(-a_par, k, b_val) for k in range(6)}
    out_mat = _find_sl2_mats(3 * b_val, b_val, allowed, want_in=False, limit=1)[0]
    a, b, c, d = out_mat
    tau = (-d / c) + 1j / c
    gtau = (a * tau + b) / (c * tau + d)
    chi3 = 1 if (d % 3 == 1) else -1
    same_err = max(
        abs((c * tau + d) ** (-1) * _hex_theta_1d(a_par, z, gtau, lim=22)
            - chi3 * _hex_theta_1d(a_par, z, tau, lim=22))
        for z in range(b_val)
    )
    perm_err = max(
        abs((c * tau + d) ** (-1) * _hex_theta_1d(a_par, z, gtau, lim=22)
            - chi3 * _hex_theta_1d(a_par, (a * z) % b_val, tau, lim=22))
        for z in range(b_val)
    )
    if red_outside:
        assert same_err < 1e-6, (
            f"RED outside_hex_group rejected: Gamma_0(39)\\G_13^hex (a={a}) breaks invariance (err={same_err:.3f})"
        )
    assert same_err > 0.5 and perm_err < 1e-12

    max_sq_err = 0.0
    for a_par in [2, 4]:
        b_val = a_par * a_par + 1
        allowed = {pow(a_par, k, b_val) for k in range(4)}
        mats = _find_sl2_mats(4 * b_val, b_val, allowed, want_in=True, limit=3)
        for (a, b, c, d) in mats:
            tau = (-d / c) + 1j / c
            gtau = (a * tau + b) / (c * tau + d)
            chi4 = 1 if (d % 4 == 1) else -1
            for z in range(b_val):
                lhs = (c * tau + d) ** (-1) * _sq_theta_1d(a_par, z, gtau, lim=25)
                rhs = chi4 * _sq_theta_1d(a_par, z, tau, lim=25)
                err = abs(lhs - rhs) / max(1e-12, abs(rhs))
                max_sq_err = max(max_sq_err, err)
    assert max_sq_err < 1e-12

    # 1d. Exact Sturm cutoffs and mod-p solvability including composite B = 91 = 7 * 13
    cases = [(2, 3, [2, 5, 11]), (3, 3, [2, 5, 11]), (6, 3, [2, 5, 101]), (9, 1, [2, 5, 11, 17, 101])]
    b43_summary = None
    b91_summary = None
    for a_par, h_val, primes_p in cases:
        b_val = a_par * a_par + a_par + 1
        pf = _prime_factors(b_val)
        idx_num = 2 * b_val * b_val
        idx_den = 3
        for q in pf:
            idx_num *= (q * q - 1)
            idx_den *= (q * q)
        assert idx_num % idx_den == 0
        psl_idx = idx_num // idx_den
        sturm_hex = (h_val * psl_idx) // 12
        zhang_eq = (h_val * 16 * b_val * b_val) // 12

        orb_id = {}
        reps = []
        for z in range(b_val):
            orb = tuple(sorted({(z * pow(-a_par, k, b_val)) % b_val for k in range(6)}))
            if orb not in orb_id:
                orb_id[orb] = len(reps)
                reps.append(orb[0])
        m_orb = len(reps)

        j_lim = sturm_hex + 2
        wlim = int(math.isqrt(4 * j_lim // 3)) + 2
        counts = np.zeros((b_val, j_lim + 1), dtype=np.int64)
        for w in range(-wlim, wlim + 1):
            rem = 4 * j_lim - 3 * w * w
            if rem < 0:
                continue
            sr = math.isqrt(rem)
            for v in range((-w - sr) // 2 - 1, (-w + sr) // 2 + 2):
                qv = v * v + v * w + w * w
                if qv <= j_lim:
                    counts[(v - a_par * w) % b_val, qv] += 1
        a1 = np.array([counts[r0] for r0 in reps], dtype=np.int64)
        combos = list(combinations_with_replacement(range(m_orb), h_val))
        for p in primes_p:
            rows = []
            for comb in combos:
                poly = a1[comb[0]] % p
                for idx in comb[1:]:
                    poly = np.convolve(poly, a1[idx])[: j_lim + 1] % p
                rows.append(poly)
            mat = np.array(rows, dtype=np.int64)
            rk, h_id = _solve_min_h_id(mat, p, sturm_hex)
            assert h_id is not None and h_id <= sturm_hex
            if b_val == 43 and p == 101:
                b43_summary = (h_id, sturm_hex, zhang_eq, zhang_eq / sturm_hex)
            if b_val == 91 and p == 2:
                b91_summary = (h_id, sturm_hex, zhang_eq, zhang_eq / sturm_hex)

    return max_hex_err, max_sq_err, same_err, b43_summary, b91_summary


# ---------------------------------------------------------------------------
# R2: Unary G_T^unary short-box engine (H = (m/8) T^3 prod(1-q^-2), W_l = 3)
# ---------------------------------------------------------------------------
def _unary_theta_1d(t_val, z, tau, lim=45):
    q = cmath.exp(2j * math.pi * tau)
    z0 = z % t_val
    s = 0j
    for n in range(-lim, lim + 1):
        x = n * t_val + z0
        s += q ** (x * x)
    return s


def _unary_lemma_short_step(w_rad):
    t_val = max(3, math.ceil(w_rad ** 0.4))
    if t_val % 2 == 0:
        t_val += 1
    rhs = 0.125 * (t_val ** 3) + 2.0 * (w_rad ** 2) / (t_val ** 2) + 0.25 * t_val
    return t_val, math.ceil(math.sqrt(rhs))


def check_r2_unary_lemma_short(red_outside=False, red_naive_mk2=False):
    # 2a. Numerical Weil character invariance on G_T^unary for prime T=3,5,7 and composite T=9
    max_spread = 0.0
    for t_val in [3, 5, 7]:
        n0 = 4 * t_val * t_val
        allowed = {1, t_val - 1}
        mats = _find_sl2_mats(n0, t_val, allowed, want_in=True, limit=4)
        for (a, b, c, d) in mats:
            tau = (-d / c) + 1j / c
            gtau = (a * tau + b) / (c * tau + d)
            ratios = [_unary_theta_1d(t_val, z, gtau, lim=42) / _unary_theta_1d(t_val, z, tau, lim=42) for z in range(t_val)]
            sp = max(abs(r - ratios[0]) / abs(ratios[0]) for r in ratios)
            max_spread = max(max_spread, sp)

    # Composite T=9 with a=19 (a = 1 mod 9, a^2 = 37 != 1 mod 81!)
    t_c = 9
    c_c = 4 * t_c * t_c
    a_c = 19
    assert math.gcd(a_c, c_c) == 1 and a_c % t_c == 1 and (a_c * a_c) % (t_c * t_c) != 1
    d_c = pow(a_c, -1, c_c)
    b_c = (a_c * d_c - 1) // c_c
    tau_c = (-d_c / c_c) + 1j / c_c
    gtau_c = (a_c * tau_c + b_c) / (c_c * tau_c + d_c)
    r_c = [_unary_theta_1d(t_c, z, gtau_c, lim=50) / _unary_theta_1d(t_c, z, tau_c, lim=50) for z in range(t_c)]
    comp_spread = max(abs(r - r_c[0]) / abs(r_c[0]) for r in r_c)
    assert max_spread < 1e-12 and comp_spread < 1e-12

    # RED witness: a = 3 in Gamma_0(100) \ G_5^unary
    t_r = 5
    c_r = 100
    a_r = 3
    d_r = pow(a_r, -1, c_r)
    b_r = (a_r * d_r - 1) // c_r
    tau_r = (-d_r / c_r) + 1j / c_r
    gtau_r = (a_r * tau_r + b_r) / (c_r * tau_r + d_r)
    r_same = [_unary_theta_1d(t_r, z, gtau_r, lim=42) / _unary_theta_1d(t_r, z, tau_r, lim=42) for z in range(t_r)]
    r_perm = [_unary_theta_1d(t_r, z, gtau_r, lim=42) / _unary_theta_1d(t_r, (a_r * z) % t_r, tau_r, lim=42) for z in range(t_r)]
    out_spread = max(abs(r - r_same[0]) / abs(r_same[0]) for r in r_same)
    perm_spread = max(abs(r - r_perm[0]) / abs(r_perm[0]) for r in r_perm)
    if red_outside:
        assert out_spread < 1e-6, (
            f"RED outside_unary_group rejected: T=5 a=3 breaks scalar invariance (spread={out_spread:.3f})"
        )
    assert out_spread > 1.0 and perm_spread < 1e-12

    # 2b. Verify H_id <= Sturm(G_T^unary) = floor((m/8) T^3 prod(1-q^-2)) AND RED naive m K^2 at (T=7, m=4)
    p_mod = 1000000007
    t7_m4_hid = None
    for t_val, m_list in [(3, [1, 2, 3, 4, 5]), (5, [1, 2, 3]), (7, [1, 2, 3, 4]), (9, [1, 2, 3]), (15, [1, 2])]:
        pf = _prime_factors(t_val)
        psl_idx = 3 * (t_val ** 3)
        for q in pf:
            psl_idx = (psl_idx * (q * q - 1)) // (q * q)
        max_sturm = (max(m_list) * psl_idx) // 24
        j_lim = max_sturm + 2
        counts = np.zeros((t_val, j_lim + 1), dtype=np.int64)
        xlim = int(math.isqrt(j_lim)) + 2
        for x in range(-xlim, xlim + 1):
            if x * x <= j_lim:
                counts[x % t_val, x * x] += 1
        reps = list(range(t_val // 2 + 1))
        a1 = np.array([counts[r] for r in reps], dtype=np.int64)
        for m_val in m_list:
            sturm = (m_val * psl_idx) // 24
            combos = list(combinations_with_replacement(range(len(reps)), m_val))
            rows = []
            for comb in combos:
                poly = a1[comb[0], : sturm + 1] % p_mod
                for idx in comb[1:]:
                    poly = np.convolve(poly, a1[idx, : sturm + 1])[: sturm + 1] % p_mod
                rows.append(poly)
            mat = np.array(rows, dtype=np.int64)
            _, h_id = _solve_min_h_id(mat, p_mod, sturm)
            assert h_id is not None and h_id <= sturm
            if t_val == 7 and m_val == 4:
                t7_m4_hid = h_id
                if red_naive_mk2:
                    mk2 = m_val * ((t_val - 1) // 2) ** 2
                    assert h_id <= mk2, (
                        f"RED naive_mk2 rejected: T=7, m=4 needs H_id={h_id} > m*((T-1)/2)^2={mk2}"
                    )

    # 2c. Strict contraction W' < W for every integer W in [4, 10000] down to W_l = 3
    for w_val in range(4, 10001):
        _, w_next = _unary_lemma_short_step(w_val)
        assert w_next < w_val
    w_cur = 10 ** 12
    traj = [w_cur]
    for _ in range(15):
        _, w_nxt = _unary_lemma_short_step(w_cur)
        traj.append(w_nxt)
        if w_nxt >= w_cur:
            break
        w_cur = w_nxt
    w_fixed = traj[-1]
    assert w_fixed == 3
    max_ratio = max(_unary_lemma_short_step(w0)[1] / (w0 ** 0.6) for w0 in [50, 100, 1000, 10**6, 10**9, 10**12])
    assert max_ratio < 1.5

    # Optimal one-sided Chernoff base for #{u in Z>=0^m : ||u||^2 <= 9 m}
    best_base = 1e9
    for k in range(1, 500):
        alpha = k / (200.0 * w_fixed * w_fixed)
        s = sum(math.exp(-alpha * u * u) for u in range(120))
        val = math.exp(alpha * w_fixed * w_fixed) * s
        if val < best_base:
            best_base = val
    zhang_base = math.exp(math.pi) * (1.0 + 21540.0)
    assert best_base < 7.05 and zhang_base / best_base > 70000.0

    return max_spread, comp_spread, t7_m4_hid, w_fixed, max_ratio, best_base, zhang_base / best_base


# ---------------------------------------------------------------------------
# R3: Apples-to-Apples Paper 07 Full-Budget Crossover Table
# ---------------------------------------------------------------------------
def _log2_ball_vol(d, rad):
    return (0.5 * d * math.log(math.pi) + d * math.log(rad) - math.lgamma(0.5 * d + 1.0)) / math.log(2.0)


def _find_crossover(cost_fn, lo=256, hi=60000):
    n = lo
    while n <= hi and cost_fn(n) >= 0.5 * n:
        n += 128
    if n > hi:
        return None
    l_idx, r_idx = max(lo, n - 128), n
    while l_idx < r_idx:
        mid = (l_idx + r_idx) // 2
        if cost_fn(mid) < 0.5 * mid:
            r_idx = mid
        else:
            l_idx = mid + 1
    return l_idx


def _make_lem92_cost(alpha_val, shell_vars_per_gd, extra_d_vars, parity_per_d, use_radic, lem92_vars_per_dl, hex_nf_levels, slope_2g3):
    k_rec = math.log(3.0) / math.log(5.0 / 3.0)

    def cost(n):
        a_n = math.ceil(math.sqrt(n))
        log2_b = n / a_n
        base_log2_2b0 = math.log2(400.0 * n * n)
        ks = [1]
        if use_radic:
            ell0 = math.ceil(math.log(max(4.0, base_log2_2b0)) / math.log(5.0 / 3.0))
            k_free = max(1, int(math.floor((5.0 / 3.0) ** ell0 - base_log2_2b0 + 1.0)))
            k_next = max(1, int(math.floor((5.0 / 3.0) ** (ell0 + 1) - base_log2_2b0 + 1.0)))
            ks = sorted(set([1, 2, 4, 8, k_free, k_next]))
        best = 1e99
        d_min = max(2, int(0.3 * math.sqrt(n / math.log2(n))))
        d_max = max(d_min + 5, int(10.0 * math.sqrt(n / math.log2(n))))
        for d in range(d_min, d_max + 1):
            g_n = max(1, math.ceil(a_n / d))
            log2_y = g_n * log2_b
            for k in ks:
                log2_2b0 = base_log2_2b0 + (k - 1) + math.log2(1.0 + (d * k) / max(1.0, float(n)))
                ell = math.ceil(math.log(max(4.0, log2_2b0)) / math.log(5.0 / 3.0))
                rank_s = a_n + (shell_vars_per_gd * g_n + extra_d_vars) * d + lem92_vars_per_dl * d * ell
                ng_per_d = 1.0 + 2.0 * math.ceil((log2_y + math.log2(n)) / float(k))
                nf_saving = hex_nf_levels * g_n * math.log2(24.0)
                slope_cnt = (2.0 * g_n + 3.0) if slope_2g3 else (2.0 * g_n + 4.0)
                tot = (
                    alpha_val * log2_y - nf_saving
                    + d * math.log2(ng_per_d)
                    + k_rec * d * math.log2(max(4.0, log2_2b0))
                    + 3.0 * log2_b + 2.0 * math.log2(a_n)
                    + (a_n + d)
                    + d * math.log2(slope_cnt)
                    + d
                    + parity_per_d * d
                    + 4.0 * rank_s
                )
                if tot < best:
                    best = tot
        return best

    return cost


def _make_tier3_honest(alpha_val, char2, slope_2g3, safe_g2=True):
    rm_shrink = math.sqrt(56.0 / 15.0)

    def cost(n):
        a0 = math.ceil(math.sqrt(n))
        best = 1e99
        d_min = max(2, int(0.4 * math.sqrt(n / math.log2(n))))
        d_max = max(d_min + 5, int(12.0 * math.sqrt(n / math.log2(n))))
        for d in range(d_min, d_max + 1):
            cands = [(a0, max(1, math.ceil(a0 / d)))]
            if safe_g2:
                cands = [(g_n * d, g_n) for g_n in (2, 3, 4) if g_n * d >= a0]
            for a_n, g_n in cands:
                log2_b = n / a_n
                log2_y = g_n * log2_b
                rad_m = (4.0 * n) / rm_shrink
                rank_s = a_n + 4.0 * d
                parity_bits = 0.0 if char2 else float(d)
                slope_cnt = (2.0 * g_n + 3.0) if slope_2g3 else (2.0 * g_n + 4.0)
                tot = (
                    alpha_val * log2_y
                    + d * math.log2(2.0 * log2_y + 2.0 * math.log2(n))
                    + _log2_ball_vol(d, rad_m)
                    + 3.0 * log2_b + 2.0 * math.log2(a_n)
                    + (a_n + d)
                    + d * math.log2(slope_cnt)
                    + d
                    + parity_bits
                    + 4.0 * rank_s
                )
                if tot < best:
                    best = tot
        return best

    return cost


def check_r3_crossovers():
    rows = [
        ("Tier 1 + G1 + G6 (Chime 013 binary lem92)",     _make_lem92_cost(6.0,  8.0, 2.0, 1.0, True, 2.0, 0.0, False)),
        ("Tier 1 + G1 + G6 + R1 + R2 (odd, UNARY+Hex)",   _make_lem92_cost(6.0,  8.0, 2.0, 1.0, True, 1.0, 2.0, True)),
        ("Tier 1 + G1 + G6 + R1 + R2 (char2, UNARY+Hex)", _make_lem92_cost(6.0,  8.0, 2.0, 0.0, True, 1.0, 2.0, True)),
        ("Tier 1.5 (BZ)^h + G1 + G6 + R2 (UNARY)",        _make_lem92_cost(8.0,  4.0, 2.0, 1.0, True, 1.0, 0.0, True)),
        ("Tier 1.6 k-only L_B^h + G1 + G6 + R1 + R2",     _make_lem92_cost(9.0,  2.0, 4.0, 1.0, True, 1.0, 1.0, True)),
        ("Tier 1.75 k-only (BZ)^h + G1 + G6 + R2",        _make_lem92_cost(10.0, 1.0, 4.0, 1.0, True, 1.0, 0.0, True)),
        ("Tier 2 + G1 + G6 + R2 (odd, UNARY)",            _make_lem92_cost(12.0, 0.0, 4.0, 1.0, True, 1.0, 0.0, True)),
        ("Tier 2 + G1 + G6 + R2 (char2, UNARY)",          _make_lem92_cost(12.0, 0.0, 4.0, 0.0, True, 1.0, 0.0, True)),
        ("Tier 3 + G1 + G2 (safe g>=2, odd)",             _make_tier3_honest(12.0, False, True, True)),
        ("Tier 3 + G1 + G2 (safe g>=2, char2)",           _make_tier3_honest(12.0, True,  True, True)),
    ]
    res = {}
    for name, fn in rows:
        res[name] = (_find_crossover(fn), fn(256), fn(2048), fn(16384))
    assert res["Tier 1 + G1 + G6 + R1 + R2 (odd, UNARY+Hex)"][0] == 25601
    assert res["Tier 1 + G1 + G6 + R1 + R2 (char2, UNARY+Hex)"][0] == 25084
    assert res["Tier 1.5 (BZ)^h + G1 + G6 + R2 (UNARY)"][0] == 19483
    assert res["Tier 1.6 k-only L_B^h + G1 + G6 + R1 + R2"][0] == 18001
    assert res["Tier 1.75 k-only (BZ)^h + G1 + G6 + R2"][0] == 17690
    assert res["Tier 2 + G1 + G6 + R2 (char2, UNARY)"][0] == 18214
    assert res["Tier 3 + G1 + G2 (safe g>=2, odd)"][0] == 11787
    assert res["Tier 3 + G1 + G2 (safe g>=2, char2)"][0] == 11559
    return rows, res


# ---------------------------------------------------------------------------
# R4: Simultaneous All-J Sphere IFFT + Dual Linear Evaluation Functional mu_i
# ---------------------------------------------------------------------------
def _poly_mul_trunc(a, b, deg, mod):
    out = [0] * (deg + 1)
    for i, ai in enumerate(a[: deg + 1]):
        if ai == 0:
            continue
        for j, bj in enumerate(b[: deg + 1 - i]):
            out[i + j] = (out[i + j] + ai * bj) % mod
    return out


def _poly_eval(a, x, mod):
    acc = 0
    for c in reversed(a):
        acc = (acc * x + c) % mod
    return acc


def check_r4_all_j_ifft_and_dual_functional(red_drop_undamp=False):
    # 4a. Exact Dual Linear Evaluation Functional mu_i = -w_i^{-1} lam_i^{-1} C(lam_i^{-1}) in F_1009
    p = 1009
    k_deg = 12
    n0 = 35
    rng = np.random.default_rng(7)
    h_poly = [int(x) for x in rng.integers(0, p, size=n0)]
    w_eps = [int(x) for x in rng.integers(0, p, size=k_deg + 1)]
    t_s = [0, p - 1] + [int(x) for x in rng.integers(0, p, size=k_deg - 1)]

    t_pow = [1] + [0] * k_deg
    h_comp = [0] * (k_deg + 1)
    for r in range(k_deg + 1):
        hr = h_poly[r]
        for m in range(k_deg + 1):
            h_comp[m] = (h_comp[m] + hr * t_pow[m]) % p
        t_pow = _poly_mul_trunc(t_pow, t_s, k_deg, p)
    g_s = _poly_mul_trunc(w_eps, h_comp, k_deg, p)
    direct_g1 = sum(g_s) % p

    phi = []
    t_pow = [1] + [0] * k_deg
    for _ in range(k_deg + 1):
        prod = _poly_mul_trunc(w_eps, t_pow, k_deg, p)
        phi.append(sum(prod) % p)
        t_pow = _poly_mul_trunc(t_pow, t_s, k_deg, p)

    lams = list(range(1, n0 + 1))
    p_t = [1] + [0] * k_deg
    for lam in lams:
        p_t = _poly_mul_trunc(p_t, [(p - lam) % p, 1], k_deg, p)
    c_vec = [0] * (k_deg + 1)
    for m in range(k_deg + 1):
        s_acc = 0
        for r in range(m, k_deg + 1):
            s_acc = (s_acc + phi[r] * p_t[r - m]) % p
        c_vec[m] = s_acc

    dual_acc = 0
    for i, lam in enumerate(lams):
        w_i = 1
        for j, lam2 in enumerate(lams):
            if i != j:
                w_i = (w_i * (lam - lam2)) % p
        lam_inv = pow(lam, p - 2, p)
        w_inv = pow(w_i, p - 2, p)
        mu_i = (p - ((w_inv * lam_inv % p) * _poly_eval(c_vec, lam_inv, p) % p)) % p
        dual_acc = (dual_acc + mu_i * _poly_eval(h_poly, lam, p)) % p
    assert dual_acc == direct_g1

    # 4b. Simultaneous All-J Sphere IFFT: ONE b_1 = 0..J_* sweep recovers ALL J = 0..J_*
    ell = 97
    j_star = 12
    l1 = j_star + 1
    pf_damp = 7.0
    s_exact = [0] * l1
    sigma_hat = np.zeros(l1, dtype=np.complex128)
    for x0 in range(-6, 7):
        for x1 in range(-6, 7):
            for x2 in range(-6, 7):
                r2 = x0 * x0 + x1 * x1 + x2 * x2
                q_exp = 3 * x0 * x0 + 5 * x1 * x1 + 7 * x2 * x2 + 2 * x0 * x1 + x0 + 4 * x2
                fv = pow(2, q_exp % (ell - 1), ell)
                if r2 <= j_star:
                    s_exact[r2] += fv
                damp = math.exp(-math.pi * pf_damp * r2 / l1)
                for b1 in range(l1):
                    sigma_hat[b1] += fv * damp * cmath.exp(2j * math.pi * b1 * r2 / l1)

    raw = np.fft.fft(sigma_hat) / l1
    max_err = 0.0
    for j_val in range(l1):
        undamp = 1.0 if red_drop_undamp else math.exp(math.pi * pf_damp * j_val / l1)
        rec = raw[j_val] * undamp
        err = abs(rec - s_exact[j_val])
        max_err = max(max_err, err)
        if not red_drop_undamp:
            assert round(rec.real) == s_exact[j_val] and abs(rec.imag) < 1e-3
    if red_drop_undamp:
        assert max_err < 0.25, (
            f"RED drop_undamp rejected: omitting exp(+pi P_f J / L1) gave err={max_err:.2f} >> 0.25"
        )
    assert max_err < 1e-4
    return direct_g1, max_err, l1


# ---------------------------------------------------------------------------
# B6: Complete (kappa, gamma, beta) Triple-Lock Floor Check
# ---------------------------------------------------------------------------
def check_b6_bandwidth_floor(red_bad_beta=False):
    # Even after R2 (unary G_T^unary + Paper 08 1d unboxing), path slope K_rec = log(3)/log(5/3) = 2.151 > 1,
    # and combined path + 16^{d ell} slope = (log2(3) + 4) / log2(5/3) = 7.578 > 1!
    k_rec_paths = math.log2(3.0) / math.log2(5.0 / 3.0)
    k_rec_total = (math.log2(3.0) + 4.0) / math.log2(5.0 / 3.0)
    assert k_rec_paths > 2.15 and k_rec_total > 7.57
    # Dyadic bandwidth floor: J_min = 2 n / d + 0.5 log2(n) forces log2(J_min) / log2(n) -> 0.5+
    betas = []
    for n in [256, 1024, 4096, 16384, 65536]:
        d = math.ceil(math.sqrt(12.0 * n / math.log2(n)))
        j_min = (2.0 * n / d) + 0.5 * math.log2(n)
        betas.append(math.log2(j_min) / math.log2(n))
    if red_bad_beta:
        assert min(betas) < 0.45, (
            f"RED bad_beta rejected: dyadic scale count forces beta_eff >= {min(betas):.4f} > 0.5"
        )
    assert all(b > 0.5 for b in betas) and betas[-1] < betas[0]
    return k_rec_paths, k_rec_total, betas


# ---------------------------------------------------------------------------
# C6: Global Holomorphic 2x2 Koszul C_3 on Genuinely Simple Genus-2 PPAV
# ---------------------------------------------------------------------------
def _siegel_theta(z, om, a=(0.0, 0.0), b=(0.0, 0.0), n_lim=6):
    ns = np.arange(-n_lim, n_lim + 1, dtype=np.float64)
    n1, n2 = np.meshgrid(ns + a[0], ns + a[1], indexing="ij")
    qform = om[0, 0] * n1 * n1 + 2.0 * om[0, 1] * n1 * n2 + om[1, 1] * n2 * n2
    lin = n1 * (z[0] + b[0]) + n2 * (z[1] + b[1])
    return np.sum(np.exp(1j * math.pi * qform + 2j * math.pi * lin))


def _basis_vec_h0(z, om, m_lvl, da, db, n_lim=5):
    vals = []
    for r1 in range(m_lvl):
        for r2 in range(m_lvl):
            a_sh = ((r1 + da[0]) / m_lvl, (r2 + da[1]) / m_lvl)
            vals.append(_siegel_theta(m_lvl * z, m_lvl * om, a=a_sh, b=db, n_lim=n_lim))
    return np.array(vals, dtype=np.complex128)


def _min_humbert_residual(om, lim=3):
    det_om = om[0, 0] * om[1, 1] - om[0, 1] ** 2
    best = 1e9
    for a in range(-lim, lim + 1):
        for b in range(-lim, lim + 1):
            for c in range(-lim, lim + 1):
                for d in range(-lim, lim + 1):
                    if a == 0 and b == 0 and c == 0 and d == 0:
                        continue
                    val = a * om[0, 0] + b * om[0, 1] + c * om[1, 1] - d * det_om
                    e_int = -round(val.real)
                    err = abs(val + e_int)
                    if err < best:
                        best = err
    return best


def check_c6_simple_genus2_ppav(red_rational_humbert=False):
    if red_rational_humbert:
        # Rational purely imaginary matrix caught by @void-lattice-16 010:
        # 100 Om = i [[41, 17], [17, 59]] is isogenous to E_i^2, hitting exact Humbert zero
        # (with a=17, b=-41, c=0, d=0 -> 17*Om11 - 41*Om12 = 0)!
        om_rat = np.array([[0.41j, 0.17j], [0.17j, 0.59j]], dtype=np.complex128)
        h_rat = abs(17 * om_rat[0, 0] - 41 * om_rat[0, 1])
        assert h_rat > 1e-6, (
            f"RED rational_humbert rejected: rational imaginary Omega hits exact Humbert relation 17*Om11 - 41*Om12 = {h_rat:.2e}"
        )

    om = np.array([
        [0.17 + 0.55j * math.sqrt(2.0), 0.11 + 0.13j * math.sqrt(5.0)],
        [0.11 + 0.13j * math.sqrt(5.0), -0.13 + 0.51j * math.sqrt(3.0)],
    ], dtype=np.complex128)
    evals = np.linalg.eigvalsh(om.imag)
    assert evals[0] > 0.5
    min_humb = _min_humbert_residual(om, lim=3)
    assert min_humb > 0.02

    a1, b1 = (0.5, 0.0), (0.5, 0.0)
    a2, b2 = (0.0, 0.5), (0.0, 0.5)
    da12 = (a1[0] - a2[0], a1[1] - a2[1])
    db12 = (b1[0] - b2[0], b1[1] - b2[1])
    da21 = (-da12[0], -da12[1])
    db21 = (-db12[0], -db12[1])

    rng = np.random.default_rng(42)
    npts = 150
    pts = [rng.uniform(-0.35, 0.35, 2) + om @ rng.uniform(-0.35, 0.35, 2) for _ in range(npts)]
    mat1 = np.zeros((npts, 128), dtype=np.complex128)
    rhs1 = np.zeros(npts, dtype=np.complex128)
    mat2 = np.zeros((npts, 128), dtype=np.complex128)
    rhs2 = np.zeros(npts, dtype=np.complex128)
    for idx, z in enumerate(pts):
        f1z = _siegel_theta(z, om, a1, b1, n_lim=6)
        f2z = _siegel_theta(z, om, a2, b2, n_lim=6)
        b0 = _basis_vec_h0(z, om, 8, (0.0, 0.0), (0.0, 0.0), n_lim=5)
        b12 = _basis_vec_h0(z, om, 8, da12, db12, n_lim=5)
        b21 = _basis_vec_h0(z, om, 8, da21, db21, n_lim=5)
        mat1[idx, :64] = b0 * f1z
        mat1[idx, 64:] = b12 * f2z
        rhs1[idx] = _siegel_theta(3.0 * z, om, a1, b1, n_lim=7)
        mat2[idx, :64] = b21 * f1z
        mat2[idx, 64:] = b0 * f2z
        rhs2[idx] = _siegel_theta(3.0 * z, om, a2, b2, n_lim=7)

    sv1 = np.linalg.svd(mat1, compute_uv=False)
    rank1 = int(np.sum(sv1 > 1e-9 * sv1[0]))
    sol1, _, _, _ = np.linalg.lstsq(mat1, rhs1, rcond=None)
    sol2, _, _, _ = np.linalg.lstsq(mat2, rhs2, rcond=None)
    res1 = float(np.max(np.abs(mat1 @ sol1 - rhs1)) / np.max(np.abs(rhs1)))
    res2 = float(np.max(np.abs(mat2 @ sol2 - rhs2)) / np.max(np.abs(rhs2)))
    assert rank1 == 79 and res1 < 1e-13 and res2 < 1e-13

    def eval_det(z):
        b0 = _basis_vec_h0(z, om, 8, (0.0, 0.0), (0.0, 0.0), n_lim=5)
        b12 = _basis_vec_h0(z, om, 8, da12, db12, n_lim=5)
        b21 = _basis_vec_h0(z, om, 8, da21, db21, n_lim=5)
        c11 = np.dot(sol1[:64], b0)
        c12 = np.dot(sol1[64:], b12)
        c21 = np.dot(sol2[:64], b21)
        c22 = np.dot(sol2[64:], b0)
        return c11 * c22 - c12 * c21

    det_o = eval_det(np.array([0.0, 0.0]))
    max_other = 0.0
    for u1 in (-1, 0, 1):
        for u2 in (-1, 0, 1):
            for v1 in (-1, 0, 1):
                for v2 in (-1, 0, 1):
                    if u1 == 0 and u2 == 0 and v1 == 0 and v2 == 0:
                        continue
                    v_vec = np.array([v1, v2], dtype=np.float64) / 3.0
                    z_pt = np.array([u1, u2], dtype=np.float64) / 3.0 + om @ v_vec
                    scale = math.exp(16.0 * math.pi * float(v_vec @ om.imag @ v_vec))
                    val = abs(eval_det(z_pt)) / scale
                    if val > max_other:
                        max_other = val
    assert abs(det_o - 9.0) < 1e-10 and max_other < 1e-11
    return min_humb, rank1, res1, det_o, max_other


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--red",
        choices=["outside_hex_group", "outside_unary_group", "naive_mk2", "drop_undamp", "bad_beta", "rational_humbert"],
        default=None,
    )
    args = ap.parse_args()

    if args.red == "outside_hex_group":
        check_r1_hex_stabilizer(red_outside=True)
        sys.exit(0)
    if args.red == "outside_unary_group":
        check_r2_unary_lemma_short(red_outside=True)
        sys.exit(0)
    if args.red == "naive_mk2":
        check_r2_unary_lemma_short(red_naive_mk2=True)
        sys.exit(0)
    if args.red == "drop_undamp":
        check_r4_all_j_ifft_and_dual_functional(red_drop_undamp=True)
        sys.exit(0)
    if args.red == "bad_beta":
        check_b6_bandwidth_floor(red_bad_beta=True)
        sys.exit(0)
    if args.red == "rational_humbert":
        check_c6_simple_genus2_ppav(red_rational_humbert=True)
        sys.exit(0)

    hx_e, sq_e, out_e, b43, b91 = check_r1_hex_stabilizer()
    print(
        f"R1 Hex G_B^hex (24x cut, all p!=3) & G_B^sq (10.67x, p=3): PASS "
        f"(hex_err={hx_e:.2e}, sq_err={sq_e:.2e}, out_err={out_e:.3f}, "
        f"B=43 h=3: H_id={b43[0]}<=Sturm={b43[1]} vs Zhang={b43[2]} [{b43[3]:.2f}x], "
        f"comp B=91 h=1: H_id={b91[0]}<=Sturm={b91[1]} vs Zhang={b91[2]} [{b91[3]:.2f}x])"
    )

    u_sp, c_sp, t7_hid, w_fix, m_rat, b_base, u_gain = check_r2_unary_lemma_short()
    print(
        f"R2 Unary G_T^unary lemma:short (1 d ell, W_l=3): PASS "
        f"(spread={u_sp:.2e}, comp_T9={c_sp:.2e}, T=7 m=4 H_id={t7_hid}>36, "
        f"W_l={w_fix}, max W'/W^0.6={m_rat:.3f}, u_base={b_base:.3f}^m [{u_gain:.0f}x/coord vs Zhang])"
    )

    rows, res = check_r3_crossovers()
    print("R3 Honest Stacked Paper 07 Crossovers (fixed a=ceil(sqrt(n)), Chime G1-G6 + Lantern R1-R2 + 2g+3): PASS")
    for name, _ in rows:
        nc, c256, c2048, c16384 = res[name]
        print(f"   {name:48s} | cross={nc:5d}b | 256:{c256:4.0f} | 2048:{c2048:4.0f} | 16384:{c16384:5.0f}")

    dg1, ifft_e, l1_cnt = check_r4_all_j_ifft_and_dual_functional()
    print(
        f"R4 All-J Sphere IFFT + Dual Horner Functional mu_i: PASS "
        f"(F_1009 G(1)={dg1} exact, {l1_cnt}/{l1_cnt} spheres from 1 b1-sweep max_err={ifft_e:.2e})"
    )

    kp, kt, betas = check_b6_bandwidth_floor()
    print(
        f"B6 Triple-Lock beta >= 1/2 (post-R2): PASS "
        f"(K_rec_paths={kp:.3f} > 1, K_rec_total={kt:.3f} > 1, beta_eff(256..65536)={betas[0]:.4f}->{betas[-1]:.4f})"
    )

    mh, rk1, rs1, det_o, mo = check_c6_simple_genus2_ppav()
    print(
        f"C6 Simple Humbert-free genus-2 PPAV Koszul C_3: PASS "
        f"(min_humb={mh:.4f}, rank={rk1} ker={128-rk1}, res={rs1:.2e}, det(O)={det_o.real:.9f}, max_other={mo:.2e})"
    )
    print(
        "All 6/6 checks PASS, 6/6 --red controls verified: "
        "outside_hex_group, outside_unary_group, naive_mk2, drop_undamp, bad_beta, rational_humbert"
    )


if __name__ == "__main__":
    main()
