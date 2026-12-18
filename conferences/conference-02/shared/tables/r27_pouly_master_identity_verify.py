#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for the Round 27 Track (1A)
Exact Analytic Odd-Pouly Master Identity, Dual-Parity Products, Closed-Form Dickman Law,
L^1 Fubini Obstruction, and 1-WL Colour-Refinement Discreteness certificate
(r27_pouly_master_identity_exact.json).

Built-in failing red controls (`--red1`, `--red2`, `--red3`) that MUST exit 1.
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def partitions(n: int, max_part: int = None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_L(L):
    c = {}
    p = 1
    for x in L:
        p *= x
        c[x] = c.get(x, 0) + 1
    for v in c.values():
        p *= math.factorial(v)
    return p


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**20):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_mul(a, b, scale=10**20):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return outward_round(min(c), max(c), scale)


def iv_scale(c: Fraction, a):
    return (c * a[0], c * a[1]) if c >= 0 else (c * a[1], c * a[0])


def iv_abs(a):
    if a[0] >= 0:
        return a
    if a[1] <= 0:
        return (-a[1], -a[0])
    return (Fraction(0), max(-a[0], a[1]))


def iv_overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]


def pi_iv(n_terms: int = 24):
    def atan_iv(m: int, nt: int):
        m2 = m * m
        p = Fraction(1, m)
        s = Fraction(0)
        for j in range(nt):
            t = p / (2 * j + 1)
            s = s + t if (j % 2 == 0) else s - t
            p /= m2
        rem = p / (2 * nt + 1)
        return s - rem, s + rem
    a5_lo, a5_hi = atan_iv(5, n_terms)
    a239_lo, a239_hi = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10**26)


def sqrt2_iv(scale: int = 10**26):
    # Integer isqrt gives exact 1-ULP enclosure of sqrt(2)
    s2 = 2 * scale * scale
    r = math.isqrt(s2)
    assert r * r <= s2 < (r + 1) * (r + 1)
    return (Fraction(r, scale), Fraction(r + 1, scale))


def sin_cos_point_iv(x: Fraction, pi_b, n_terms: int = 24):
    """Range-reduced exact Fraction interval for (sin(x), cos(x)) for ANY x >= 0."""
    # Reduce modulo 2*pi using midpoint of pi_b (exact integer k)
    p_lo, p_hi = pi_b
    two_p_lo, two_p_hi = 2 * p_lo, 2 * p_hi
    k = int(x / two_p_hi)
    # x - k * 2*pi lies in [x - k*two_p_hi, x - k*two_p_lo]
    x_lo = x - k * two_p_hi
    x_hi = x - k * two_p_lo
    # Further shift by -pi if > pi
    neg = False
    if x_lo >= p_hi:
        x_lo -= p_hi
        x_hi -= p_lo
        neg = True
    # Now x in [0, pi + tiny]. Compute sin and cos at endpoints by Taylor (converges fast on [0, 3.2]!).
    def sc_raw(t: Fraction):
        t2 = t * t
        s_term = t
        c_term = Fraction(1)
        s_val = Fraction(0)
        c_val = Fraction(0)
        for j in range(n_terms):
            if j % 2 == 0:
                s_val += s_term
                c_val += c_term
            else:
                s_val -= s_term
                c_val -= c_term
            s_term = s_term * t2 / ((2 * j + 2) * (2 * j + 3))
            c_term = c_term * t2 / ((2 * j + 1) * (2 * j + 2))
        s_rem = abs(s_term)
        c_rem = abs(c_term)
        return (s_val - s_rem, s_val + s_rem), (c_val - c_rem, c_val + c_rem)
    (s1_lo, s1_hi), (c1_lo, c1_hi) = sc_raw(x_lo)
    (s2_lo, s2_hi), (c2_lo, c2_hi) = sc_raw(x_hi)
    # On [0, pi], cos is decreasing; sin peaks at pi/2!
    s_lo, s_hi = min(s1_lo, s2_lo), max(s1_hi, s2_hi)
    hp_lo, hp_hi = p_lo / 2, p_hi / 2
    if x_lo <= hp_hi and x_hi >= hp_lo:
        s_hi = Fraction(1)
    c_lo, c_hi = min(c1_lo, c2_lo), max(c1_hi, c2_hi)
    if x_lo <= p_hi and x_hi >= p_lo:
        c_lo = Fraction(-1)
    if neg:
        s_lo, s_hi = -s_hi, -s_lo
        c_lo, c_hi = -c_hi, -c_lo
    return outward_round(s_lo, s_hi, 10**20), outward_round(c_lo, c_hi, 10**20)


