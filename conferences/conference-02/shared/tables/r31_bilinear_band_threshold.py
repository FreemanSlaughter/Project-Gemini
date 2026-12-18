"""Zero-float pure-int/Fraction verification of the Exact Bilinear-Band [alpha, beta]
Subset-Sum Parity-Breaking Theorem (Pure Level-alpha Type I + Bilinear Type-II
Subset-Sum Pinning, ZERO archimedean modes R_f / S_{2m} / E_b^+!).

Exact Finite-n & Continuum Dichotomy Theorem:
  Suppose 0 < alpha <= beta/2 and 1/3 <= beta <= 1/2 (in finite-n integer form:
  2*lo - 1 <= hi and 3*hi >= n - 1, with hi <= n//2).
  Take ANY nonnegative partition law 0 <= a(L) <= M on P_n satisfying:
    (1) Level-(lo-1) Type-I rows: sum_{C |- n-|B|} w(C) a(B+C) == 1 for all |B| < lo;
    (2) Bilinear subset-sum pinning: a(L) == 1 for every composite L having a proper
        nonempty subset S with lo <= sum(S) <= hi.
  Then by exact Mobius inclusion-exclusion over |B| < lo, EVERY composite L except
  near-half semiprimes (n-u, u) with hi < u <= n//2 either has a(L) == 1 or cancels
  identically (coefficient 0)! Hence:
      a((n,)) >= 1 - (M - 1) * sum_{hi < u <= n//2} (n / (u * (n - u)))   [exact in QQ!],
  and in the continuum (n -> inf):
      a_1 >= 1 - (M - 1) * log((1 - beta)/beta),   M_crit([alpha, beta]) = 1 + 1 / log((1 - beta)/beta).
  In particular:
    - beta = 1/2 ([1/4, 1/2] or [1/3, 1/2]): a_1 == 1 identically even at M = inf!
    - beta = 1/(1 + e^{1/3}) = 0.4174298...: exact crossing of unconditional BV M = 4!
    - beta = 1/(1 + e^{3/7}) = 0.3944675...: exact crossing of Maynard 3/5 cap M = 10/3!
    - beta = 1/3 ([1/6, 1/3]): M_crit = 1 + 1/log(2) = 2.442695 (clears M=2, fails M=10/3 & M=4).

Provenance: [Elementary Combinatorics + Exact Rational Verification | Finite-n Ewens
partition-simplex & continuum prime-factor model with Level-alpha Type I + exact
bilinear subset-sum pinning on [alpha, beta]; shifted-prime bilinear dispersion on
p + 2 = d*m in [X^alpha, X^beta] remains open in analytic number theory].

Usage:
  python3 -I r31_bilinear_band_threshold.py            # verify JSON matches exact replay
  python3 -I r31_bilinear_band_threshold.py --write    # regenerate JSON and verify
  python3 -I r31_bilinear_band_threshold.py --red-gap  # failing red: violate 2*lo-1 <= hi
  python3 -I r31_bilinear_band_threshold.py --red-tri  # failing red: violate 3*hi >= n-1 (triprime escapes)
  python3 -I r31_bilinear_band_threshold.py --red-m4   # failing red: claim beta=2/5 clears M=4
"""
from fractions import Fraction as F
from math import factorial
from collections import Counter
from functools import lru_cache
from pathlib import Path
import json
import sys
import time

assert __debug__


def rat(q):
    q = F(q)
    return dict(num=q.numerator, den=q.denominator)


@lru_cache(None)
def partitions(n, max_p=None):
    if max_p is None:
        max_p = n
    if n == 0:
        return [()]
    out = []
    for k in range(min(n, max_p), 0, -1):
        for rest in partitions(n - k, k):
            out.append((k,) + rest)
    return out


def ewens_w(L):
    cnt = Counter(L)
    den = 1
    for j, m in cnt.items():
        den *= factorial(m) * (j ** m)
    return F(1, den)


def has_subset_sum_in(L, lo, hi):
    if len(L) <= 1:
        return False
    sums = {0}
    for x in L:
        sums = sums | {s + x for s in sums}
    n = sum(L)
    return any(lo <= s <= hi for s in sums if 0 < s < n)


