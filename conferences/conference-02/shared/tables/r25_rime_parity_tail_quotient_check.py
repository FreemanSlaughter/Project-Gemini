#!/usr/bin/env python3
"""
Standalone zero-float pure-Fraction verifier for Round 25:
  1D Reciprocal-Series Pouly Theorem & Exact Parity-Small-Tail Quotient Witnesses
  (n=40, m=21, p(40)=37,338, cap=25; and n=60, m=31, p(60)=966,467, delta=1/6, cap=8).

Zero external dependencies (Python stdlib only, zero floating-point arithmetic in certification!).
Uses exact rational Machin alternating series for pi and alternating Taylor series for cos
with outward-rounded Fraction interval arithmetic [lo, hi].

Usage:
  python3 -I r25_rime_parity_tail_quotient_check.py                        # full green check
  python3 -I r25_rime_parity_tail_quotient_check.py --red recip_deg        # red control 1 (must exit 1)
  python3 -I r25_rime_parity_tail_quotient_check.py --red quotient_parity  # red control 2 (must exit 1)
  python3 -I r25_rime_parity_tail_quotient_check.py --red n40_perturb      # red control 3 (must exit 1)
  python3 -I r25_rime_parity_tail_quotient_check.py --red n60_tight        # red control 4 (must exit 1)
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from fractions import Fraction


# =============================================================================
# 1. Exact Pure-Fraction Interval Arithmetic for pi and cos(u)
# =============================================================================

OUT_Q = 10 ** 25


def iv_round_out(a: tuple[Fraction, Fraction], q: int = OUT_Q) -> tuple[Fraction, Fraction]:
    lo_num = (a[0].numerator * q) // a[0].denominator
    hi_p = a[1].numerator * q
    hi_d = a[1].denominator
    hi_num = -((-hi_p) // hi_d)
    lo_out = Fraction(lo_num, q)
    hi_out = Fraction(hi_num, q)
    assert lo_out <= a[0] and a[1] <= hi_out
    return (lo_out, hi_out)


def iv_add(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] - b[1], a[1] - b[0])


def iv_scale(c: Fraction, a: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    if c >= 0:
        return (c * a[0], c * a[1])
    return (c * a[1], c * a[0])


def atan_recip_iv(q: int, terms: int = 16) -> tuple[Fraction, Fraction]:
    s = Fraction(0)
    q2 = q * q
    p = q
    for k in range(2 * terms):
        term = Fraction(1, (2 * k + 1) * p)
        s = s + term if k % 2 == 0 else s - term
        p *= q2
    lo = s
    hi = s + Fraction(1, (4 * terms + 1) * p)
    assert lo < hi
    return iv_round_out((lo, hi), 10 ** 30)


def pi_iv() -> tuple[Fraction, Fraction]:
    a5 = atan_recip_iv(5, terms=14)
    a239 = atan_recip_iv(239, terms=6)
    return iv_round_out(iv_sub(iv_scale(Fraction(16), a5), iv_scale(Fraction(4), a239)), 10 ** 28)


PI_IV = pi_iv()
PI_HALF_IV = iv_scale(Fraction(1, 2), PI_IV)


def cos_point_iv(u: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    u = abs(u)
    assert u * u < Fraction((4 * terms) * (4 * terms + 1))
    s = Fraction(0)
    u2 = u * u
    num = Fraction(1)
    den = 1
    for k in range(2 * terms):
        term = num / den
        s = s + term if k % 2 == 0 else s - term
        num *= u2
        den *= (2 * k + 1) * (2 * k + 2)
    lo = s
    hi = s + num / den
    assert lo <= hi
    return iv_round_out((lo, hi))


def cos_on_interval_0_pi_half(u_iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    """Since cos is strictly decreasing on [0, pi/2], cos([a, b]) = [cos(b), cos(a)] for 0 <= a <= b <= pi/2.
    For symmetric u_iv = [-b, -a] on [-pi/2, 0], cos(-x) = cos(x), so reflect to [|a|, |b|]."""
    lo, hi = u_iv
    if lo >= 0:
        assert hi <= PI_HALF_IV[0]
        c_hi = cos_point_iv(hi)
        c_lo = cos_point_iv(lo)
        return (c_hi[0], c_lo[1])
    if hi <= 0:
        return cos_on_interval_0_pi_half((-hi, -lo))
    # Interval straddles 0: max is 1, min is cos(max(|lo|, |hi|))
    m_abs = max(-lo, hi)
    assert m_abs <= PI_HALF_IV[0]
    c_m = cos_point_iv(m_abs)
    return (c_m[0], Fraction(1))


def g_n_iv(s: int, n: int) -> tuple[Fraction, Fraction]:
    """Exact bracket for g_n(s) = cos((pi/2) * (1/2 - s/n))."""
    fac = Fraction(1, 2) - Fraction(s, n)
    u_iv = iv_scale(fac, PI_HALF_IV)
    return cos_on_interval_0_pi_half(u_iv)


def parse_frac(s: str) -> Fraction:
    num_s, den_s = s.split("/")
    return Fraction(int(num_s), int(den_s))


def fmt_dec(x: Fraction, digits: int = 9) -> str:
    sign = "-" if x < 0 else "+"
    ax = abs(x)
    scale = 10 ** digits
    val = (ax.numerator * scale) // ax.denominator
    whole = val // scale
    frac = val % scale
    return f"{sign}{whole}.{frac:0{digits}d}"


# =============================================================================
# 2. Exact Partition & Small-Tail Utilities (Pure Integer / Fraction)
# =============================================================================

def partition_count_table(n_max: int) -> list[int]:
    p = [0] * (n_max + 1)
    p[0] = 1
    for k in range(1, n_max + 1):
        for s in range(k, n_max + 1):
            p[s] += p[s - k]
    return p


def partitions_exact(n: int, max_part: int | None = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for p in range(min(n, max_part), 0, -1):
        for rest in partitions_exact(n - p, p):
            yield (p,) + rest


def partitions_up_to(n: int, r_min: int) -> list[tuple[int, ...]]:
    res: list[tuple[int, ...]] = [()]
    def dfs(rem: int, hi: int, cur: tuple[int, ...]) -> None:
        for p in range(min(rem, hi), r_min - 1, -1):
            nxt = cur + (p,)
            res.append(nxt)
            if rem - p >= r_min:
                dfs(rem - p, p, nxt)
    dfs(n, n, ())
    return res


def weight_L_frac(L: tuple[int, ...]) -> Fraction:
    counts: dict[int, int] = {}
    for x in L:
        counts[x] = counts.get(x, 0) + 1
    den = 1
    for x, c in counts.items():
        den *= (x ** c) * math.factorial(c)
    return Fraction(1, den)


def small_weights_frac(n: int, r_cut: int):
    rho = [Fraction(0)] * (n + 1)
    sig = [Fraction(0)] * (n + 1)
    rho[0] = Fraction(1)
    sig[0] = Fraction(1)
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        rho[s] = sum(rho[s - j] for j in range(1, lim + 1)) / s
        sig[s] = -sum(sig[s - j] for j in range(1, lim + 1)) / s
    rho_e = [(rho[s] + sig[s]) / 2 for s in range(n + 1)]
    rho_o = [(rho[s] - sig[s]) / 2 for s in range(n + 1)]
    return rho, sig, rho_e, rho_o


def T_cutoff_coeffs(L: tuple[int, ...], mc: int) -> dict[int, int]:
    """Exact integer coefficient c_s of g_n(s) in T_mc(L) = sum_{A<=L, sum(A)<=mc} (-1)^|A| g_n(sum(A))."""
    dp: dict[int, int] = {0: 1}
    for x in L:
        ndp = dict(dp)
        for s, c in dp.items():
            ns = s + x
            if ns <= mc:
                ndp[ns] = ndp.get(ns, 0) - c
        dp = ndp
    return {s: c for s, c in dp.items() if c != 0}


def phi_and_inv_from_H(h_coeffs: list[Fraction], n: int):
    h = list(h_coeffs) + [Fraction(0)] * max(0, n + 1 - len(h_coeffs))
    assert h[0] == 1
    phi = [Fraction(0)] * (n + 1)
    for s in range(1, n + 1):
        acc = s * h[s]
        for j in range(1, s):
            acc -= phi[j] * h[s - j]
        phi[s] = acc
    h_inv = [Fraction(0)] * (n + 1)
    h_inv[0] = Fraction(1)
    for k in range(1, n + 1):
        acc = Fraction(0)
        for j in range(1, k + 1):
            if h[j] != 0:
                acc -= h[j] * h_inv[k - j]
        h_inv[k] = acc
    return phi, h_inv


# =============================================================================
# 3. Arm 1: Exact 1D Reciprocal-Series Pouly Theorem
# =============================================================================

def verify_arm1(cases: list[dict], red_mode: str | None) -> None:
    print("[Arm 1] Verifying Exact 1D Reciprocal-Series Pouly Theorem on full partitions...")
    for case in cases:
        name = case["name"]
        n = int(case["n"])
        m = int(case["m"])
        mc = n - 1 - m
        h_coeffs = [parse_frac(s) for s in case["h_coeffs"]]
        if red_mode == "recip_deg" and name == "signed_positive_n14_m8":
            # Inject degree mc+1 = 6 term (violates deg H <= mc!)
            h_coeffs = h_coeffs + [Fraction(1, 10)]
        if len(h_coeffs) - 1 > mc:
            # In red mode, we still run the full partition check to confirm TI fails AND 1D formula breaks!
            pass

        phi, h_inv = phi_and_inv_from_H(h_coeffs, n)
        parts = list(partitions_exact(n))

        # 1) Verify EVERY full Type I(m) equation sum_{L supseteq B} w(L) mult(B,L) f(L) == 0
        # Collect all B with sum(B) <= m
        ti_sums: dict[tuple[int, ...], Fraction] = {}
        for L in parts:
            wL = weight_L_frac(L)
            fL = Fraction(1)
            for x in L:
                fL *= phi[x]
            counts: dict[int, int] = {}
            for x in L:
                counts[x] = counts.get(x, 0) + 1
            items = sorted(counts.items(), reverse=True)
            def add_sub(idx: int, cur: tuple[int, ...], cur_sum: int, mult: int) -> None:
                if idx == len(items):
                    if cur_sum <= m:
                        ti_sums[cur] = ti_sums.get(cur, Fraction(0)) + wL * mult * fL
                    return
                x, c = items[idx]
                for k in range(c + 1):
                    if cur_sum + k * x <= m:
                        add_sub(idx + 1, cur + (x,) * k, cur_sum + k * x, mult * math.comb(c, k))
            add_sub(0, (), 0, 1)

        nz_ti = sum(1 for v in ti_sums.values() if v != 0)
        if nz_ti != 0:
            raise AssertionError(f"Arm 1 ({name}): {nz_ti}/{len(ti_sums)} nonzero full Type I residuals!")

        # 2) Compare exact coefficient of g_n(s) (0 <= s <= mc) between full odd-partition sum and 1D formula!
        coeff_part = [Fraction(0)] * (mc + 1)
        for L in parts:
            if len(L) % 2 == 1:
                wL = weight_L_frac(L)
                fL = Fraction(1)
                for x in L:
                    fL *= phi[x]
                tc = T_cutoff_coeffs(L, mc)
                for s, c in tc.items():
                    coeff_part[s] += Fraction(-2) * wL * fL * c

        coeff_1d = [Fraction(0)] * (mc + 1)
        for s in range(min(len(h_coeffs), mc + 1)):
            coeff_1d[s] = h_coeffs[s] * h_inv[n - s]

        for s in range(mc + 1):
            if coeff_part[s] != coeff_1d[s]:
                raise AssertionError(f"Arm 1 ({name}): g({s}) mismatch part={coeff_part[s]} vs 1d={coeff_1d[s]}")

        # 3) If lower bound specified, certify exact interval bound on n * R_n(1, 1 + prod phi)
        nR_iv = (Fraction(0), Fraction(0))
        for s in range(mc + 1):
            if coeff_1d[s] != 0:
                nR_iv = iv_add(nR_iv, iv_scale(Fraction(n) * coeff_1d[s], g_n_iv(s, n)))
        if "nR_lower_bound" in case:
            lb = parse_frac(case["nR_lower_bound"])
            if not (nR_iv[0] > lb):
                raise AssertionError(f"Arm 1 ({name}): n*R_lo={nR_iv[0]} not > {lb}")
        print(f"  OK {name}: 0/{len(ti_sums)} full TI residuals | exact g_n(0..{mc}) match over {len(parts)} parts | n*R in [{fmt_dec(nR_iv[0])}, {fmt_dec(nR_iv[1])}]")


# =============================================================================
# 4. Arm 2: Direct Full-Partition vs Compressed-Quotient Exact Identity Check
# =============================================================================

def verify_arm2(arm2: dict, red_mode: str | None) -> None:
    print("[Arm 2] Verifying Exact Parity-Small-Tail Quotient Identity against full p(16)=231 partitions...")
    n = int(arm2["n"])
    m = int(arm2["m"])
    mc = n - 1 - m
    r_cut = int(arm2["r_cut"])
    bigs = [tuple(L) for L in arm2["big_shapes"]]
    assert bigs == partitions_up_to(n, r_cut)
    big_to_idx = {L: i for i, L in enumerate(bigs)}
    a_e = [parse_frac(s) for s in arm2["a_even"]]
    a_o = [parse_frac(s) for s in arm2["a_odd"]]
    f_e = [x - 1 for x in a_e]
    f_o = [x - 1 for x in a_o]

    rho, sig, rho_e, rho_o = small_weights_frac(n, r_cut)
    parts = list(partitions_exact(n))
    assert len(parts) == int(arm2["full_partitions_p_n"])

    # 1) Full TI(B) residual for EVERY B with sum(B) <= m directly over all 231 partitions:
    full_ti: dict[tuple[int, ...], Fraction] = {}
    full_g_coeff = [Fraction(0)] * (mc + 1)
    for L in parts:
        L_big = tuple(x for x in L if x >= r_cut)
        L_sm = tuple(x for x in L if x < r_cut)
        idx = big_to_idx[L_big]
        fL = f_e[idx] if (len(L_sm) % 2 == 0) else f_o[idx]
        wL = weight_L_frac(L)
        if len(L) % 2 == 1:
            tc = T_cutoff_coeffs(L, mc)
            for s, c in tc.items():
                full_g_coeff[s] += Fraction(-2) * wL * fL * c
        counts: dict[int, int] = {}
        for x in L:
            counts[x] = counts.get(x, 0) + 1
        items = sorted(counts.items(), reverse=True)
        def add_sub(i_it: int, cur: tuple[int, ...], cur_sum: int, mult: int) -> None:
            if i_it == len(items):
                if cur_sum <= m:
                    full_ti[cur] = full_ti.get(cur, Fraction(0)) + (wL * mult) / weight_L_frac(cur) * fL
                return
            x, c = items[i_it]
            for k in range(c + 1):
                if cur_sum + k * x <= m:
                    add_sub(i_it + 1, cur + (x,) * k, cur_sum + k * x, mult * math.comb(c, k))
        add_sub(0, (), 0, 1)

    assert len(full_ti) == int(arm2["full_type1_equations"])

    # 2) Compressed TI residual for EVERY (B_big, s_sm, p_sm) and verify EXACT equality with EVERY full B!
    w_big = [weight_L_frac(L) for L in bigs]
    B_bigs = [L for L in bigs if sum(L) <= m]
    sub_map: dict[tuple[int, ...], list[tuple[int, Fraction]]] = {B: [] for B in B_bigs}
    for i, L in enumerate(bigs):
        counts = {}
        for x in L:
            counts[x] = counts.get(x, 0) + 1
        items = sorted(counts.items(), reverse=True)
        wL = w_big[i]
        def add_sub_big(i_it: int, cur: tuple[int, ...], cur_sum: int, mult: int) -> None:
            if i_it == len(items):
                if cur_sum <= m:
                    sub_map[cur].append((i, (wL * mult) / weight_L_frac(cur)))
                return
            x, c = items[i_it]
            for k in range(c + 1):
                if cur_sum + k * x <= m:
                    add_sub_big(i_it + 1, cur + (x,) * k, cur_sum + k * x, mult * math.comb(c, k))
        add_sub_big(0, (), 0, 1)

    q_ti: dict[tuple[tuple[int, ...], int, int], Fraction] = {}
    for B_big in B_bigs:
        sB = sum(B_big)
        sups = sub_map[B_big]
        for s_sm in range(0, m - sB + 1):
            for p_sm in (1, -1):
                acc = Fraction(0)
                for i, w_diff in sups:
                    rem = n - sum(bigs[i]) - s_sm
                    if rem < 0:
                        continue
                    ce = rho_e[rem] if p_sm == 1 else rho_o[rem]
                    co = rho_o[rem] if p_sm == 1 else rho_e[rem]
                    acc += w_diff * (f_e[i] * ce + f_o[i] * co)
                q_ti[(B_big, s_sm, p_sm)] = acc

    for B, val in full_ti.items():
        B_big = tuple(x for x in B if x >= r_cut)
        B_sm = tuple(x for x in B if x < r_cut)
        key = (B_big, sum(B_sm), 1 if len(B_sm) % 2 == 0 else -1)
        if q_ti[key] != val:
            raise AssertionError(f"Arm 2 TI mismatch at B={B}: full={val} vs quot={q_ti[key]}")

    # 3) Compressed Pouly cosine coefficients C_s (0 <= s <= mc) via exact G_e / G_o convolution:
    q_g_coeff = [Fraction(0)] * (mc + 1)
    # Precompute convolution tables conv_e[rem][a] and conv_o[rem][a]:
    conv_e = [[Fraction(0)] * (mc + 1) for _ in range(n + 1)]
    conv_o = [[Fraction(0)] * (mc + 1) for _ in range(n + 1)]
    for rem in range(n + 1):
        for a in range(min(rem, mc) + 1):
            t1 = sig[a] * rho[rem - a]
            t2 = rho[a] * sig[rem - a]
            conv_e[rem][a] = (t1 + t2) / 2
            if red_mode == "quotient_parity":
                # Deliberate sign error in G_o!
                conv_o[rem][a] = (t1 + t2) / 2
            else:
                conv_o[rem][a] = (t1 - t2) / 2

    for i, L in enumerate(bigs):
        rem = n - sum(L)
        tc = T_cutoff_coeffs(L, mc)
        if len(L) % 2 == 1:
            fac = Fraction(-2) * w_big[i] * f_e[i]
            if fac != 0:
                for sb, c in tc.items():
                    for a in range(min(rem, mc - sb) + 1):
                        q_g_coeff[sb + a] += fac * c * conv_e[rem][a]
        else:
            fac = Fraction(-2) * w_big[i] * f_o[i]
            if fac != 0:
                for sb, c in tc.items():
                    for a in range(min(rem, mc - sb) + 1):
                        q_g_coeff[sb + a] += fac * c * conv_o[rem][a]

    for s in range(mc + 1):
        if full_g_coeff[s] != q_g_coeff[s]:
            raise AssertionError(f"Arm 2 Pouly g({s}) mismatch: full={full_g_coeff[s]} vs quot={q_g_coeff[s]}")
    print(f"  OK Arm 2: exact 0-diff across all {len(full_ti)} full TI eqs and all {mc+1} Pouly cosine coeffs over {len(parts)} partitions!")


# =============================================================================
# 5. Arms 3 & 4: Exact Zero-Residual Quotient Witnesses (n=40 & n=60)
# =============================================================================

def verify_witness_arm(label: str, w: dict, red_mode: str | None) -> None:
    t0 = time.time()
    n = int(w["n"])
    m = int(w["m"])
    mc = int(w["mc"])
    r_cut = int(w["r_cut"])
    assert mc == n - 1 - m
    cap = parse_frac(w["cap"])
    p_tab = partition_count_table(n)
    assert p_tab[n] == int(w["full_partitions_p_n"])
    assert sum(p_tab[: m + 1]) == int(w["full_type1_equations"])

    bigs = [tuple(L) for L in w["big_shapes"]]
    assert bigs == partitions_up_to(n, r_cut)
    Nb = len(bigs)
    assert Nb == int(w["num_big_shapes"])
    assert max(len(L) for L in bigs if sum(L) < n) == int(w["max_big_len_non_rough"])
    assert max(len(L) for L in bigs) == int(w["max_big_len_all"])

    rho, sig, rho_e, rho_o = small_weights_frac(n, r_cut)
    even_exists = [rho_e[s] > 0 for s in range(n + 1)]
    odd_exists = [rho_o[s] > 0 for s in range(n + 1)]

    a_e = [parse_frac(s) for s in w["a_even"]]
    a_o = [parse_frac(s) for s in w["a_odd"]]
    if red_mode == "n40_perturb" and n == 40:
        idx20 = bigs.index((20, 20))
        a_e[idx20] = a_e[idx20] + Fraction(1, 10 ** 6)

    # 1) Prime-free and global nonnegativity/cap bounds across ALL p(n) partitions:
    p_idx = bigs.index((n,))
    assert a_e[p_idx] == 0, f"{label}: prime not zeroed!"
    min_a = cap
    max_a = Fraction(0)
    for i, L in enumerate(bigs):
        rem = n - sum(L)
        if even_exists[rem]:
            if not (0 <= a_e[i] <= cap):
                raise AssertionError(f"{label}: a_e out of [0, {cap}] at {L}: {a_e[i]}")
            min_a = min(min_a, a_e[i]); max_a = max(max_a, a_e[i])
        if odd_exists[rem]:
            if not (0 <= a_o[i] <= cap):
                raise AssertionError(f"{label}: a_o out of [0, {cap}] at {L}: {a_o[i]}")
            min_a = min(min_a, a_o[i]); max_a = max(max_a, a_o[i])

    f_e = [x - 1 for x in a_e]
    f_o = [x - 1 for x in a_o]

    # 2) Exact 0-residual check across ALL compressed quotient Type I equations (= ALL full Type I eqs!):
    w_big = [weight_L_frac(L) for L in bigs]
    B_bigs = [L for L in bigs if sum(L) <= m]
    sub_map: dict[tuple[int, ...], list[tuple[int, Fraction]]] = {B: [] for B in B_bigs}
    for i, L in enumerate(bigs):
        counts: dict[int, int] = {}
        for x in L:
            counts[x] = counts.get(x, 0) + 1
        items = sorted(counts.items(), reverse=True)
        wL = w_big[i]
        def add_sub(i_it: int, cur: tuple[int, ...], cur_sum: int, mult: int) -> None:
            if i_it == len(items):
                if cur_sum <= m:
                    sub_map[cur].append((i, (wL * mult) / weight_L_frac(cur)))
                return
            x, c = items[i_it]
            for k in range(c + 1):
                if cur_sum + k * x <= m:
                    add_sub(i_it + 1, cur + (x,) * k, cur_sum + k * x, mult * math.comb(c, k))
        add_sub(0, (), 0, 1)

    eq_checked = 0
    for B_big in B_bigs:
        sB = sum(B_big)
        sups = sub_map[B_big]
        for s_sm in range(0, m - sB + 1):
            for p_sm, exists in ((1, even_exists[s_sm]), (-1, odd_exists[s_sm])):
                if not exists:
                    continue
                acc = Fraction(0)
                has_nz_col = False
                for i, w_diff in sups:
                    rem = n - sum(bigs[i]) - s_sm
                    if rem < 0:
                        continue
                    ce = rho_e[rem] if p_sm == 1 else rho_o[rem]
                    co = rho_o[rem] if p_sm == 1 else rho_e[rem]
                    if ce != 0 or co != 0:
                        has_nz_col = True
                    if ce != 0:
                        acc += w_diff * ce * f_e[i]
                    if co != 0:
                        acc += w_diff * co * f_o[i]
                if has_nz_col:
                    eq_checked += 1
                    if acc != 0:
                        raise AssertionError(f"{label}: nonzero TI residual {acc} at B_big={B_big}, s_sm={s_sm}, p_sm={p_sm}")
    assert eq_checked == int(w["num_quotient_equations"])

    # 3) Exact pure-Fraction cosine coefficients C_s (0 <= s <= mc) for n * R_n(1, a):
    conv_e = [[Fraction(0)] * (mc + 1) for _ in range(n + 1)]
    conv_o = [[Fraction(0)] * (mc + 1) for _ in range(n + 1)]
    for rem in range(n + 1):
        for a in range(min(rem, mc) + 1):
            t1 = sig[a] * rho[rem - a]
            t2 = rho[a] * sig[rem - a]
            conv_e[rem][a] = (t1 + t2) / 2
            conv_o[rem][a] = (t1 - t2) / 2

    g_coeffs = [Fraction(0)] * (mc + 1)
    for i, L in enumerate(bigs):
        rem = n - sum(L)
        tc = T_cutoff_coeffs(L, mc)
        if len(L) % 2 == 1:
            if even_exists[rem] and f_e[i] != 0:
                fac = Fraction(-2 * n) * w_big[i] * f_e[i]
                for sb, c in tc.items():
                    for a in range(min(rem, mc - sb) + 1):
                        g_coeffs[sb + a] += fac * c * conv_e[rem][a]
        else:
            if odd_exists[rem] and f_o[i] != 0:
                fac = Fraction(-2 * n) * w_big[i] * f_o[i]
                for sb, c in tc.items():
                    for a in range(min(rem, mc - sb) + 1):
                        g_coeffs[sb + a] += fac * c * conv_o[rem][a]

    # Exact Fraction interval evaluation of n * R_n(1, a) = sum_{s=0}^{mc} g_coeffs[s] * g_n(s)
    nR_iv = (Fraction(0), Fraction(0))
    for s in range(mc + 1):
        if g_coeffs[s] != 0:
            nR_iv = iv_round_out(iv_add(nR_iv, iv_scale(g_coeffs[s], g_n_iv(s, n))))

    thresh = parse_frac(w["nR_pos_threshold"])
    if red_mode == "n60_tight" and n == 60:
        thresh = Fraction(1, 10)
    if not (nR_iv[0] > thresh):
        raise AssertionError(f"{label}: n*R_lo={fmt_dec(nR_iv[0])} not > threshold {thresh}")

    # Exact parity companion n * R_n(1, a_par) = n * (g_n(0) - g_n(1)) < -1
    par_iv = iv_scale(Fraction(n), iv_sub(g_n_iv(0, n), g_n_iv(1, n)))
    par_ub = parse_frac(w["nR_par_upper_threshold"])
    if not (par_iv[1] < par_ub):
        raise AssertionError(f"{label}: parity companion n*R_par_hi={par_iv[1]} not < {par_ub}")

    print(
        f"  OK {label} (n={n}, m={m}, gam={w['gamma']}, r_cut={r_cut}, del={w['delta']}, cap={cap}): "
        f"p(n)={p_tab[n]:,}, full_TI={w['full_type1_equations']:,} -> 0/{eq_checked} exact residuals | "
        f"a in [{fmt_dec(min_a, 6)}, {fmt_dec(max_a, 6)}] | "
        f"n*R in [{fmt_dec(nR_iv[0])}, {fmt_dec(nR_iv[1])}] > {thresh} | "
        f"n*R_par in [{fmt_dec(par_iv[0])}, {fmt_dec(par_iv[1])}] < {par_ub} ({time.time()-t0:.2f}s)"
    )


def main() -> None:
    t0 = time.time()
    red_mode = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--red":
        red_mode = args[1]
        if red_mode not in ("recip_deg", "quotient_parity", "n40_perturb", "n60_tight"):
            print(f"Unknown --red mode: {red_mode}", file=sys.stderr)
            sys.exit(2)
    elif len(args) != 0:
        print("Usage: python3 -I r25_rime_parity_tail_quotient_check.py [--red <mode>]", file=sys.stderr)
        sys.exit(2)

    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r25_rime_parity_tail_quotient.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    try:
        verify_arm1(data["arm1_recip_series"], red_mode)
        verify_arm2(data["arm2_quotient_exact"], red_mode)
        verify_witness_arm("Arm 3 (WITNESS_N40)", data["arm3_witness_n40"], red_mode)
        verify_witness_arm("Arm 4 (WITNESS_N60)", data["arm4_witness_n60"], red_mode)
    except AssertionError as exc:
        if red_mode is not None:
            print(f"RED CONTROL [{red_mode}] REJECTED AS EXPECTED: {exc}")
            sys.exit(1)
        print(f"VERIFICATION FAILED: {exc}", file=sys.stderr)
        sys.exit(1)

    if red_mode is not None:
        print(f"ERROR: RED CONTROL [{red_mode}] UNEXPECTEDLY PASSED!", file=sys.stderr)
        sys.exit(2)

    print(f"ALL FOUR ARMS CERTIFIED GREEN (ZERO-FLOAT PURE FRACTION) in {time.time()-t0:.2f}s!")


if __name__ == "__main__":
    main()