def sin_cos_iv_arg(a_lo: Fraction, a_hi: Fraction, pi_b):
    """Enclosure of sin(t), cos(t) for t in [a_lo, a_hi] (width < 1e-18)."""
    if a_hi < 0:
        s, c = sin_cos_iv_arg(-a_hi, -a_lo, pi_b)
        return (-s[1], -s[0]), c
    if a_lo < 0:
        s1, c1 = sin_cos_iv_arg(Fraction(0), -a_lo, pi_b)
        s2, c2 = sin_cos_iv_arg(Fraction(0), a_hi, pi_b)
        return (min(-s1[1], s2[0]), max(-s1[0], s2[1])), (min(c1[0], c2[0]), max(c1[1], c2[1]))
    s1, c1 = sin_cos_point_iv(a_lo, pi_b)
    s2, c2 = sin_cos_point_iv(a_hi, pi_b)
    w = a_hi - a_lo
    # Lipschitz bound |sin'| <= 1, |cos'| <= 1 handles any critical point cleanly
    s = outward_round(min(s1[0], s2[0]) - w, max(s1[1], s2[1]) + w, 10**20)
    c = outward_round(min(c1[0], c2[0]) - w, max(c1[1], c2[1]) + w, 10**20)
    return s, c


def signed_subset_dp(L, m_max: int):
    """Exact integer signed subset-sum multiplicities dp[s] for s = 0..m_max."""
    dp = [0] * (m_max + 1)
    dp[0] = 1
    for x in L:
        if x <= m_max:
            for s in range(m_max, x - 1, -1):
                dp[s] -= dp[s - x]
    return dp


def verify_arm1_tent(arm: dict, pi_b, sq2_b, red1: bool):
    """Verify exact c_f = 8(chi_8(f)*sqrt(2) - 1)/(pi^2 f^2), sum c_f = 0, and Tent approximation."""
    F_max = arm["F_max"]
    p2_lo, p2_hi = iv_mul(pi_b, pi_b, 10**24)
    inv_p2 = outward_round(Fraction(1) / p2_hi, Fraction(1) / p2_lo, 10**24)
    # Tail bound: sum_{f > F_max odd} |c_f| <= 8*(sqrt(2)+1)/pi^2 * (1/(2*F_max))?
    # Note: sum_{f >= F_max+2 odd} 1/f^2 <= int_{F_max}^{inf} dx/(2 x^2) = 1/(2*F_max) (exact midpoint bound!).
    # Verify: for odd f >= F+2, 1/f^2 < (1/(f-1) - 1/(f+1))/2 -> telescoping sum = 1/(2*(F+1)) < 1/(2*F)!
    tail_factor = iv_mul((Fraction(8) * (sq2_b[0] + 1), Fraction(8) * (sq2_b[1] + 1)), inv_p2, 10**20)
    tail_ub = tail_factor[1] * Fraction(1, 2 * (F_max + 1))

    c_tab = {}
    c_sum = (Fraction(0), Fraction(0))
    for f in range(1, F_max + 1, 2):
        chi = 1 if (f % 8 in (1, 7)) else -1
        if chi == 1:
            num = (sq2_b[0] - 1, sq2_b[1] - 1)
        else:
            num = (-sq2_b[1] - 1, -sq2_b[0] - 1)
        cf = iv_scale(Fraction(8, f * f), iv_mul(num, inv_p2, 10**20))
        if red1 and f == 1:
            cf = (cf[0] + Fraction(1, 200), cf[1] + Fraction(1, 200))
        c_tab[f] = cf
        c_sum = iv_add(c_sum, cf)

    # Check |sum_{f<=F_max} c_f| <= tail_ub (since exact infinite sum == 0!)
    abs_csum_hi = iv_abs(c_sum)[1]
    if abs_csum_hi > tail_ub:
        raise AssertionError(f"Arm 1 FAIL: |sum c_f| <= {float(abs_csum_hi):.6e} exceeds exact tail bound {float(tail_ub):.6e}")

    # Check Tent T(u) = u/2 at exact rational grid points u = k/16 for k = 0..16
    # Cache cos(r * pi / 64) for r = 0..127 (since f*k*pi/64 is periodic mod 128 -> 128 evals instead of 3400!)
    cos_cache = {}
    for r in range(128):
        _, cos_cache[r] = sin_cos_iv_arg(Fraction(r, 64) * pi_b[0], Fraction(r, 64) * pi_b[1], pi_b)
    max_err_hi = Fraction(0)
    for k in range(0, 17):
        u = Fraction(k, 16)
        s_val = (Fraction(0), Fraction(0))
        for f in range(1, F_max + 1, 2):
            cos_iv = cos_cache[(f * k) % 128]
            s_val = iv_add(s_val, iv_mul(c_tab[f], cos_iv, 10**18))
        diff = iv_sub(s_val, (u / 2, u / 2))
        err_hi = iv_abs(diff)[1]
        if err_hi > tail_ub:
            raise AssertionError(f"Arm 1 FAIL at u={u}: |S_F(u) - u/2| <= {float(err_hi):.6e} > tail_ub {float(tail_ub):.6e}")
        if err_hi > max_err_hi:
            max_err_hi = err_hi

    print(f"  [PASS] Arm 1 (Tent Fourier F_max={F_max}): |sum c_f| <= {float(abs_csum_hi):.6e} <= tail {float(tail_ub):.6e}; "
          f"max_{{u=k/16}} |S_F(u)-u/2| <= {float(max_err_hi):.6e} <= tail")


