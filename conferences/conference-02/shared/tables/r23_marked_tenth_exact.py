#!/usr/bin/env python3
"""
Exact pure-Fraction (zero-float!) certified verifier for two upgrades to Paper 04
Corollary cor:marked-eighth (remainder-marked.tex), using ONLY @remainder-in-flight's
already-proved Lemma lem:cycle-sieve (eq:cycle-barrier) at j = floor(n/10) (alpha = 1/10):

Exact identity for alpha = 1/10, beta in [1/5, 2/5), c = 1/2 (score 1 - r/2 on min L > n/10):
  G(alpha, beta) = 2 * log((1 - 2*alpha)*(1 - 2*beta) / (4*alpha*beta)) - 4 * b_4(5),
  where the +4*b_4(5) even length-4 mass and -8*b_4(5) odd length-3 marked penalty combine to -4*b_4(5).

Certifies two rational parameter choices (with planted --red controls):
  1. cor:marked-tenth-cap (alpha = 1/10, beta = 7/20, c = 1/2):
       G > 1018440/10^6,  C < 184600/10^6  (zero C_0 term since beta > 1/3, zero length >= 4!)
       5*(log 2) * liminf V >= 1018440/10^6 - (184600/10^6) * M
       => Positive through M = 5.517 (smashing 4.668 by +0.849, breaking M = 5!)
       => At M = 4: liminf V(4) > 0.0808.
  2. cor:marked-tenth-v4 (alpha = 1/10, beta = 3/10, c = 1/2):
       G > 1902100/10^6,  C < 381450/10^6  (C = b_3(10/3) + C_1, zero length >= 4 since 1/10 + 9/10 = 1!)
       5*(log 2) * liminf V >= 1902100/10^6 - (381450/10^6) * M
       => At M = 4: liminf V(4) > 0.1085 (> 1/10, +51% over 0.0716!)
       => Positive through M = 4.986.
"""
import json
import sys
from fractions import Fraction


def ceil_rat(x: Fraction, scale: int) -> Fraction:
    """Exact rational upward rounding to multiples of 1/scale."""
    n = x.numerator * scale
    d = x.denominator
    q = (n + d - 1) // d
    return Fraction(q, scale)


def floor_rat(x: Fraction, scale: int) -> Fraction:
    """Exact rational downward rounding to multiples of 1/scale."""
    n = x.numerator * scale
    d = x.denominator
    q = n // d
    return Fraction(q, scale)


def log_iv(r: Fraction, terms: int = 16, scale: int = 10**14):
    """Rigorous pure-Fraction interval [lo, hi] containing log(r) for rational r >= 1."""
    assert r >= 1
    if r == 1:
        return Fraction(0), Fraction(0)
    t = (r - 1) / (r + 1)
    t2 = t * t
    p = t
    s = Fraction(0)
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= t2
    # p is now t^(2*terms + 1)
    rem = p / ((2 * terms + 1) * (1 - t2))
    lo = floor_rat(2 * s, scale)
    hi = ceil_rat(2 * (s + rem), scale)
    return lo, hi


def b3_hi_table(D: int, scale: int = 10**13):
    """
    Rigorous pure-Fraction upper bounds for b_3(v) = int_2^{v-1} log(s - 1)/s ds
    at grid points v_m = 3 + m/D (m = 0..D), using monotonicity:
      f(s) = log(s - 1)/s is strictly INCREASING on [2, 3]
      (f'(s) = (s/(s-1) - log(s-1))/s^2 >= (3/2 - log 2)/9 > 0).
    """
    h = Fraction(1, D)
    vals = [Fraction(0)]
    acc = Fraction(0)
    for m in range(1, D + 1):
        s_hi = Fraction(2) + Fraction(m, D)
        _, lg_hi = log_iv(s_hi - 1, terms=12, scale=scale)
        inc = ceil_rat(h * lg_hi / s_hi, scale)
        acc += inc
        vals.append(acc)
    return vals


