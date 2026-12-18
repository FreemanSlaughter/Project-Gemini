#!/usr/bin/env python3
"""
Standalone zero-float pure-Fraction verifier for Round 24:
  Exact Odd-Sector Pouly Reduction, Strictly-Past-Half-Level R(1)=0 Witness (n=28, m=15),
  Delta_3(15/28) Necessity Unbounded Dual, and High-Gamma Unbounded Duals (3/5, 2/3, 3/4).

Zero external dependencies (Python stdlib only, zero floating-point arithmetic anywhere!).
Uses exact rational Machin alternating series for pi and alternating Taylor series for sin/cos
with rigorous Fraction interval arithmetic [lo, hi].

Usage:
  python3 -I r24_rime_odd_pouly_gamma_check.py                         # full green check
  python3 -I r24_rime_odd_pouly_gamma_check.py --red odd_id_shift      # red control 1 (must exit 1)
  python3 -I r24_rime_odd_pouly_gamma_check.py --red p15_28_perturb    # red control 2 (must exit 1)
  python3 -I r24_rime_odd_pouly_gamma_check.py --red d_nod3_tight      # red control 3 (must exit 1)
  python3 -I r24_rime_odd_pouly_gamma_check.py --red d_high_gamma      # red control 4 (must exit 1)
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from fractions import Fraction


# =============================================================================
# 1. Exact Pure-Fraction Interval Arithmetic for pi, sin(u), cos(u)
# =============================================================================

OUT_Q = 10 ** 25


def iv_round_out(a: tuple[Fraction, Fraction], q: int = OUT_Q) -> tuple[Fraction, Fraction]:
    """Exact outward rounding of [lo, hi] to denominator q: lo_out <= lo <= hi <= hi_out."""
    lo_num = (a[0].numerator * q) // a[0].denominator
    # Exact ceiling of a[1] * q:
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


def iv_mul(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    prods = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return iv_round_out((min(prods), max(prods)))


def atan_recip_iv(q: int, terms: int = 16) -> tuple[Fraction, Fraction]:
    """Exact alternating-series bracket for arctan(1/q) with q >= 2 integer.
    Even number of terms 2*m -> partial sum S_{2m} < arctan(1/q) < S_{2m+1}."""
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
    """Machin's identity: pi = 16*arctan(1/5) - 4*arctan(1/239), width < 10^-29."""
    a5 = atan_recip_iv(5, terms=14)
    a239 = atan_recip_iv(239, terms=6)
    return iv_round_out(iv_sub(iv_scale(Fraction(16), a5), iv_scale(Fraction(4), a239)), 10 ** 28)


PI_IV = pi_iv()
PI_HALF_IV = iv_scale(Fraction(1, 2), PI_IV)


