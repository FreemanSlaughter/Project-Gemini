#!/usr/bin/env python3
"""Finite diagnostics for arc-extension.tex. Python 3.9+, standard library only."""
from collections import Counter, defaultdict
from cmath import exp, pi
from fractions import Fraction as F
from math import gcd, isqrt

if not __debug__:
    raise RuntimeError("Run without -O. Assertions are the tests.")
TOL = 1e-7  # Absolute tolerance on unnormalized complex sums.


def exponents():
    # Log_X exponents. Each expression is affine in log_X Q and sigma.
    # The extrema in Q occur at endpoints. Verify the critical intercepts
    # and the slopes by checking both ends of the closed sigma interval.
    for sig in (F(0), F(1, 42)):
        z = F(5, 14) - sig
        for q in (F(2, 7), z):
            u, k = z-q, q-F(1, 7)
            sparse = [2*u-q/2, 2*u+k/2+q-F(1, 2),
                      2*u+k/2+5*q/2-1]
            dense = [u-k, u-k+2*q-F(1, 2)]
            assert max(sparse) <= -2*sig and sparse[-1] <= -3*sig
            assert max(dense) <= -sig
        assert F(1, 7)+z-F(1, 2) == -sig  # old Type II
        assert 2*z+F(1, 8) < 1
        a = 1-2*z
        q = F(1, 7)
        assert 3*q/2+z-2*a == -5*sig  # Q^3 U/A^2 times Q^(-1/2)
        assert q+z-F(3, 5) < 0
        assert z-a-q/2 == -3*sig
        assert max(3*z/2-F(3, 5), 5*z/2-1, F(6, 5)+2*z-2) < 0
    print("Exact affine exponent checks passed, including the Q^3 free-variable factor.")


def witnesses():
    div = [0]*10001
    for i in range(1, len(div)):
        for k in range(i, len(div), i):
            div[k] += 1
    count = 0
    for d in range(2, 101):
        for r in range(max(2, d//2), d):
            l = gcd(d, r)
            fifth = max(t for t in range(d+1) if t**5 <= d**4)
            for height in (isqrt(d), fifth, d):
                # Use a superset of participating residues, requiring only
                # the nonzero witness congruence. Choose the positive lift first.
                E = {}
                for a in range(d):
                    if gcd(a, d) != 1:
                        continue
                    k = a*(r//l) % (d//l)
                    if 0 < k <= height//l:
                        E[a] = k
                    elif 0 < d//l-k <= height//l:
                        E[a] = k-d//l
                pairs = Counter((a*b % d, x*y)
                                for a, x in E.items() for b, y in E.items())
                for (t, h), number in pairs.items():
                    assert h and abs(h) <= (height//l)**2
                    assert (h-t*(r//l)**2) % (d//l) == 0
                    assert number <= 2*l*div[abs(h)]
                count += 1
    print("Witness product congruences and lift bounds:", count, "cases")


def units(n):
    return [a for a in range(n) if gcd(a, n) == 1]


def characters(n):
    # Extend each character of a subgroup through one cyclic quotient.
    # Values are phases in Q/Z, exactly represented up to Gauss summation.
    group = units(n)
    chars = [{1 % n: F(0)}]
    for g in group:
        if g in chars[0]:
            continue
        power, order = g, 1
        while power not in chars[0]:
            power = power*g % n
            order += 1
        chars = [{a*pow(g, t, n) % n: (v+t*(c[power]+j)/order) % 1
                  for a, v in c.items() for t in range(order)}
                 for c in chars for j in range(order)]
    assert len(chars) == len(group)
    assert len({tuple(c[x] for x in group) for c in chars}) == len(group)
    return chars


def mu(n):
    value = 1
    for p in range(2, n+1):
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            value = -value
    return value


def phase(x):
    return exp(2j*pi*float(x))


def induction():
    cases = zeros = classes = 0
    for q in range(1, 61):
        for a in range(1, q+1):
            for b in range(1, q+1):
                i = gcd(a, q)
                j = gcd(b, q//i)
                s = q//(i*j)
                assert gcd(a//i, j*s) == gcd(b//j, s) == 1
                assert F(a*b, q) == F((a//i)*(b//j), s)
                classes += 1
        for c in characters(q):
            for d in range(1, q+1):
                if q % d:
                    continue
                xi = {a % d: v for a, v in c.items()}
                if all(xi[a % d] == v for a, v in c.items()):
                    break
            assert set(xi) == set(units(d))
            e = q//d
            tau = sum(phase(F(a, d)-v) for a, v in xi.items())
            assert abs(abs(tau)**2-d) < TOL
            direct = sum(phase(F(a, q)-v) for a, v in c.items())
            expected = mu(e)*phase(-xi[e % d])*tau if gcd(e, d) == 1 else 0
            assert abs(direct-expected) < TOL
            zeros += int(expected == 0)
            cases += 1
    print("Gcd classes:", classes)
    print("Gauss induction through modulus 60:", cases, "characters,", zeros, "zero sums")


def farey():
    count = 0
    for P in range(2, 81):
        seq = sorted(F(a, q) for q in range(1, P+1) for a in units(q)) + [F(1)]
        for i, x in enumerate(seq[1:-1], 1):
            a, q = x.numerator, x.denominator
            for side in (-1, 1):
                y = seq[i+side]
                r = y.denominator
                assert P-q < r <= P and (r+side*pow(a, -1, q)) % q == 0
                assert abs(x-F(a+y.numerator, q+r)) == F(1, q*(q+r))
                count += 1
    print("Farey neighbor and mediant checks:", count)


def stationary():
    count = 0
    for p in range(2, 121):
        if any(p % i == 0 for i in range(2, isqrt(p)+1)):
            continue
        k, q = 1, p
        while q <= 120:
            inv = {a: pow(a, -1, q) for a in units(q)}
            roots = [phase(F(a, q)) for a in range(q)]
            for j in range(k+1):
                d, m = p**j, min(j, k-j)
                for h in range(q):
                    sums = defaultdict(complex)
                    for a, b in inv.items():
                        sums[a % d] += roots[(2*a+h*b) % q]
                    assert all(abs(s) < TOL or (2*v*v-h) % (p**m) == 0
                               for v, s in sums.items())
                    assert sum(abs(s)**2 for s in sums.values()) <= 16*(k+1)**2*q
                    count += 1
            q *= p
            k += 1
    print("Prime-power stationary classes and second moments:", count)


if __name__ == "__main__":
    exponents()
    witnesses()
    induction()
    farey()
    stationary()
    print("All finite checks passed. Complex absolute tolerance 1e-7.")
    print("These checks do not verify the asymptotic arguments.")
