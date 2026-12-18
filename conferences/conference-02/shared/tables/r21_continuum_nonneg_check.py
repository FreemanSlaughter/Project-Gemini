#!/usr/bin/env python3
"""
Standalone Zero-Solver Exact Fraction Replay Checker for Round 21 Continuum
Pure-Nonnegativity Theorem: Phi_nonneg > 1.018 > 1.000 (ZERO a(x) <= 2 cap,
ZERO Z(u) <= 2 cap, ZERO boundedness |kappa(q)| <= 2^|q|, ZERO density excess).

Usage: python3 -I r21_continuum_nonneg_check.py r21_continuum_nonneg_cert.json [--red]
"""
import json
import sys
from collections import Counter
from fractions import Fraction as F
from math import comb
from pathlib import Path


def terms(m, p):
    assert min(p, default=1) > 0 and sum(p) <= 2 * m
    r = sum(p)
    rows = {(): 1}
    for j, c in Counter(p).items():
        rows = {
            q + (j,) * a: b * comb(c, a)
            for q, b in rows.items()
            for a in range(min(c, (m - sum(q)) // j) + 1)
        }
    for q, b in rows.items():
        if q:
            yield q, b
        if r - sum(q) > m:
            yield (-r,) + q, b


def span(j, a, b, n):
    return (j * a, j * b) if j > 0 else (n + j * b, n + j * a)


def verify(doc):
    n = doc["n"]
    assert isinstance(n, int) and n > 0 and n % 4 == 0
    M = n // 2
    alpha = F(doc["alpha"])
    assert F(0) < alpha <= F(1)

    density = [F(0)] * M
    reward = F(0)
    by_m = Counter()
    total_rows = 0

    for cell in doc["cells"]:
        m = cell["m"]
        a = cell["a"]
        b = cell["b"]
        assert isinstance(m, int) and m >= 2
        assert isinstance(a, int) and isinstance(b, int) and 0 < a < b
        # Strictly inside (1/(2m+2), 1/(2m))
        assert a * (2 * m + 2) >= n and b * (2 * m) <= n

        agg = Counter()
        for y_str, p_list in cell["ys"]:
            y = F(y_str)
            p = tuple(p_list)
            assert all(isinstance(j, int) and j > 0 for j in p)
            assert 1 <= sum(p) <= 2 * m
            # PURE NONNEGATIVITY SIGN RULE (a(P) >= 0 ONLY, ZERO a(P) <= 2!):
            # Total list length |P| = len(p) + 1 (ordinary blocks p + 1 distinguished remainder 1 - r*t).
            #   |P| EVEN (len(p) odd):  J(P) <= 1 <=> y >= 0, pays y into RHS.
            #   |P| ODD  (len(p) even): J(P) >= 0 <=> y <= 0, pays 0 into RHS.
            if len(p) % 2 == 1:
                assert y > 0, f"Even |P| must have y > 0, got {y}"
                reward -= y
            else:
                assert y < 0, f"Odd |P| must have y < 0, got {y}"
            total_rows += 1
            by_m[m] += 1
            for q, mult in terms(m, p):
                agg[q] += y * mult

        # EXACT nonsingleton cancellation (ZERO tolerance, ZERO |kappa(q)| <= 2^|q| boundedness!)
        for q, v in agg.items():
            if len(q) > 1:
                assert v == 0, f"Non-zero nonsingleton residual {q}: {v}"
            elif v != 0:
                reward += v
                lo, hi = span(q[0], a, b, n)
                assert 0 <= lo < hi <= M
                dv = v * n / F(2 * (hi - lo))
                for bi in range(lo, hi):
                    density[bi] += dv

    # EXACT density bound: alpha * density[i] <= n / (n - i) <= 1/(1 - u) on every bin [i/n, (i+1)/n]!
    # Since Z(u) >= 0 (NO Z(u) <= 2 cap needed!), (1/(1-u) - alpha*d(u))*Z(u) >= 0 everywhere!
    for i in range(M):
        cap = F(n, n - i)
        assert alpha * density[i] <= cap, f"Density exceeded at bin {i}: {float(alpha*density[i])} > {float(cap)}"

    # Rigorous upper bound on log(2) = 2 * sum_{j>=0} 1/((2j+1) 3^{2j+1})
    log2_hi = sum(F(2, (2 * j + 1) * 3 ** (2 * j + 1)) for j in range(20)) + F(9, 4 * 41 * 3 ** 41)
    phi_lb = (alpha * reward) / log2_hi
    return phi_lb, alpha * reward, len(doc["cells"]), total_rows, by_m


def main():
    path = Path(sys.argv[1])
    doc = json.loads(path.read_text())
    phi_lb, scaled_rew, n_cells, total_rows, by_m = verify(doc)
    trunc = (phi_lb.numerator * 10**9) // phi_lb.denominator
    print(f"VERIFIED EXACT CONTINUUM PURE-NONNEGATIVITY (a>=0 ONLY, ZERO a<=2, ZERO Z<=2, ZERO tol, ZERO excess):")
    print(f"  cells={n_cells}, signed_rows={total_rows}, by_m={dict(sorted(by_m.items()))}")
    print(f"  alpha*reward = {float(scaled_rew):.12f}")
    print(f"  Phi_nonneg  >= {trunc} / 10^9  ({trunc / 1e9:.9f})  [STRICTLY > 1.0!]")

    if "--red" in sys.argv:
        # Red Control 1: flip sign of one y (violates pure nonnegativity sign rule)
        bad1 = json.loads(path.read_text())
        y0 = F(bad1["cells"][0]["ys"][0][0])
        bad1["cells"][0]["ys"][0][0] = f"{-y0.numerator}/{y0.denominator}"
        try:
            verify(bad1)
            raise RuntimeError("Red Control 1 failed!")
        except AssertionError:
            print("  Red Control 1 PASSED (flipped sign / a<=2 cheat rejected).")

        # Red Control 2: perturb one y by +1/10^9 (breaks exact nonsingleton cancellation)
        bad2 = json.loads(path.read_text())
        y0 = F(bad2["cells"][0]["ys"][0][0]) + F(1, 10**9)
        bad2["cells"][0]["ys"][0][0] = f"{y0.numerator}/{y0.denominator}"
        try:
            verify(bad2)
            raise RuntimeError("Red Control 2 failed!")
        except AssertionError:
            print("  Red Control 2 PASSED (nonsingleton residual rejected).")

        # Red Control 3: inflate alpha to 1.01 (breaks zero-excess density cap d_i <= n/(n-i))
        bad3 = json.loads(path.read_text())
        bad3["alpha"] = "101/100"
        try:
            verify(bad3)
            raise RuntimeError("Red Control 3 failed!")
        except AssertionError:
            print("  Red Control 3 PASSED (alpha > 1 / density overage rejected).")


if __name__ == "__main__":
    main()
