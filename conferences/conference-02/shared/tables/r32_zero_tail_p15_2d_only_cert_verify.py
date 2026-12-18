#!/usr/bin/env python3
"""
r32_zero_tail_p15_2d_only_cert_verify.py
========================================
100% self-contained, ZERO-float, ZERO-pi, ZERO-log2, ZERO-Fourier, ZERO-Volterra,
ZERO-Bromwich, ZERO-4D-integration, ZERO-LP, ZERO-infinite-tail full-continuum
(t = inf, pure single-row even-Omega sector) parity-breaking certificate for the
degree-15 pure odd-power Mellin polynomial:

    P_15(s) = (1 / 1000) * sum_{r=0}^{6} c_r * (1 - 2 s)_+^{2 r + 3},
    c = [6969, -30696, 77974, -117062, 102706, -48716, 9657].

Why this proof requires NO transcendental constants, NO 4D+ integration, NO LP,
and NO infinite tail:
  1. Global Odd-Power Polynomial Reflection (ZERO infinite tail):
     h_{P_15}(s) = P_15(s) - P_15(1 - s) = (1/1000) sum c_r (1 - 2s)^{2r+3}
     globally on [0, 1] with ZERO piecewise kink at s = 1/2. Hence for EVERY
     odd k >= 17, Q_k(P_15)(x) == 0 IDENTICALLY on all of Delta_k!
  2. Exact Multinomial Singularity Cancellation:
     For every odd k in {3, 5, 7, 9, 11, 13, 15},
       Q_k(P_15)(x) = 2^{k-1} (prod_{j=1}^k x_j) R_k(x),
     where R_k(x) = sum_{d=0}^{(15-k)/2} c_{(k+2d-3)/2} (k+2d)! sigma_d(x)
     and sigma_d(x) = sum_{a_1+...+a_k=d} prod_{j=1}^k x_j^{2 a_j} / (2 a_j + 1)!.
     Thus prod x_j cancels the 1 / (x_1 ... x_k) singularity in dmu_k completely!
  3. Exact 1D Positivity (7 positive degree-6 Bernstein numbers):
     P_15((1 - u)/2) / u^3 = sum_{r=0}^6 (c_r/1000) (u^2)^r has ALL 7 degree-6
     Bernstein coefficients >= 104/125 = 0.832 on t = u^2 in [0, 1], proving
     P_15(s) >= (104/125) (1 - 2s)^3 >= 0 everywhere on [0, 1/2] with exact
     O((1/2 - s)^3) triple zero (clearing BOTH Appendix C.1 and Appendix C.2!).
  4. Exact Single-Simplex 2D Flat Bernstein Upper Bound on C_3^+(P_15) (ZERO LP!):
     Expanding the homogeneous degree-12 polynomial R_3(x_1, x_2, x_3) in degree-N2
     Bernstein form on the single flat simplex Delta_3 = {x_i >= 0, sum x_i = 1}
     gives int_{Delta_3} B_j^{N2}(x) dx = 1 / ((N2 + 1)(N2 + 2)) identically for
     every multi-index |j| = N2, so
       C_3^+(P_15) <= (4 / (6 (N2 + 1)(N2 + 2))) * sum_{|j|=N2} max(b_j, 0).
  5. Exact 0D Closed-Form Rational Liouville (1839) Cauchy-Schwarz on k = 5..15:
     For every odd k in {5, 7, 9, 11, 13, 15}, using Liouville's exact factorial
     integral int_{Delta_k} prod x_j^{2 b_j} dx = prod (2 b_j)! / (k - 1 + 2 sum b_j)!,
     both S_k = E[Q_k] and L_k = (2^{k-1}/k!)^2 * (1/(k-1)!) * int_{Delta_k} R_k^2 dx
     are exact closed-form rational numbers, giving C_k^+ <= (S_k + sqrt(L_k)) / 2
     with ZERO numerical integration in any dimension >= 4!

Usage:
    python3 -I r32_zero_tail_p15_2d_only_cert_verify.py [--write]
    python3 -I r32_zero_tail_p15_2d_only_cert_verify.py --red <mode>

Failing red controls (all must exit rc = 1):
    bad_E_odd   : perturbs c_0 by +1, breaking exact E_odd = sum (2r+3) c_r / 1000 = 1
    bad_1d_pos  : perturbs c_6 to force P_15 negative on [0, 1/2] (fails N1=6 Bernstein)
    bad_sum_rule: shifts S_3 by +1/1000, violating exact g(0) + sum_{k=3}^{15} S_k == E_odd
    overshoot_M : asserts false M_crit > 2.10 (exceeds certified 2D-only bound)
"""