def check_mobius_cancellation_exact(n, lo, hi):
    """Exact verification in QQ of the Mobius inclusion-exclusion identity:
         sum_{|B| < lo} (-1)^len(B) w(B) * [sum_{C |- n-|B|} w(C) (a(B+C) - 1)] == 0.
    Computes the EXACT coefficient coeff[L] multiplying (a(L) - 1) for EVERY L |- n,
    and asserts that EVERY composite L with coeff[L] != 0 EITHER:
      (a) has a subset sum in [lo, hi] (so a(L) - 1 == 0 by bilinear pinning), OR
      (b) is an unpinned near-half semiprime (n-u, u) with hi < u <= n//2!
    """
    coeff = {L: F(0) for L in partitions(n)}
    for s in range(0, lo):
        for B in partitions(s):
            sgn_wB = ((-1) ** len(B)) * ewens_w(B)
            for C in partitions(n - s):
                L = tuple(sorted(B + C, reverse=True))
                coeff[L] += sgn_wB * ewens_w(C)
    # Prime (n,) must have exact coefficient 1/n!
    assert coeff[(n,)] == F(1, n)
    unpinned_nonsemi = []
    unpinned_semi = []
    for L, c_val in coeff.items():
        if L == (n,) or c_val == 0:
            continue
        if has_subset_sum_in(L, lo, hi):
            continue
        if len(L) == 2 and hi < L[1] <= n // 2:
            unpinned_semi.append((L, c_val))
        else:
            unpinned_nonsemi.append((L, c_val))
    assert not unpinned_nonsemi, f"Unpinned non-semiprime escaped at n={n}, [{lo},{hi}]: {unpinned_nonsemi[:5]}"
    # Verify exact semiprime weight formula: n * c_val == n / (u*(n-u)) (or n / (2*u^2) if u = n/2)
    semi_mass = F(0)
    for L, c_val in unpinned_semi:
        u = L[1]
        expected = F(1, 2 * u * u) if (2 * u == n) else F(1, u * (n - u))
        assert c_val == expected
        semi_mass += n * c_val
    # Resulting exact finite-n bound: a((n,)) >= 1 - (M - 1) * semi_mass
    return len(coeff), len(unpinned_semi), semi_mass


def log_rat_iv(num, den, terms=35):
    """Exact positive-series rational bracket for log(num/den) with num > den > 0:
       log(num/den) = 2 * sum_{j>=0} ((num-den)/(num+den))^{2j+1} / (2j+1)."""
    assert num > den > 0
    z = F(num - den, num + den)
    z2 = z * z
    lo = 2 * sum(z ** (2 * j + 1) / (2 * j + 1) for j in range(terms))
    # Tail <= 2 * z^{2*terms+1} / ((2*terms+1) * (1 - z^2))
    hi = lo + 2 * (z ** (2 * terms + 1)) / ((2 * terms + 1) * (1 - z2))
    return lo, hi


