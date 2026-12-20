#!/usr/bin/env python3
"""Exact finite checks for Sections 1 and 2 of dilation-refinement.tex.

Run with python3 -B check_presieve.py. Only the standard library is needed.
The Euler coefficients are rational. Logarithms are formal sums of log primes.
"""
from collections import Counter
from fractions import Fraction
from math import isqrt

COEFFICIENT_LIMIT = 2048
EULER_CUTOFFS = (2, 3, 4, 5, 11, 30, 89)
SCALES = (160, 257, 1024, 7000, 12000)
SPLIT_CUTOFFS = (2, 3, 7, 12, 31, 97)


def factor_tables(limit):
    """Return prime factors with multiplicity, Mobius values and totients."""
    least = list(range(limit + 1))
    for p in range(2, isqrt(limit) + 1):
        if least[p] == p:
            for n in range(p * p, limit + 1, p):
                if least[n] == n:
                    least[n] = p

    factors = [()] * (limit + 1)
    mu = [0, 1]
    phi = [0, 1]
    for n in range(2, limit + 1):
        p = least[n]
        rest = n // p
        factors[n] = (p,) + factors[rest]
        repeated = rest % p == 0
        mu.append(0 if repeated else -mu[rest])
        phi.append(phi[rest] * (p if repeated else p - 1))
    return factors, mu, phi


def rough(factors, n, y):
    # P^-(1) = infinity. The inequality at the presieve cutoff is strict.
    return n == 1 or factors[n][0] > y


def check_euler(factors, mu, phi, y):
    """Compare G_y(z) / zeta(1+z) with the presieved mu(n)/phi(n)."""
    limit = COEFFICIENT_LIMIT
    coeff = [Fraction(0)] * (limit + 1)
    for a in range(1, limit + 1):
        # A prime power p^j in G_y contributes p^(-j) for p <= y
        # and -p^(-j)/(p-1) for p > y. Apply the extra factor once.
        g = Fraction(1, a)
        for p in set(factors[a]):
            if p > y:
                g *= Fraction(-1, p - 1)
        for j in range(1, limit // a + 1):
            coeff[a * j] += g * Fraction(mu[j], j)

    for n in range(1, limit + 1):
        expected = Fraction(mu[n], phi[n]) if rough(factors, n, y) else 0
        assert coeff[n] == expected, (y, n, coeff[n], expected)
    return limit


def check_split(factors, mu, x, cutoff, y):
    """Compute the three formal sums independently, including both endpoints."""
    assert 1 < cutoff < x
    direct, small, large = Counter(), Counter(), Counter()

    # Lambda(p+2) contributes log q exactly when p+2 is a power of q.
    for p in range(x, 2 * x - 1):
        n = p + 2
        if len(factors[p]) == 1 and rough(factors, n, y):
            if len(set(factors[n])) == 1:
                direct[factors[n][0]] += 1

    # m <= K. Compute H_m(y) by presieving m and k separately.
    for m in range(3, cutoff + 1, 2):
        if not rough(factors, m, y):
            continue
        h = sum(mu[k] for k in range((x + 1) // m + 1, 2 * x // m + 1)
                if rough(factors, k, y) and len(factors[m * k - 2]) == 1)
        for q in factors[m]:
            small[q] += h

    # m > K. Enumerate N = p+2 divisible by k, with N > Kk.
    # Here the sieve is applied to N itself and k=1 must be included.
    for k in range(1, 2 * x // cutoff + 1, 2):
        if not rough(factors, k, y):
            continue
        first = max((x + 1) // k + 1, cutoff + 1) * k
        for n in range(first, 2 * x + 1, k):
            if len(factors[n - 2]) == 1 and rough(factors, n, y):
                for q in factors[n // k]:
                    large[q] += mu[k]

    # Counter subtraction by operator would silently discard negative entries.
    direct.subtract(small)
    direct.subtract(large)
    residual = {q: c for q, c in direct.items() if c}
    assert not residual, (x, cutoff, y, residual)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O. Assertions are the tests.")
    factors, mu, phi = factor_tables(max(COEFFICIENT_LIMIT, 2 * max(SCALES)))
    coefficients = sum(check_euler(factors, mu, phi, y) for y in EULER_CUTOFFS)
    assert coefficients == 14336
    print(f"Euler cutoffs y = {EULER_CUTOFFS}, 1 <= n <= {COEFFICIENT_LIMIT}")
    print(f"Exact Euler coefficients passed: {coefficients}")
    print(f"Split cutoffs y = {SPLIT_CUTOFFS}")
    splits = 0
    for x in SCALES:
        cutoffs = (isqrt(x) + 4, x // 3, x // 2 + 1)
        for cutoff in cutoffs:
            for y in SPLIT_CUTOFFS:
                check_split(factors, mu, x, cutoff, y)
                splits += 1
        print(f"X = {x}, K = {cutoffs}, all formal log coefficients agree")
    assert splits == 90
    print(f"Presieved convolution splits passed: {splits}")
    print("These finite identities do not verify the asymptotic estimates.")


if __name__ == "__main__":
    main()
