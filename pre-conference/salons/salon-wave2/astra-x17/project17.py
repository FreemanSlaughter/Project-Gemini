"""Exact finite projection for all determinants through degree three."""
from check17 import deg, div, inv, mod, mon, mul, sieve, sq
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from functools import lru_cache
import sys

mu, primes = sieve(6)
red = "--red" in sys.argv


def gcd(a, b):
    while b:
        a, b = b, mod(a, b)
    return a


@lru_cache(None)
def rho(a):
    f = Fraction(1)
    for p in primes:
        if not mod(a, p):
            f *= 1-Fraction(1, 1 << deg(p))
    return f


def project(e):
    coefficients = {}
    for s in range(1, 16):
        if not mu[s] or gcd(s, e) != 1 or (red and s == 3):
            continue
        for d in range(1, s+1):
            t, rem = div(s, d)
            if not rem:
                c = Fraction(mu[s]*mu[t], 1 << deg(t))/rho(s)
                coefficients[d] = coefficients.get(d, 0)+c
    cells = 0
    for delta in range(1, 16):
        m = mul(e, delta)
        n = 1 << deg(m)
        hist = [0]*n
        for x in range(n):
            if gcd(x, e) != 1:
                continue
            weight = 0
            for d, c in coefficients.items():
                g = gcd(d, m)
                if not mod(x, g):
                    weight += c/(1 << (deg(d)-deg(g)))
            for y in range(n):
                hist[mod(mul(x, y), m)] += weight
        for a, count in enumerate(hist):
            assert count == n*rho(e), (e, delta, a, count, n*rho(e))
            cells += 1
    return e, cells


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(list(pool.map(project, (1, 2, 6, sq(7)))))
