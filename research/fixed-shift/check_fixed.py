#!/usr/bin/env python3
"""Finite checks for Minor arcs at distance two. Python 3.9+, no dependencies."""
from cmath import exp
from itertools import combinations
from math import gcd, log, pi, prod
from random import Random


def factors(n):
    f = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            n //= d
            f.append(d)
        d += 1
    return f + ([n] if n > 1 else [])


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def check_stops():
    total = 0
    for n in range(1, 3501):
        pf = factors(n)
        small = sorted(set(p for p in pf if p < 19))
        for r in (1, 5, 13, 43):
            count = 0
            for k in range(len(small)+1):
                for group in combinations(small, k):
                    d = prod(group)
                    if d <= r or (d//min(group) <= r and
                                  all(p >= min(group) for p in factors(n//d))):
                        count += (-1)**k
            assert count == int(not small)
            total += 1
        if len(pf) >= 2:
            # Integer comparisons for R=n^(1/3), stopping before the last prime.
            m = n//pf[-1]
            if m**3 > n:
                d = 1
                for j, p in enumerate(pf[:-1]):
                    d *= p
                    if d**3 > n:
                        assert p <= pf[j+1] and d**6 <= n**4
                        break
                else:
                    raise AssertionError('missed crossing')
    print('Stopped inclusion-exclusion and ordered prefixes passed', total, 'cases')


def check_vaughan():
    limit = 600
    div = [None] + [divisors(n) for n in range(1, limit+1)]
    mu, lam = [0], [0]
    for n in range(1, limit+1):
        p = factors(n)
        mu.append((-1)**len(p) if len(p) == len(set(p)) else 0)
        lam.append(log(p[0]) if len(set(p)) == 1 else 0)
    for u, v in [(1, 1), (3, 11), (12, 4), (7, 7)]:
        for n in range(1, limit+1):
            value = lam[n] if n <= v else 0.0
            for d in div[n]:
                if d <= u:
                    value += mu[d]*(log(n//d)-sum(lam[h] for h in div[n//d] if h <= v))
                else:
                    value += mu[d]*sum(lam[h] for h in div[n//d] if h > v)
            assert abs(value-lam[n]) < 1e-11
    print('Asymmetric Vaughan identity passed', 4*limit, 'cases')


def characters(q):
    # Extend every character of the current subgroup across one cyclic quotient.
    units = [a for a in range(q) if gcd(a, q) == 1]
    group = [{1 % q: 1+0j}]
    for a in units:
        if a in group[0]:
            continue
        powers = [1 % q]
        x = a
        while x not in group[0]:
            powers.append(x)
            x = x*a % q
        k = len(powers)
        extended = []
        for chi in group:
            for j in range(k):
                root = chi[x]**(1/k)*exp(2j*pi*j/k)
                extended.append({b*y % q: w*root**i for i, y in enumerate(powers)
                                 for b, w in chi.items()})
        group = extended
    assert len(group) == len(units)
    return group


def check_arcs():
    n_checks = 0
    for q in range(1, 65):
        group = characters(q)
        units = list(group[0])
        phase = [exp(2j*pi*a/q) for a in range(q)]
        reconstructed = dict.fromkeys(units, 0j)
        for chi in group:
            conductor = min(d for d in divisors(q)
                            if all(abs(chi[a]-chi[b]) < 1e-9
                                   for a in units for b in units if (a-b) % d == 0))
            gauss = sum(phase[a]*chi[a].conjugate() for a in units)
            twist = sum(phase[a]**2*chi[a] for a in units)
            assert abs(gauss)**2 <= conductor+1e-8
            assert abs(twist)**2 <= 2*q+1e-8
            for a in units:
                reconstructed[a] += gauss*chi[a]/len(units)
            n_checks += 1
        assert all(abs(reconstructed[a]-phase[a]) < 1e-9 for a in units)
        for m in range(1, q+1):
            for n in range(1, q+1):
                i = gcd(m, q)
                j = gcd(n, q//i)
                s = q//(i*j)
                assert gcd(m//i, j*s) == gcd(n//j, s) == 1
                assert i*j == gcd(m*n, q) and m*n*s == q*(m//i)*(n//j)
                assert {a % s for a in units} == {a for a in range(s) if gcd(a, s) == 1}
    print('Unit groups, Gauss bounds, inversion and nonunits passed for q <= 64,',
          n_checks, 'characters')


def check_models():
    rng = Random(1341)
    rough = {n for n in range(5000, 10000) if min(factors(n)) >= 11}
    pairs = [(n, n+2) for n in sorted(rough) if n+2 in rough]
    used = {n for pair in pairs for n in pair}
    assert len(used) == 2*len(pairs)
    c = lambda a, b: sum(n+2 in b for n in a)
    for odd_only in (False, True):
        onset = {}
        for a, b in pairs:
            u = rng.random()
            onset[a], onset[b] = u, 1-u
        for n in sorted(rough-used):
            onset[n] = rng.random()
        eligible = [n for n in sorted(rough) if not odd_only or len(factors(n)) % 2]
        ordered = sorted(eligible, key=onset.get)
        target = len(ordered)//3
        assert onset[ordered[target-1]] < 0.5
        selected = set(ordered[:target])
        rest = rough-selected
        assert len(selected) == target and c(selected, selected) == 0
        assert c(rest, rest) == c(rough, rough)-c(rough, selected)-c(selected, rough)
        cap = {n for n in range(5000, 10000) if gcd(n, 6) == 1}
        assert sum(n+2 in cap-rough for n in cap-rough) == (
            c(cap, cap)-c(rough, cap)-c(cap, rough)+c(rough, rough))
    print('Both selection rules and pair identities passed on', len(pairs), 'rough pairs')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so that all assertions are active.')
    check_stops()
    check_vaughan()
    check_arcs()
    check_models()