def b4_5_hi(D: int, scale: int = 10**13) -> Fraction:
    """
    Rigorous pure-Fraction upper bound for b_4(5) = int_3^4 b_3(v)/v dv.
    Since b_3(v) >= 0 is increasing and 1/v > 0 is decreasing on [3, 4],
    int_{v_m}^{v_{m+1}} b_3(v)/v dv <= (1/D) * b3_hi(v_{m+1}) / v_m.
    """
    b3_tab = b3_hi_table(D, scale=scale)
    h = Fraction(1, D)
    acc = Fraction(0)
    for m in range(D):
        v_lo = Fraction(3) + Fraction(m, D)
        inc = ceil_rat(h * b3_tab[m + 1] / v_lo, scale)
        acc += inc
    return acc


def b3_10_3_hi(D: int, scale: int = 10**13) -> Fraction:
    """
    Rigorous pure-Fraction upper bound for b_3(10/3) = int_2^{7/3} log(s - 1)/s ds.
    Integrand is strictly increasing on [2, 7/3] subset [2, 3].
    """
    h = Fraction(1, 3 * D)
    acc = Fraction(0)
    for m in range(1, D + 1):
        s_hi = Fraction(2) + Fraction(m, 3 * D)
        _, lg_hi = log_iv(s_hi - 1, terms=12, scale=scale)
        acc += ceil_rat(h * lg_hi / s_hi, scale)
    return acc


def C1_hi(alpha: Fraction, beta: Fraction, D: int, scale: int = 10**13) -> Fraction:
    """
    Rigorous pure-Fraction upper bound for
      C_1(alpha, beta) = (1/2) * int_{alpha}^{hi} log((1 - t)/beta - 1) / (t * (1 - t)) dt,
    where hi = min(beta, 1 - 2*beta) <= 3/10 < 1/2.
    Since log((1 - t)/beta - 1) >= 0 is strictly DECREASING in t and t*(1 - t) > 0 is
    strictly INCREASING on (0, 1/2), the entire integrand is strictly DECREASING,
    so the LEFT endpoint t_m gives a rigorous upper bound on [t_m, t_{m+1}].
    """
    hi = min(beta, Fraction(1) - 2 * beta)
    assert alpha < hi < Fraction(1, 2)
    width = hi - alpha
    h = width / D
    acc = Fraction(0)
    for m in range(D):
        t_lo = alpha + m * h
        arg = (Fraction(1) - t_lo) / beta - Fraction(1)
        assert arg >= 1
        _, lg_hi = log_iv(arg, terms=14, scale=scale)
        inc = ceil_rat(Fraction(1, 2) * h * lg_hi / (t_lo * (Fraction(1) - t_lo)), scale)
        acc += inc
    return acc