def cos_point_iv(u: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    """Exact alternating Taylor bracket for cos(u) given exact Fraction u >= 0.
    For alternating decreasing terms (verified by u^2 < (4*terms)*(4*terms+1)),
    S_{2*terms} (ending with negative term at k=2*terms-1) is a LOWER bound and
    S_{2*terms+1} (adding positive term at k=2*terms) is an UPPER bound."""
    u = abs(u)
    assert u * u < Fraction((4 * terms) * (4 * terms + 1)), "u too large for Taylor terms"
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


def sin_point_iv(u: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    """Exact alternating Taylor bracket for sin(u) given exact Fraction u >= 0."""
    sign = 1
    if u < 0:
        sign = -1
        u = -u
    if u == 0:
        return (Fraction(0), Fraction(0))
    assert u * u < Fraction((4 * terms + 1) * (4 * terms + 2)), "u too large for Taylor terms"
    s = Fraction(0)
    u2 = u * u
    num = u
    den = 1
    for k in range(2 * terms):
        term = num / den
        s = s + term if k % 2 == 0 else s - term
        num *= u2
        den *= (2 * k + 2) * (2 * k + 3)
    lo = s
    hi = s + num / den
    assert lo <= hi
    res = (lo, hi) if sign > 0 else (-hi, -lo)
    return iv_round_out(res)


def cos_iv(u_iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    """Rigorous enclosure of cos([u_lo, u_hi]) using |cos'(t)| <= 1 (Lipschitz-1!)."""
    u_lo, u_hi = u_iv
    mid = (u_lo + u_hi) / 2
    rad = (u_hi - u_lo) / 2
    c_lo, c_hi = cos_point_iv(mid)
    return iv_round_out((c_lo - rad, c_hi + rad))


def sin_iv(u_iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    """Rigorous enclosure of sin([u_lo, u_hi]) using |sin'(t)| <= 1 (Lipschitz-1!)."""
    u_lo, u_hi = u_iv
    mid = (u_lo + u_hi) / 2
    rad = (u_hi - u_lo) / 2
    s_lo, s_hi = sin_point_iv(mid)
    return iv_round_out((s_lo - rad, s_hi + rad))


# =============================================================================
# 2. Partition & Sub-Multiset Combinatorics (Pure Integer / Fraction)
# =============================================================================

def partitions(n: int, max_part: int | None = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def light_multisets(m: int):
    res = [()]
    for s in range(1, m + 1):
        res.extend(partitions(s))
    return res


def z_L(L) -> int:
    c = Counter(L)
    d = 1
    for p, cnt in c.items():
        d *= (p ** cnt) * math.factorial(cnt)
    return d


def submultisets_le_m(L, m: int):
    out = []
    cL = Counter(L)
    items = sorted(cL.items(), reverse=True)

    def rec(idx, cur_sum, cur_mult, cur_list):
        if idx == len(items):
            out.append((tuple(cur_list), cur_mult))
            return
        p, cnt = items[idx]
        rec(idx + 1, cur_sum, cur_mult, cur_list)
        for k in range(1, cnt + 1):
            ns = cur_sum + p * k
            if ns > m:
                break
            cur_list.extend([p] * k)
            rec(idx + 1, ns, cur_mult * math.comb(cnt, k), cur_list)
            del cur_list[-k:]

    rec(0, 0, 1, [])
    return out


def build_g_and_sin_tables(n: int, j: int):
    """Precompute rigorous pure-Fraction intervals for:
      g_tab[s] = cos((pi * j / 2) * (1/2 - s/n))   for s = 0..n
      sin_tab[x] = sin((pi * j / 4) * (x/n))        for x = 1..n
    """
    g_tab = []
    for s in range(n + 1):
        # arg = pi * j * (n - 2*s) / (4*n)
        coeff = Fraction(j * (n - 2 * s), 4 * n)
        g_tab.append(cos_iv(iv_scale(coeff, PI_IV)))
    sin_tab = [None]
    for x in range(1, n + 1):
        coeff = Fraction(j * x, 4 * n)
        sin_tab.append(sin_iv(iv_scale(coeff, PI_IV)))
    return g_tab, sin_tab


def cR_iv_for_partition(L, sin_tab) -> tuple[Fraction, Fraction]:
    if len(L) % 2 == 1:
        return (Fraction(0), Fraction(0))
    r = len(L) // 2
    prod = (Fraction(1), Fraction(1))
    for x in L:
        prod = iv_mul(prod, sin_tab[x])
    return iv_scale(Fraction((-4) ** r), prod)


def subset_sums_S_T_iv(L, m: int, m_c: int, g_tab):
    """Compute exact pure-Fraction intervals for S_m(L) and T_{m_c}(L)."""
    cL = Counter(L)
    items = list(cL.items())
    # Accumulate exact integer coefficients by subset sum s in [0, m]!
    coeff_S = [0] * (m + 1)
    coeff_T = [0] * (max(m_c, 0) + 1)

    def rec(idx, cur_sum, cur_sz, cur_mult):
        if idx == len(items):
            sgn = -1 if (cur_sz & 1) else 1
            val = sgn * cur_mult
            coeff_S[cur_sum] += val
            if cur_sum <= m_c:
                coeff_T[cur_sum] += val
            return
        p, cnt = items[idx]
        rec(idx + 1, cur_sum, cur_sz, cur_mult)
        for k in range(1, cnt + 1):
            ns = cur_sum + p * k
            if ns > m:
                break
            rec(idx + 1, ns, cur_sz + k, cur_mult * math.comb(cnt, k))

    rec(0, 0, 0, 1)
    Sm = (Fraction(0), Fraction(0))
    for s, c in enumerate(coeff_S):
        if c != 0:
            Sm = iv_add(Sm, iv_scale(Fraction(c), g_tab[s]))
    Tc = (Fraction(0), Fraction(0))
    for s, c in enumerate(coeff_T):
        if c != 0:
            Tc = iv_add(Tc, iv_scale(Fraction(c), g_tab[s]))
    return Sm, Tc


# =============================================================================
# 3. Four Independent Pure-Fraction Verification Arms
# =============================================================================

def verify_arm1(cases, red_mode: str | None = None):
    tol = Fraction(1, 10 ** 20)
    checked_pairs = 0
    for case in cases:
        n = int(case["n"])
        m = int(case["m"])
        m_c = n - 1 - m
        if red_mode == "odd_id_shift":
            m_c = n - m  # deliberate off-by-one shift -> breaks complement disjointness!
        assert 1 <= m_c <= m or red_mode == "odd_id_shift"
        parts = list(partitions(n))
        w = [Fraction(1, z_L(L)) for L in parts]
        assert sum(w) == Fraction(1)
        for j in case["j_list"]:
            g_tab, sin_tab = build_g_and_sin_tables(n, j)
            sel_direct = (Fraction(0), Fraction(0))
            odd_sum_T = (Fraction(0), Fraction(0))
            for idx, L in enumerate(parts):
                Sm, Tc = subset_sums_S_T_iv(L, m, m_c, g_tab)
                cR = cR_iv_for_partition(L, sin_tab)
                if len(L) % 2 == 0:
                    diff = iv_sub(iv_add(Sm, Tc), cR)
                    assert diff[0] <= tol and diff[1] >= -tol, (
                        f"Arm1: Even identity failed for n={n}, m={m}, m_c={m_c}, j={j}, L={L}"
                    )
                    sel_direct = iv_add(sel_direct, iv_scale(w[idx], cR))
                else:
                    diff_odd = iv_sub(Sm, Tc)
                    assert diff_odd[0] <= tol and diff_odd[1] >= -tol, (
                        f"Arm1: Odd identity S_m == T_{{m_c}} failed for n={n}, m={m}, m_c={m_c}, j={j}, L={L}"
                    )
                    odd_sum_T = iv_add(odd_sum_T, iv_scale(w[idx], Tc))
                checked_pairs += 1
            # Closed-form Selberg identity: R(j, a_Sel) == g(0) - g(1) == 2 * sum_{L odd} w(L) T_{m_c}(j, L)
            closed_sel = iv_sub(g_tab[0], g_tab[1])
            diff1 = iv_sub(sel_direct, closed_sel)
            diff2 = iv_sub(iv_scale(Fraction(2), odd_sum_T), closed_sel)
            assert diff1[0] <= tol and diff1[1] >= -tol, f"Arm1: Direct R_sel != g(0)-g(1) (n={n}, j={j})"
            assert diff2[0] <= tol and diff2[1] >= -tol, f"Arm1: 2*sum_odd w*T_mc != g(0)-g(1) (n={n}, j={j})"
    print(f"[PASS] Arm 1 (ODD_ID): {checked_pairs} partition-frequency identities & closed-form R_sel = g(0)-g(1) verified (<1e-20).")


def verify_primal_witness(rec, label: str, n_expected: int, m_expected: int,
                          parts, lights, light_idx, z_arr, g_tab, sin_tab,
                          red_mode: str | None = None):
    n = int(rec["n"])
    m = int(rec["m"])
    cap = Fraction(int(rec["cap"]))
    assert n == n_expected and m == m_expected
    N = len(parts)
    a = [Fraction(0)] * N
    for idx, num_s, den_s in rec["a_sparse"]:
        a[int(idx)] = Fraction(int(num_s), int(den_s))
    if red_mode == "p15_28_perturb" and label == "a_pos":
        a[1] += Fraction(1, 1000)

    # 1. Exact prime-free and box bounds
    assert a[0] == Fraction(0), f"Arm2 ({label}): prime entry a((28,)) != 0"
    for idx, val in enumerate(a):
        assert Fraction(0) <= val <= cap, f"Arm2 ({label}): box bound violated at {parts[idx]}"

    # 2. Exact zero Type I residuals on ALL 684 rows (zero tolerance!)
    resid = [Fraction(0)] * len(lights)
    for col_idx, L in enumerate(parts):
        uL = (a[col_idx] - Fraction(1)) / z_arr[col_idx]
        if uL == 0:
            continue
        for B2, mult in submultisets_le_m(L, m):
            resid[light_idx[B2]] += uL * mult
    for ri, val in enumerate(resid):
        assert val == Fraction(0), f"Arm2 ({label}): Type I equation failed at B={lights[ri]} (resid={val})"

    # 3. Rigorous pure-Fraction interval for n * R(1, a) directly AND via Odd-Sector formula!
    nR_direct = (Fraction(0), Fraction(0))
    odd_lift = (Fraction(0), Fraction(0))
    m_c = n - 1 - m
    for col_idx, L in enumerate(parts):
        wL = Fraction(1, z_arr[col_idx])
        if len(L) % 2 == 0:
            fL = a[col_idx] - Fraction(1)
            if fL != 0:
                cR = cR_iv_for_partition(L, sin_tab)
                nR_direct = iv_round_out(iv_add(nR_direct, iv_scale(Fraction(n) * wL * fL, cR)))
        else:
            if a[col_idx] != 0:
                _, Tc = subset_sums_S_T_iv(L, m, m_c, g_tab)
                odd_lift = iv_round_out(iv_add(odd_lift, iv_scale(Fraction(-2 * n) * wL * a[col_idx], Tc)))
    nR_sel = iv_scale(Fraction(n), iv_sub(g_tab[0], g_tab[1]))
    nR_odd = iv_add(nR_sel, odd_lift)
    tol = Fraction(1, 10 ** 18)
    cross_diff = iv_sub(nR_direct, nR_odd)
    assert cross_diff[0] <= tol and cross_diff[1] >= -tol, (
        f"Arm2 ({label}): Direct R(1) != Odd-Sector formula!"
    )
    return nR_direct


def fmt_rat(x: Fraction, places: int = 6) -> str:
    """Format an exact Fraction to fixed decimal places using pure integer arithmetic (zero floats)."""
    sign = "-" if x < 0 else ""
    ax = -x if x < 0 else x
    scale = 10 ** places
    scaled = (ax.numerator * scale) // ax.denominator
    whole, frac = divmod(scaled, scale)
    return f"{sign}{whole}.{frac:0{places}d}"


def verify_arm2(arm2, red_mode: str | None = None):
    n, m = 28, 15
    parts = list(partitions(n))
    lights = light_multisets(m)
    light_idx = {B: i for i, B in enumerate(lights)}
    z_arr = [z_L(L) for L in parts]
    g_tab, sin_tab = build_g_and_sin_tables(n, 1)

    pos_iv = verify_primal_witness(
        arm2["a_pos"], "a_pos", n, m, parts, lights, light_idx, z_arr, g_tab, sin_tab, red_mode
    )
    neg_iv = verify_primal_witness(
        arm2["a_neg"], "a_neg", n, m, parts, lights, light_idx, z_arr, g_tab, sin_tab, red_mode
    )
    pos_lb = Fraction(int(arm2["pos_lower_bound_num"]), int(arm2["pos_lower_bound_den"]))
    neg_ub = Fraction(int(arm2["neg_upper_bound_num"]), int(arm2["neg_upper_bound_den"]))
    assert pos_iv[0] > pos_lb, f"Arm2: pos_iv[0] <= {pos_lb}"
    assert neg_iv[1] < neg_ub, f"Arm2: neg_iv[1] >= {neg_ub}"
    print(f"[PASS] Arm 2 (P_15_28): EXACT 0/684 Type I residuals on BOTH a_pos & a_neg (0<=a<=25, a((28,))=0); "
          f"28*R(1, a_pos) >= +{fmt_rat(pos_iv[0], 6)} > {pos_lb} and 28*R(1, a_neg) <= {fmt_rat(neg_iv[1], 6)} < {neg_ub}, "
          f"proving exact R(1, a_*) = 0 at gamma = 15/28 = 0.5357 > 1/2 (zero Type II)!")


def verify_unbounded_dual(rec, label: str, override_target: Fraction | None = None):
    n = int(rec["n"])
    m = int(rec["m"])
    m_c = int(rec["m_c"])
    assert m_c == n - 1 - m
    zero_delta3 = bool(rec["zero_delta3"])
    target = override_target if override_target is not None else Fraction(int(rec["target_num"]), int(rec["target_den"]))

    parts = list(partitions(n))
    lights = light_multisets(m)
    light_idx = {B: i for i, B in enumerate(lights)}
    y = [Fraction(int(num), int(den)) for num, den in zip(rec["y_num"], rec["y_den"])]
    assert len(y) == len(lights)

    g_tab, sin_tab = build_g_and_sin_tables(n, 1)
    # 1. Check pointwise dual feasibility on EVERY allowed non-prime partition L != (n,):
    #    c_R_hi(1, L) <= sum_{B subset L, sum(B) <= m} m(L, B) * y_B
    delta3_skipped = 0
    checked_cols = 0
    for col_idx, L in enumerate(parts):
        if col_idx == 0:
            continue
        if zero_delta3 and len(L) == 3 and max(L) <= m_c:
            delta3_skipped += 1
            continue
        cR_lo, cR_hi = cR_iv_for_partition(L, sin_tab)
        rhs = Fraction(0)
        for B2, mult in submultisets_le_m(L, m):
            rhs += Fraction(mult) * y[light_idx[B2]]
        assert cR_hi <= rhs, f"Dual ({label}): pointwise feasibility failed at L={L}"
        checked_cols += 1

    # 2. Compute rigorous upper bound n * (sum_B w(B) y_B - R_sel_lo) <= target
    sum_wy = Fraction(0)
    for bi, B in enumerate(lights):
        sum_wy += Fraction(1, z_L(B)) * y[bi]
    R_sel_iv = iv_sub(g_tab[0], g_tab[1])
    dual_ub_hi = Fraction(n) * (sum_wy - R_sel_iv[0])
    assert dual_ub_hi <= target, f"Dual ({label}): upper bound {fmt_rat(dual_ub_hi, 6)} > claimed target {target}"
    return checked_cols, delta3_skipped, dual_ub_hi, target


def verify_arm3(arm3, red_mode: str | None = None):
    override = Fraction(-1, 30) if red_mode == "d_nod3_tight" else None
    cols, d3, ub, tgt = verify_unbounded_dual(arm3, "D_NO_DELTA3_28_15", override_target=override)
    assert d3 == 10, f"Expected 10 Delta_3(15/28) partitions, got {d3}"
    print(f"[PASS] Arm 3 (D_NO_DELTA3_28_15): {cols} allowed partitions certified (10 Delta_3 partitions excluded); "
          f"for ALL a >= 0, 28*R(1, a) <= {tgt} (exact UB <= {fmt_rat(ub, 6)}).")


def verify_arm4(arm4, red_mode: str | None = None):
    for key, rec in arm4.items():
        override = Fraction(-1, 2) if (red_mode == "d_high_gamma" and key == "gamma_3_5_n20_m12") else None
        cols, d3, ub, tgt = verify_unbounded_dual(rec, key, override_target=override)
        assert d3 == 0
        print(f"[PASS] Arm 4 ({key}): {cols} non-prime partitions certified (UNBOUNDED a >= 0, NO Delta_3 cut); "
              f"{rec['n']}*R(1, a) <= {tgt} (exact UB <= {fmt_rat(ub, 6)}).")


def main() -> None:
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]
    elif len(sys.argv) != 1:
        raise SystemExit("Usage: python3 -I r24_rime_odd_pouly_gamma_check.py [--red <mode>]")

    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r24_rime_odd_pouly_gamma.json")
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    verify_arm1(data["arm1_odd_identity_cases"], red_mode=red_mode)
    verify_arm2(data["arm2_primal_28_15"], red_mode=red_mode)
    verify_arm3(data["arm3_dual_no_delta3_28_15"], red_mode=red_mode)
    verify_arm4(data["arm4_high_gamma_duals"], red_mode=red_mode)
    print("ALL 4 ARMS GREEN (ZERO FLOATS, PURE FRACTION ARITHMETIC).")


if __name__ == "__main__":
    main()