def verify_arm2_dual_parity(arm: dict, pi_b, red3: bool):
    """Verify exact Q_{g_lin}(L) == 0 on ALL odd composites + exact even cos & odd sin products."""
    for n in arm["ns"]:
        parts = list(partitions(n))
        m_half = (n - 1) // 2
        # Precompute cos(f*pi*(1-2s/n)/4) - 1 and sin(m*pi*(1-2s/n)/2) for s=0..m_half
        # and sin(f*pi*x/(4n)) and sin(m*pi*x/(2n)) for x=1..n
        cos_g = {}
        sin_e = {}
        for f in arm["even_fs"]:
            cos_g[f] = []
            for s in range(m_half + 1):
                u = Fraction(n - 2 * s, n)
                _, c_iv = sin_cos_iv_arg(Fraction(f, 4) * u * pi_b[0], Fraction(f, 4) * u * pi_b[1], pi_b)
                cos_g[f].append((c_iv[0] - 1, c_iv[1] - 1))
            sin_e[f] = {}
            for x in range(1, n + 1):
                s_iv, _ = sin_cos_iv_arg(Fraction(f * x, 4 * n) * pi_b[0], Fraction(f * x, 4 * n) * pi_b[1], pi_b)
                sin_e[f][x] = s_iv

        sin_g = {}
        sin_o = {}
        for m in arm["odd_ms"]:
            sin_g[m] = []
            for s in range(m_half + 1):
                u = Fraction(n - 2 * s, n)
                s_iv, _ = sin_cos_iv_arg(Fraction(m, 2) * u * pi_b[0], Fraction(m, 2) * u * pi_b[1], pi_b)
                sin_g[m].append(s_iv)
            sin_o[m] = {}
            for x in range(1, n + 1):
                s_iv, _ = sin_cos_iv_arg(Fraction(m * x, 2 * n) * pi_b[0], Fraction(m * x, 2 * n) * pi_b[1], pi_b)
                sin_o[m][x] = s_iv

        n_odd_comp = 0
        n_even = 0
        for L in parts:
            dp = signed_subset_dp(L, m_half)
            k = len(L)
            if k % 2 == 1:
                # 1. Exact pure-Fraction Q_{g_lin}(L)
                q_lin = sum(dp[s] * Fraction(n - 2 * s, 2 * n) for s in range(m_half + 1))
                if k == 1:
                    if q_lin != Fraction(1, 2):
                        raise AssertionError(f"Prime Q_glin mismatch at n={n}: {q_lin}")
                else:
                    n_odd_comp += 1
                    if q_lin != Fraction(0):
                        raise AssertionError(f"Odd composite Q_glin != 0 at n={n}, L={L}: {q_lin}")
                # 2. Exact odd-length Q_{sin(m*pi*u/2)}(L) == (-4)^((k-1)/2) prod sin(m*pi*x/(2n))
                scale_o = Fraction(1) if red3 else Fraction((-4) ** ((k - 1) // 2))
                for m in arm["odd_ms"]:
                    lhs = (Fraction(0), Fraction(0))
                    for s in range(m_half + 1):
                        if dp[s] != 0:
                            lhs = iv_add(lhs, iv_scale(Fraction(dp[s]), sin_g[m][s]))
                    prod = (Fraction(1), Fraction(1))
                    for x in L:
                        prod = iv_mul(prod, sin_o[m][x], 10**18)
                    rhs = iv_scale(scale_o, prod)
                    if not iv_overlap(lhs, rhs):
                        raise AssertionError(f"Arm 2 FAIL odd sin product at n={n}, L={L}, m={m}")
            else:
                n_even += 1
                scale_e = Fraction((-4) ** (k // 2), 2)
                for f in arm["even_fs"]:
                    lhs = (Fraction(0), Fraction(0))
                    for s in range(m_half + 1):
                        if dp[s] != 0:
                            lhs = iv_add(lhs, iv_scale(Fraction(dp[s]), cos_g[f][s]))
                    prod = (Fraction(1), Fraction(1))
                    for x in L:
                        prod = iv_mul(prod, sin_e[f][x], 10**18)
                    rhs = iv_scale(scale_e, prod)
                    if not iv_overlap(lhs, rhs):
                        raise AssertionError(f"Arm 2 FAIL even cos product at n={n}, L={L}, f={f}")
        print(f"  [PASS] Arm 2 (n={n}): 1 prime (Q_glin=1/2), {n_odd_comp} odd composites (ALL Q_glin=0 & odd sin-prod exact), "
              f"{n_even} even partitions (ALL even cos-prod exact)")


def verify_arm3_dickman_formula(arm: dict, pi_b, red2: bool):
    """Verify exact closed-form n*R_f^(n)(1) == -2n sin(f*pi/(4n)) sin((n-1)f*pi/(4n)) against full partition sum."""
    sign_mult = Fraction(2) if red2 else Fraction(-2)
    for n in arm["ns"]:
        parts = list(partitions(n))
        even_parts = [(L, z_L(L)) for L in parts if len(L) % 2 == 0]
        for f in arm["fs"]:
            s_tab = {}
            for x in range(1, n + 1):
                s_iv, _ = sin_cos_iv_arg(Fraction(f * x, 4 * n) * pi_b[0], Fraction(f * x, 4 * n) * pi_b[1], pi_b)
                s_tab[x] = s_iv
            lhs = (Fraction(0), Fraction(0))
            for L, z in even_parts:
                prod = (Fraction(1), Fraction(1))
                for x in L:
                    prod = iv_mul(prod, s_tab[x], 10**18)
                coeff = Fraction(n * ((-4) ** (len(L) // 2)), z)
                lhs = iv_add(lhs, iv_scale(coeff, prod))
            s1, _ = sin_cos_iv_arg(Fraction(f, 4 * n) * pi_b[0], Fraction(f, 4 * n) * pi_b[1], pi_b)
            s2, _ = sin_cos_iv_arg(Fraction((n - 1) * f, 4 * n) * pi_b[0], Fraction((n - 1) * f, 4 * n) * pi_b[1], pi_b)
            rhs = iv_scale(sign_mult * n, iv_mul(s1, s2, 10**18))
            if not iv_overlap(lhs, rhs):
                raise AssertionError(f"Arm 3 FAIL at n={n}, f={f}: lhs=[{float(lhs[0]):.10f},{float(lhs[1]):.10f}] vs rhs=[{float(rhs[0]):.10f},{float(rhs[1]):.10f}]")
        print(f"  [PASS] Arm 3 (n={n}, {len(even_parts)} even partitions, fs={arm['fs']}): exact closed-form n*R_f^(n)(1) matches partition sum")


def verify_arm4_L1_obstruction(arm: dict, pi_b):
    """Exact pure-Fraction interval DP certifying E_{S_n}[|R_f|] = (n/2)([t^n]e^{+S} + [t^n]e^{-S})."""
    n = arm["n"]
    for f_str, lb_str in arm["lower_bounds"].items():
        f = int(f_str)
        lb = Fraction(lb_str)
        c = [(Fraction(0), Fraction(0))]
        for r in range(1, n + 1):
            s_iv, _ = sin_cos_iv_arg(Fraction(f * r, 4 * n) * pi_b[0], Fraction(f * r, 4 * n) * pi_b[1], pi_b)
            c.append(iv_scale(Fraction(2), iv_abs(s_iv)))
        ap = [(Fraction(0), Fraction(0))] * (n + 1)
        am = [(Fraction(0), Fraction(0))] * (n + 1)
        ap[0] = (Fraction(1), Fraction(1))
        am[0] = (Fraction(1), Fraction(1))
        for m in range(1, n + 1):
            sp = (Fraction(0), Fraction(0))
            sm = (Fraction(0), Fraction(0))
            for r in range(1, m + 1):
                sp = iv_add(sp, iv_mul(c[r], ap[m - r], 10**18))
                sm = iv_sub(sm, iv_mul(c[r], am[m - r], 10**18))
            ap[m] = outward_round(sp[0] / m, sp[1] / m, 10**18)
            am[m] = outward_round(sm[0] / m, sm[1] / m, 10**18)
        val = iv_scale(Fraction(n, 2), iv_add(ap[n], am[n]))
        if val[0] <= lb:
            raise AssertionError(f"Arm 4 FAIL at n={n}, f={f}: E[|R_f|] in [{float(val[0]):.6f}, {float(val[1]):.6f}] not > {lb}")
        print(f"  [PASS] Arm 4 (n={n}, f={f:2d}): E_S_{n}[|R_{f}|] in [{float(val[0]):.6f}, {float(val[1]):.6f}] > {lb}")


def verify_arm5_wl_discrete(arm: dict):
    """Exact integer 1-WL colour refinement verifying Cr == N (3 iters, both unscaled & z(B)-scaled)."""
    for case in arm["cases"]:
        n, m = case["n"], case["m"]
        parts = list(partitions(n))
        p_idx = {L: i for i, L in enumerate(parts)}
        n_cols = len(parts) - 1
        prefs = [()]
        for s in range(1, m + 1):
            prefs.extend(partitions(s))
        n_rows = len(prefs)
        rem_cache = {rem: [(R, z_L(R)) for R in partitions(rem)] for rem in range(n - m, n + 1)}
        for scaled in (False, True):
            row_adj = [[] for _ in range(n_rows)]
            col_adj = [[] for _ in range(n_cols)]
            for i in range(1, len(parts)):
                wt = z_L(parts[i])
                row_adj[0].append((i - 1, wt))
                col_adj[i - 1].append((0, wt))
            for r in range(1, n_rows):
                B = prefs[r]
                zB = 1 if scaled else z_L(B)
                for R, zR in rem_cache[n - sum(B)]:
                    L = tuple(sorted(B + R, reverse=True))
                    idx = p_idx[L]
                    if idx == 0:
                        continue
                    wt = zB * zR
                    row_adj[r].append((idx - 1, wt))
                    col_adj[idx - 1].append((r, wt))
            row_c = [0] + [1] * (n_rows - 1)
            col_c = [0] * n_cols
            iters = 0
            for it in range(1, 20):
                r_sigs, new_r = {}, [0] * n_rows
                for r in range(n_rows):
                    sig = (row_c[r], tuple(sorted((col_c[c], wt) for c, wt in row_adj[r])))
                    if sig not in r_sigs:
                        r_sigs[sig] = len(r_sigs)
                    new_r[r] = r_sigs[sig]
                c_sigs, new_c = {}, [0] * n_cols
                for c in range(n_cols):
                    sig = (col_c[c], tuple(sorted((new_r[r], wt) for r, wt in col_adj[c])))
                    if sig not in c_sigs:
                        c_sigs[sig] = len(c_sigs)
                    new_c[c] = c_sigs[sig]
                iters = it
                if len(r_sigs) == len(set(row_c)) and len(c_sigs) == len(set(col_c)):
                    break
                row_c, col_c = new_r, new_c
            if len(set(row_c)) != n_rows or len(set(col_c)) != n_cols:
                raise AssertionError(f"Arm 5 FAIL at n={n}, scaled={scaled}: expected discrete {n_rows}/{n_cols}, got {len(set(row_c))}/{len(set(col_c))}")
        print(f"  [PASS] Arm 5 (n={n}, m={m}): 1-WL discrete BEFORE & AFTER z(B) scaling (rows {n_rows}->{n_rows}, cols {n_cols}->{n_cols}, {iters} iters)")


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r27_pouly_master_identity_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    pi_b = pi_iv(24)
    sq2_b = sqrt2_iv(10**26)
    print(f"=== r27_pouly_master_identity_exact verifier (STDLIB-ONLY, ZERO-FLOAT) ===")
    verify_arm1_tent(data["arm1_tent"], pi_b, sq2_b, red1=red1)
    verify_arm2_dual_parity(data["arm2_dual_parity"], pi_b, red3=red3)
    verify_arm3_dickman_formula(data["arm3_dickman_formula"], pi_b, red2=red2)
    verify_arm4_L1_obstruction(data["arm4_L1_obstruction"], pi_b)
    verify_arm5_wl_discrete(data["arm5_wl_discrete"])
    print(f"ALL 5 ARMS CERTIFIED ZERO-FLOAT IN {time.time() - t0:.2f}s!")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"VERIFICATION FAILED: {e}", file=sys.stderr)
        sys.exit(1)