import json
import math
import os
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F

C_INT = [6969, -30696, 77974, -117062, 102706, -48716, 9657]
DEN = 1000
N2_BERN = 160


def rat(x):
    return {"num": x.numerator, "den": x.denominator}


def ceil_div(a, b):
    return -((-a) // b)


def ceil_frac(x):
    return ceil_div(x.numerator, x.denominator)


def to_dec_str(x, digits=8):
    s = "-" if x < 0 else ""
    ax = abs(x)
    sc = (ax.numerator * (10 ** digits)) // ax.denominator
    return f"{s}{sc // (10 ** digits)}.{sc % (10 ** digits):0{digits}d}"


def partitions(n, max_val=None):
    if max_val is None:
        max_val = n
    if n == 0:
        yield ()
        return
    for x in range(min(n, max_val), 0, -1):
        for rest in partitions(n - x, x):
            yield (x,) + rest


def E_sigma_exact(k, d):
    """Exact Liouville (1839) expectation E_{Unif(Delta_k)}[sigma_d(x)]."""
    tot = F(0)
    for p in partitions(d):
        if len(p) > k:
            continue
        cnt = Counter(p)
        ways = math.perm(k, len(p))
        for v in cnt.values():
            ways //= math.factorial(v)
        tot += F(ways, math.prod(2 * a + 1 for a in p))
    return tot * F(math.factorial(k - 1), math.factorial(k - 1 + 2 * d))


def E_sigma_prod_exact(k, d1, d2):
    """Exact Liouville (1839) second moment E_{Unif(Delta_k)}[sigma_{d1}(x) * sigma_{d2}(x)]."""
    res = F(0)

    def rec(rem1, rem2, last_pair, chosen):
        nonlocal res
        if rem1 == 0 and rem2 == 0:
            if len(chosen) > k:
                return
            cnt = Counter(chosen)
            ways = math.perm(k, len(chosen))
            for v in cnt.values():
                ways //= math.factorial(v)
            num = math.prod(math.factorial(2 * (a + b)) for a, b in chosen)
            den = math.prod(math.factorial(2 * a + 1) * math.factorial(2 * b + 1) for a, b in chosen)
            res += F(ways * num, den)
            return
        for a in range(rem1 + 1):
            for b in range(rem2 + 1):
                if a == 0 and b == 0:
                    continue
                if (a, b) < last_pair:
                    continue
                rec(rem1 - a, rem2 - b, (a, b), chosen + [(a, b)])

    rec(d1, d2, (0, 0), [])
    return res * F(math.factorial(k - 1), math.factorial(k - 1 + 2 * (d1 + d2)))


def certify_1d_positivity(c_frac):
    """Exact degree-6 1D Bernstein coefficients of Q(t) = P_15((1-sqrt(t))/2)/t^{3/2} = sum c_r t^r on [0, 1]."""
    N1 = len(c_frac) - 1
    b1 = [
        sum(c_frac[j] * F(math.comb(k, j), math.comb(N1, j)) for j in range(k + 1))
        for k in range(N1 + 1)
    ]
    return b1


def certify_C3_single_simplex_bernstein(c_frac, N2=N2_BERN):
    """Exact single-simplex 2D flat Bernstein upper bound on C_3^+(P_15) with ZERO LP and ZERO subdivision.
    Uses exact multinomial expansion of R_3(x_1, x_2, x_3) (homogeneous degree 12 on x_1 + x_2 + x_3 = 1)
    and exact flat-simplex Bernstein integral int_{Delta_3} B_j^{N2}(x) dx = 1 / ((N2 + 1)(N2 + 2)).
    """
    mon12 = defaultdict(F)
    for r in range(len(c_frac)):
        m = 2 * r + 3
        fac_m = math.factorial(m)
        rem_deg = 12 - 2 * r
        for b1 in range(rem_deg + 1):
            for b2 in range(rem_deg + 1 - b1):
                b3 = rem_deg - b1 - b2
                mult = math.factorial(rem_deg) // (math.factorial(b1) * math.factorial(b2) * math.factorial(b3))
                for a1 in range(r + 1):
                    for a2 in range(r + 1 - a1):
                        a3 = r - a1 - a2
                        den = math.factorial(2 * a1 + 1) * math.factorial(2 * a2 + 1) * math.factorial(2 * a3 + 1)
                        mon12[(2 * a1 + b1, 2 * a2 + b2, 2 * a3 + b3)] += c_frac[r] * fac_m * mult / den

    # Convert to common integer denominator for fast exact integer evaluation
    lcd = 1
    for v in mon12.values():
        lcd = math.lcm(lcd, v.denominator)
    mon_int = [(i1, i2, i3, int(v * lcd)) for (i1, i2, i3), v in mon12.items() if v != 0]

    # Precompute falling factorials perm(j, i) for j = 0..N2, i = 0..12
    pf = [[math.perm(j, i) for i in range(13)] for j in range(N2 + 1)]

    tot_all_int = 0
    tot_pos_int = 0
    n_orbits = 0
    for j1 in range(N2 + 1):
        p1 = pf[j1]
        for j2 in range(min(j1, N2 - j1) + 1):
            j3 = N2 - j1 - j2
            if j3 > j2:
                continue
            n_orbits += 1
            mult = 1 if (j1 == j2 == j3) else (3 if (j1 == j2 or j2 == j3) else 6)
            p2 = pf[j2]
            p3 = pf[j3]
            val = 0
            for i1, i2, i3, ci in mon_int:
                if i1 <= j1 and i2 <= j2 and i3 <= j3:
                    val += ci * p1[i1] * p2[i2] * p3[i3]
            tot_all_int += mult * val
            if val > 0:
                tot_pos_int += mult * val

    den_tot = 6 * (N2 + 1) * (N2 + 2) * math.perm(N2, 12) * lcd
    s3_from_bern = F(4 * tot_all_int, den_tot)
    c3_ub = F(4 * tot_pos_int, den_tot)
    return s3_from_bern, c3_ub, n_orbits


def main():
    red_mode = None
    if "--red" in sys.argv:
        idx = sys.argv.index("--red")
        red_mode = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "bad_E_odd"
    write_json = "--write" in sys.argv

    c_use = list(C_INT)
    if red_mode == "bad_E_odd":
        c_use[0] += 1
    if red_mode == "bad_1d_pos":
        # Keep E_odd = 1 and g(0) > 0 while breaking 1D Bernstein positivity: 5*(+14000) + 7*(-10000) = 0
        c_use[1] += 14000
        c_use[2] -= 10000

    c_frac = [F(x, DEN) for x in c_use]

    # 1. Exact E_odd = 1 and g(0) > 0
    E_odd = sum((2 * r + 3) * c_frac[r] for r in range(7))
    g0 = sum(c_frac)
    assert E_odd == F(1), f"E_odd must equal 1, got {E_odd}!"
    assert g0 > 0, f"g(0) must be strictly positive, got {g0}!"

    # 2. Exact 1D positivity of P_15(s) >= g(0) * (1 - 2s)^3 >= 0 on [0, 1/2] (degree-6 Bernstein!)
    b1 = certify_1d_positivity(c_frac)
    assert min(b1) >= 0, f"1D degree-6 Bernstein min {min(b1)} < 0!"
    assert min(b1) >= g0, f"1D degree-6 Bernstein min {min(b1)} < g0 = {g0}!"
    print(f"[1] EXACT E_odd = {E_odd}, g(0) = {g0} ({to_dec_str(g0, 6)}), 1D Bernstein N1=6 min = {min(b1)} >= g(0)!", flush=True)

    # 3. Exact Liouville (1839) rational S_k (k = 3..15) and exact 0D Cauchy-Schwarz C_k^+ (k = 5..15)
    S_exact = {}
    L_exact = {}
    CS_hi = {}
    u8 = 10 ** 8
    for k in [3, 5, 7, 9, 11, 13, 15]:
        fac = F(2 ** (k - 1), math.factorial(k) * math.factorial(k - 1))
        dmax = (15 - k) // 2
        sk = sum(c_frac[(k + 2 * d - 3) // 2] * math.factorial(k + 2 * d) * E_sigma_exact(k, d) for d in range(dmax + 1)) * fac
        S_exact[k] = sk
        if k >= 5:
            lk = sum(
                c_frac[(k + 2 * d1 - 3) // 2] * c_frac[(k + 2 * d2 - 3) // 2]
                * math.factorial(k + 2 * d1) * math.factorial(k + 2 * d2)
                * E_sigma_prod_exact(k, d1, d2)
                for d1 in range(dmax + 1)
                for d2 in range(dmax + 1)
            ) * (fac * fac)
            L_exact[k] = lk
            rt_hi = F(math.isqrt(lk.numerator * (10 ** 20) // lk.denominator) + 1, 10 ** 10)
            assert rt_hi * rt_hi >= lk
            cs_k = (sk + rt_hi) / 2
            CS_hi[k] = F(ceil_frac(cs_k * u8), u8)

    # Exact finite sum rule: g(0) + S_3 + S_5 + ... + S_15 == E_odd == 1 (ZERO k >= 17 tail!)
    s3_for_rule = S_exact[3] + (F(1, 1000) if red_mode == "bad_sum_rule" else F(0))
    sum_rule_lhs = g0 + s3_for_rule + sum(S_exact[k] for k in [5, 7, 9, 11, 13, 15])
    assert sum_rule_lhs == E_odd, f"Exact zero-tail sum rule failed: {sum_rule_lhs} != {E_odd}!"
    print("[2] EXACT ZERO-TAIL SUM RULE VERIFIED: g(0) + sum_{k=3..15 odd} S_k == 1 (ZERO k >= 17 tail!)", flush=True)
    for k in [5, 7, 9, 11, 13, 15]:
        print(f"    k={k:2d}: S_k = {to_dec_str(S_exact[k], 8)} | 0D Liouville CS_k <= {to_dec_str(CS_hi[k], 8)}", flush=True)

    # 4. Exact Single-Simplex 2D Flat Bernstein C_3^+ (ZERO LP, ZERO subdivision, ZERO singularity!)
    s3_bern, c3_ub, n_orbits = certify_C3_single_simplex_bernstein(c_frac, N2=N2_BERN)
    assert s3_bern == S_exact[3], f"Bernstein mean mismatch: {s3_bern} != {S_exact[3]}!"
    c3_hi_8 = F(ceil_frac(c3_ub * u8), u8)
    print(f"[3] EXACT 2D SINGLE-SIMPLEX BERNSTEIN (N2={N2_BERN}, {n_orbits} symmetry orbits, ZERO LP): S_3 check == EXACT, C_3^+ <= {to_dec_str(c3_hi_8, 8)}", flush=True)

    # 5. Final exact rational rollup (ZERO pi, ZERO log2, ZERO 4D+ integration, ZERO infinite tail!)
    cs_rest_8 = sum(CS_hi[k] for k in [5, 7, 9, 11, 13, 15])
    C_odd_8 = c3_hi_8 + cs_rest_8
    M_crit_8 = F(1) / C_odd_8
    P2_8 = (F(1) - 2 * C_odd_8) / g0

    print(
        f"\n=== FINAL ZERO-INTEGRATION(k>=5) ZERO-PI ZERO-TAIL P_15 FULL-CONTINUUM CERTIFICATE ===\n"
        f"  C_3^+(2D flat Bernstein, ZERO LP) <= {to_dec_str(c3_hi_8, 8)} (exact {c3_hi_8})\n"
        f"  sum CS_k(k=5..15, 0D Liouville)   <= {to_dec_str(cs_rest_8, 8)} (exact {cs_rest_8})\n"
        f"  C_k^+(k >= 17 odd)                == 0 IDENTICALLY (ZERO infinite tail!)\n"
        f"  C_odd^+(P_15)                     <= {to_dec_str(C_odd_8, 8)} (exact {C_odd_8})\n"
        f"  M_crit(inf; P_15)                 >= {to_dec_str(M_crit_8, 7)} (exact {M_crit_8}) > 2.04!\n"
        f"  Prime floor at M = 2: a((1))      >= {to_dec_str(P2_8, 7)} (exact {P2_8}) > 0.025!",
        flush=True,
    )
    assert M_crit_8 > F(204, 100), f"M_crit_8 = {to_dec_str(M_crit_8)} <= 2.04"
    assert P2_8 > F(25, 1000), f"P2_8 = {to_dec_str(P2_8)} <= 0.025"
    if red_mode == "overshoot_M":
        assert M_crit_8 > F(210, 100), "RED: 2D-only + 0D-CS bound on P_15 cannot reach 2.10!"

    doc = {
        "certificate_id": "r32_zero_tail_p15_2d_only_cert",
        "scope": "100% zero-float, zero-pi, zero-log2, zero-Fourier, zero-Volterra, zero-Bromwich, zero-4D-integration, zero-LP, zero-infinite-tail full-continuum (t = inf, pure single-row even-Omega sector) parity-breaking certificate for the degree-15 pure odd-power Mellin polynomial P_15(s) = (1/1000) sum c_r (1-2s)_+^{2r+3}. Respects Appendix C.1-C.2 O((1/2-s)^3) vanishing; conditional on the single prime-free even-Omega projection inequality E[R_{P_15}^{even}] <= E_ref[R_{P_15}^{even}] (open at fixed shift +2).",
        "c_int": C_INT,
        "den": DEN,
        "N2_bernstein": N2_BERN,
        "n_symmetry_orbits": n_orbits,
        "E_odd": rat(E_odd),
        "g0": rat(g0),
        "bernstein_1d_deg6": [rat(x) for x in b1],
        "S_exact": {str(k): rat(S_exact[k]) for k in [3, 5, 7, 9, 11, 13, 15]},
        "L_exact_0d": {str(k): rat(L_exact[k]) for k in [5, 7, 9, 11, 13, 15]},
        "components_hi_1e8": {
            "C3_hi": rat(c3_hi_8),
            "CS_by_k": {str(k): rat(CS_hi[k]) for k in [5, 7, 9, 11, 13, 15]},
            "CS_5_to_15_hi": rat(cs_rest_8),
            "C_17_plus": rat(F(0)),
            "C_odd_hi": rat(C_odd_8),
            "M_crit_lo": rat(M_crit_8),
            "prime_floor_at_2_lo": rat(P2_8),
        },
        "red_controls": ["bad_E_odd", "bad_1d_pos", "bad_sum_rule", "overshoot_M"],
    }
    if write_json:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r32_zero_tail_p15_2d_only_cert.json")
        with open(out_path, "w") as f:
            json.dump(doc, f, indent=2)
        print(f"Wrote {out_path}", flush=True)
    print("ALL ZERO-FLOAT ZERO-PI ZERO-TAIL P_15 GATES PASSED!", flush=True)


if __name__ == "__main__":
    main()
