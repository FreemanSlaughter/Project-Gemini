"""Small exact screens for the Round 31 proposal list. Run with Python 3."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations
from math import factorial, prod
import sys


def parts(n, largest):
    if not n:
        yield ()
    for a in range(1, min(n, largest) + 1):
        for tail in parts(n - a, a):
            yield (a,) + tail


def signed(n, count):
    # Cycle type p has n! / product(j^m_j m_j!) labelled permutations.
    result = 0
    for p in parts(n, n):
        if sum(a > 4 for a in p) <= count:
            divisor = prod(a**k * factorial(k) for a, k in Counter(p).items())
            result += (-1)**len(p) * (factorial(n) // divisor)
    return result


def main():
    assert signed(5, 0) == 24 and signed(10, 1) == -72576
    assert all(signed(n, 1) == 0 for n in range(2, 10))
    print("Signed sums at five and ten omissions", signed(5, 0), signed(10, 1))
    if '--red' in sys.argv:
        assert signed(10, 1) == 0, 'One exceptional long cycle fails at ten'
    perms = [p for p in permutations(range(4))
             if all((p[i] - i) % 4 in (0, 1) for i in range(4))]
    assert len(perms) == 2
    assert sum((-1)**sum(x > y for i, x in enumerate(p) for y in p[i+1:])
               for p in perms) == 0
    print("Opposite signs", perms)
    for n, wanted in [(31, 6333), (35, 13967), (39, 29587)]:
        h = n // 2
        counts = Counter()
        for p in parts(n, n):
            # Remove the prime, empty-mark pivot and nonempty-mark pivots.
            if p == (n,) or p == (h+1, h) or p[0] >= h+2:
                continue
            # A singleton j gives the normalized entry j times its count.
            counts[tuple(a for a in p if a < h)] += 1
        assert max(counts.values()) == 1 and len(counts) == wanted
        print("n, nonpivots, distinct signatures", n, sum(counts.values()), len(counts))
    d = F(28343244, 10**7) - F(60103144, 10**8)*F(2341, 1000)
    assert d/F(383, 200) > F(74533, 100000)
    assert d/F(282842713, 10**8) > F(50463, 100000)
    print("Cap 2.341 surplus using the rounded inputs", d)
    for freqs in [(1,3,5,7), (1,5,9,13), (3,7,11,15)]:
        weights = [F(1, prod(f*f - h*h for h in freqs if h != f)) for f in freqs]
        assert all(sum(w*f**r for w, f in zip(weights, freqs)) == 0 for r in (0,2,4))
    print("Three quartet checks passed")


if __name__ == '__main__':
    main()
