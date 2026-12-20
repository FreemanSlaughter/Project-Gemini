#!/usr/bin/env python3
"""Continuous packing check and finite tests for Part III. Standard library."""
from itertools import combinations, combinations_with_replacement

from certify_transfer import verify_boxes


def check_packing():
    d, lo, hi = 4700, 780, 964
    assert 500*lo < (d + 3000) * 51 and 8*hi > (d + 3000)
    # At slot 13 the first entry and fourteen further units of H already
    # sum to more than D, so at most twelve entries can exceed H.
    assert lo + 14*(5000-d) > d
    counts = [verify_boxes(d, True, lo, hi, k) for k in range(3, 13)]
    assert counts == [1, 1, 7, 818, 231, 14138, 374, 19089, 92, 1968]
    print('Odd D=4.70, first in [.780,.964], prefix lengths 3 to 12')
    print('Terminal boxes', counts)


def check_expansion():
    # Synthetic primes are ordered labels 1..10. A repeated label represents
    # a prime power. W already excludes the primes below the first label.
    # Take the inner cutoff just before 3, and the outer one after 10.
    trials = 0
    for size in range(10):
        for labels in combinations_with_replacement(range(1, 11), size):
            distinct = set(labels)
            active = sorted(distinct - {1, 2}, reverse=True)
            if distinct.intersection({1, 2}):
                # All exact cofactor sifts fail, at every depth.
                assert not all(p >= 3 for p in labels)
                continue
            for depth in (4, 5):
                count = 0
                for k in range(depth+1):
                    for marks in combinations(active, k):
                        threshold = marks[-1] if k == depth else 3
                        survives = not labels or labels[0] >= threshold
                        count += (-1)**k * survives
                assert count == int(not labels)
                trials += 1
    print('Exact expansions on multisets without small factors', trials)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check_expansion()
    check_packing()
