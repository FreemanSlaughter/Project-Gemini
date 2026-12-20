#!/usr/bin/env python3
"""Finite checks for four algebraic steps. These do not test asymptotic claims."""
from fractions import Fraction
from itertools import combinations_with_replacement, product
from math import gcd, lcm, prod


def check_orientation():
    # Each position is empty, prime, or a selected composite.
    # The two possible orders of a mixed pair need not have equal counts.
    def corr(a, b):
        return sum(x*y for x, y in zip(a, b[2:]))

    asymmetric = 0
    for seq in product(range(3), repeat=8):
        f = [n == 1 for n in seq]
        c = [n == 2 for n in seq]
        r = [n != 0 for n in seq]
        assert corr(c, c) - corr(f, f) == corr(c, r) - corr(r, f)
        asymmetric += corr(f, c) != corr(c, f)
    assert asymmetric > 0
    print(f"Correlation identity passed on 6561 inputs ({asymmetric} asymmetric).")


def check_local_means():
    primes = (2, 3, 5, 7)
    ds = [d for d in range(1, 211) if 210 % d == 0]
    factors = {d: [p for p in primes if d % p == 0] for d in ds}
    phi = {d: prod(p-1 for p in factors[d]) for d in ds}
    # Store the numerators phi(d)*b_d(n) as integers.
    table = {d: [prod(1-p*(n % p == 0) for p in factors[d])
                 for n in range(d)] for d in ds}
    count = 0
    for h in range(-10, 11):
        for d in ds:
            rho_num = prod(p-1 if h % p == 0 else -1 for p in factors[d])
            assert sum(table[d][(n+h) % d] for n in range(d)
                       if gcd(n, d) == 1) == rho_num
            for e in ds:
                length = lcm(d, e)
                value = sum(table[d][n % d]*table[e][(n+h) % e]
                            for n in range(length))
                assert value == (rho_num*length if d == e else 0)
                count += 1
    print(f"Periodic and reduced-class means passed ({count} shifted products).")


def check_factor_patterns():
    # Assume a squarefree odd m has all factors >= z.
    # Factors are either small [z,y) or large [y,infinity).
    # Since y=z^2 and m<=2*z^8 with z>2, the indicated bound is necessary.
    for total in range(1, 9):
        for small in range(total+1):
            large = total-small
            if small+2*large > 8:
                continue
            weight = 1 - Fraction(small, 2)
            triple = (2 if small == 0 else 1 if small == 1 else 0) if total == 3 else 0
            assert (total == 1) >= (total % 2)*weight - Fraction(triple, 2)
    print("Parity inequality passed for the admissible factor patterns.")


def check_cap():
    # Enumerate pairings of weights in multiples of 1/3 using a common
    # integer scale. Dividing the products by 9 recovers their real values.
    for T in range(1, 5):
        for b in range(3, 7):
            pairs = list(combinations_with_replacement(range(b+1), 2))
            values = [sum(a*c for a, c in blocks)
                      for blocks in combinations_with_replacement(pairs, T)
                      if sum(a+c for a, c in blocks) == 6*T]
            k, rem = divmod(3*T, b)
            assert min(values) == (9-(b-3)**2)*T
            assert max(values) == k*b*b+rem*rem
    print("Finite cap extrema passed for 16 choices of count and cap.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without Python's -O flag to enable assertions.")
    check_orientation()
    check_local_means()
    check_factor_patterns()
    check_cap()