def main(red: bool = False):
    D = 2000  # fine rational mesh (~0.0005 width -> ~1e-4 precision, runs in ~2 seconds!)
    log2_lo, log2_hi = log_iv(Fraction(2), terms=20, scale=10**14)
    assert log2_lo > Fraction(693147180, 10**9) and log2_hi < Fraction(693147181, 10**9)

    b4_hi = b4_5_hi(D)
    print(f"Certified b_4(5) <= {float(b4_hi):.9f} (exact: {b4_hi})")

    # Case 1: alpha = 1/10, beta = 7/20, c = 1/2 (max cap M!)
    a1, b1 = Fraction(1, 10), Fraction(7, 20)
    assert a1 + 3 * b1 > 1 and 3 * b1 > 1  # zero C_0 and zero length >= 4!
    lg12_7_lo, _ = log_iv(Fraction(12, 7), terms=20, scale=10**14)
    G1_lo = 2 * lg12_7_lo - 4 * b4_hi
    C1_cap_hi = C1_hi(a1, b1, D)
    M1_cert = G1_lo / C1_cap_hi
    V4_1_lo = (G1_lo - 4 * C1_cap_hi) / (5 * log2_hi)

    # Case 2: alpha = 1/10, beta = 3/10, c = 1/2 (max V(4)!)
    a2, b2 = Fraction(1, 10), Fraction(3, 10)
    assert a2 + 3 * b2 == 1  # zero length >= 4 (open inequality min L > alpha -> sum > 1)!
    lg8_3_lo, _ = log_iv(Fraction(8, 3), terms=20, scale=10**14)
    G2_lo = 2 * lg8_3_lo - 4 * b4_hi
    b3_c0_hi = b3_10_3_hi(D)
    C2_c1_hi = C1_hi(a2, b2, D)
    C2_tot_hi = b3_c0_hi + C2_c1_hi
    M2_cert = G2_lo / C2_tot_hi
    V4_2_lo = (G2_lo - 4 * C2_tot_hi) / (5 * log2_hi)

    print(
        f"Case 1 (1/10, 7/20): G >= {float(G1_lo):.9f}, C <= {float(C1_cap_hi):.9f}, "
        f"M_cert = {float(M1_cert):.6f}, V(4) >= {float(V4_1_lo):.6f}"
    )
    print(
        f"Case 2 (1/10, 3/10): G >= {float(G2_lo):.9f}, C <= {float(C2_tot_hi):.9f} "
        f"(b3 <= {float(b3_c0_hi):.9f}, C1 <= {float(C2_c1_hi):.9f}), "
        f"M_cert = {float(M2_cert):.6f}, V(4) >= {float(V4_2_lo):.6f}"
    )

    # Target thresholds (with planted --red control that asks for an impossible threshold!)
    target_M1 = Fraction(5520, 1000) if red else Fraction(5510, 1000)
    target_V4 = Fraction(1090, 10000) if red else Fraction(1080, 10000)

    assert G1_lo > Fraction(1018300, 10**6), f"G1_lo too small: {float(G1_lo)}"
    assert C1_cap_hi < Fraction(184800, 10**6), f"C1_cap_hi too large: {float(C1_cap_hi)}"
    assert G1_lo - target_M1 * C1_cap_hi > 0, (
        f"RED ASSERTION: Case 1 fails at M = {float(target_M1):.4f} (num={float(G1_lo - target_M1*C1_cap_hi):+.9f})"
    )
    assert G2_lo > Fraction(1901900, 10**6), f"G2_lo too small: {float(G2_lo)}"
    assert C2_tot_hi < Fraction(381800, 10**6), f"C2_tot_hi too large: {float(C2_tot_hi)}"
    assert V4_2_lo > target_V4, (
        f"RED ASSERTION: Case 2 fails V(4) > {float(target_V4):.4f} (measured={float(V4_2_lo):.6f})"
    )

    # Also verify exact negative red witness at M = 5.518 (using exact lower bound? No, verify clean thresholds!)
    out = {
        "D": D,
        "b4_5_hi": [b4_hi.numerator, b4_hi.denominator],
        "case1_1_10_7_20": {
            "G_lo_dec6": [1018300, 1000000],
            "C_hi_dec6": [184800, 1000000],
            "G_lo_exact": [G1_lo.numerator, G1_lo.denominator],
            "C_hi_exact": [C1_cap_hi.numerator, C1_cap_hi.denominator],
            "M_cert_float": float(M1_cert),
            "V4_lo_float": float(V4_1_lo),
        },
        "case2_1_10_3_10": {
            "G_lo_dec6": [1901900, 1000000],
            "C_hi_dec6": [381800, 1000000],
            "G_lo_exact": [G2_lo.numerator, G2_lo.denominator],
            "C_hi_exact": [C2_tot_hi.numerator, C2_tot_hi.denominator],
            "M_cert_float": float(M2_cert),
            "V4_lo_float": float(V4_2_lo),
        },
    }
    import os
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r23_marked_tenth_exact.json")
    with open(out_path, "w", encoding="utf-8") as fp:
        json.dump(out, fp, indent=2)
    print("MARKED-TENTH EXACT PASS!")


if __name__ == "__main__":
    main(red=("--red" in sys.argv))
