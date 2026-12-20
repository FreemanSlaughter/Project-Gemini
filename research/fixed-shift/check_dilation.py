#!/usr/bin/env python3
"""Check the convolution split in (15) as a formal linear combination of log primes.

The split identity holds at every integer cutoff. Floating point is used only
to choose a cutoff, never to compare the two formal sums.
"""
from collections import Counter
from math import exp, isqrt, log, sqrt

CASES = (256, 1296, 4096, 10000, 20736, 65536, 160000, 250000)
limit = 2*max(CASES)
spf = list(range(limit+1))
for p in range(2, isqrt(limit)+1):
    if spf[p] != p:
        continue
    for n in range(p*p, limit+1, p):
        if spf[n] == n:
            spf[n] = p


def factor(n):
    result = []
    while n > 1:
        p = spf[n]
        result.append(p)
        n //= p
    return result


def check(x):
    cutoff = int(sqrt(x)*exp(sqrt(log(x))))
    assert 1 < cutoff < x
    lhs, small, large = Counter(), Counter(), Counter()
    terms = 0
    for p in range(x, 2*x-1):
        if spf[p] != p:
            continue
        n = p+2
        primes = set(factor(n))
        if len(primes) == 1:
            lhs[next(iter(primes))] += 1
        # Enumerate all squarefree divisors k with their true Mobius signs.
        signed = [(1, 1)]
        for q in primes:
            signed += [(q*k, -sign) for k, sign in signed]
        for k, sign in signed:
            m = n//k
            if m == 1:
                continue
            target = large if m > cutoff else small
            if target is small:
                assert k > 1 and len(factor(n)) > 1
            for q in factor(m):
                target[q] += sign
            terms += 1
    # Counter addition would drop negative coefficients before comparison.
    lhs.subtract(small)
    lhs.subtract(large)
    assert all(v == 0 for v in lhs.values())
    print(f'X={x} K={cutoff} nonzero terms={terms} formal log coefficients agree')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    for x in CASES:
        check(x)