def run_all():
    t0 = time.time()
    red_gap = "--red-gap" in sys.argv
    red_tri = "--red-tri" in sys.argv
    red_m4 = "--red-m4" in sys.argv

    # 1. Exact finite-n Mobius cancellation verification across n in {19, 25, 29}!
    cases_spec = [
        (19, 5, 9, "full_[1/4,1/2]_M=inf"),
        (19, 4, 8, "band_[4/19,8/19]"),
        (25, 6, 12, "full_[6/25,12/25]_M=inf"),
        (25, 6, 11, "band_[6/25,11/25]"),
        (25, 5, 10, "band_[1/5,2/5]"),
        (25, 4, 8, "band_[4/25,8/25]"),
        (29, 7, 14, "full_[7/29,14/29]_M=inf"),
        (29, 6, 12, "band_[6/29,12/29]"),
        (29, 5, 10, "band_[5/29,10/29]"),
    ]
    finite_results = {}
    for n, lo, hi, tag in cases_spec:
        N_p, n_semi, semi_mass = check_mobius_cancellation_exact(n, lo, hi)
        M_crit = "INF" if semi_mass == 0 else rat(1 + F(1) / semi_mass)
        a1_M4 = rat(1 - 3 * semi_mass)
        a1_M103 = rat(1 - F(7, 3) * semi_mass)
        finite_results[f"n{n}_{tag}"] = dict(
            n=n, lo=lo, hi=hi, N_partitions=N_p,
            unpinned_semiprimes=n_semi,
            semi_mass=rat(semi_mass),
            M_crit=M_crit,
            a1_floor_M4=a1_M4,
            a1_floor_M103=a1_M103,
        )

    # Verify red controls on finite-n Mobius cancellation!
    if red_gap:
        # Violate 2*lo - 1 <= hi: n=25, lo=6, hi=10 -> 2*6-1=11 > 10 => (5,5,5,5,5) or (11,5,5,4) escapes!
        check_mobius_cancellation_exact(25, 6, 10)
        raise RuntimeError("red-gap did not fire")
    if red_tri:
        # Violate 3*hi >= n - 1: n=25, lo=3, hi=7 -> 3*7=21 < 24 => triprime (9,8,8) escapes!
        check_mobius_cancellation_exact(25, 3, 7)
        raise RuntimeError("red-tri did not fire")

    # 2. Exact continuum threshold M_crit([alpha, beta]) = 1 + 1 / log((1-beta)/beta)
    #    evaluated in pure Fraction arithmetic via positive series!
    cont_betas = [
        ("1/3_classical", F(1, 3)),
        ("395/1000_clears_Maynard_10_3", F(395, 1000)),
        ("2/5_exact", F(2, 5)),
        ("418/1000_clears_BV_M4", F(418, 1000)),
        ("9/20_strong_BV", F(9, 20)),
    ]
    cont_results = {}
    for label, beta in cont_betas:
        # (1 - beta) / beta
        ratio = (1 - beta) / beta
        lg_lo, lg_hi = log_rat_iv(ratio.numerator, ratio.denominator, terms=30)
        m_lo = 1 + F(1) / lg_hi
        m_hi = 1 + F(1) / lg_lo
        a1_M4_lo = 1 - 3 * lg_hi
        a1_M103_lo = 1 - F(7, 3) * lg_hi
        cont_results[label] = dict(
            beta=rat(beta),
            log_lo=rat(lg_lo), log_hi=rat(lg_hi),
            M_crit_lo=rat(m_lo), M_crit_hi=rat(m_hi),
            a1_M4_lo=rat(a1_M4_lo),
            a1_M103_lo=rat(a1_M103_lo),
        )
    # Exact key gates!
    assert F(cont_results["1/3_classical"]["M_crit_lo"]["num"], cont_results["1/3_classical"]["M_crit_lo"]["den"]) > F(244, 100)
    assert F(cont_results["1/3_classical"]["M_crit_hi"]["num"], cont_results["1/3_classical"]["M_crit_hi"]["den"]) < F(245, 100)
    assert F(cont_results["395/1000_clears_Maynard_10_3"]["M_crit_lo"]["num"], cont_results["395/1000_clears_Maynard_10_3"]["M_crit_lo"]["den"]) > F(10, 3)
    assert F(cont_results["2/5_exact"]["M_crit_hi"]["num"], cont_results["2/5_exact"]["M_crit_hi"]["den"]) < F(4, 1)
    assert F(cont_results["418/1000_clears_BV_M4"]["M_crit_lo"]["num"], cont_results["418/1000_clears_BV_M4"]["M_crit_lo"]["den"]) > F(4, 1)
    if red_m4:
        m_25_hi = F(cont_results["2/5_exact"]["M_crit_hi"]["num"], cont_results["2/5_exact"]["M_crit_hi"]["den"])
        assert m_25_hi > F(4, 1), "RED CONTROL FIRED: beta=2/5 gives M_crit = 1 + 1/log(3/2) < 3.467 < 4"
        raise RuntimeError("red-m4 did not fire")

    doc = dict(
        schema="r31_bilinear_band_threshold_v1",
        finite_n_exact=finite_results,
        continuum_exact=cont_results,
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())
    print(f"PASS ALL CHECKS in {time.time() - t0:.2f}s (9 finite-n exact Mobius proofs up to n=29 + 5 continuum gates; beta=0.395>10/3, beta=2/5<4, beta=0.418>4)")


if __name__ == "__main__":
    run_all()
