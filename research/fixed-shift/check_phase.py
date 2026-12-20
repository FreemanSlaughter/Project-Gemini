#!/usr/bin/env python3
"""Finite checks for phase-cancellation.tex. Run with python3 -B."""
from cmath import exp
from fractions import Fraction as F
from math import ceil, comb, cos, gcd, log, pi, sin
from check_arc import characters

if not __debug__:
    raise RuntimeError("Assertions are required.")
TOL = 1e-8


def e(x):
    return exp(2j*pi*float(x))


def close(a, b):
    assert abs(a-b) < TOL, (a, b)


def mod(s, p):
    return s.numerator * pow(s.denominator, -1, p) % p


def phases():
    # Use signed coefficients and asymmetric single atoms before averaging.
    cases = 0
    for p in (7, 11, 13, 17, 19):
        group = range(1, p)
        v = {n: (n*n+7*n+3) % 11 - 5 for n in range(32, 68) if n % p}
        chars = [{a: e(ch[a]) for a in group} for ch in characters(p)]
        assert all(abs(z-1) < TOL for z in chars[0].values())
        N = len(chars)
        indices = range(N)
        G = [[sum(x[a]*y[a].conjugate()*e(F(2*a, p)) for a in group)
              for y in chars] for x in chars]
        for i in indices:
            close(G[i][i], -1)
        for atom in (F(5, 4), F(-7, 4)):
            L = 4
            beta = atom / (L*p)
            values = [sum(c*e(n*(F(a, p)+beta)) for n, c in v.items())
                      for a in range(p)]
            b = [sum(values[a]*chi[a].conjugate() for a in group)/N
                 for chi in chars]
            close(b[0], -values[0]/N)
            terms = [[e(2*beta)*b[i]*b[j].conjugate()*G[i][j]/p
                      for j in indices] for i in indices]

            def twisted(s, t, primitive=False):
                return sum(terms[i][j]*chars[i][mod(s, p)]
                           * chars[j][mod(t, p)].conjugate()
                           for i in indices for j in indices
                           if not primitive or (i and j and i != j))

            for s, t in [(F(1), F(1)), (F(-1), F(1)), (F(1), F(-1)),
                         (F(-1), F(-1)), (F(3, 2), F(-2, 3)),
                         (F(1, 3), F(5, 4)), (F(2, 5), F(2, 5))]:
                D = s.denominator*t.denominator
                A, B = int(s*D), int(t*D)
                # Complete sum after changing the numerator by D.
                full = sum(e(F(2*D*a, p)+2*beta)*values[A*a % p]
                           * values[B*a % p].conjugate()/p for a in range(p))
                close(full, twisted(s, t)+e(2*beta)*abs(values[0])**2/p)
                lifts = {}
                for n, cn in v.items():
                    for m, cm in v.items():
                        k, r = divmod(A*n-B*m+2*D, p)
                        if not r:
                            lifts[k] = lifts.get(k, 0j)+cn*cm*e((n-m+2)*beta)
                close(sum(lifts.values()), full)
                if s == t == 1:
                    close(lifts.get(0, 0), sum(c*v.get(n+2, 0) for n, c in v.items()))
                cases += 1
            for i in (-1, 1):
                for j in (-1, 1):
                    raw = sum(terms[x][y] for x in range(1, N)
                              for y in range(1, N) if x != y
                              and abs(chars[x][p-1]-i) < TOL
                              and abs(chars[y][p-1]-j) < TOL)
                    close(raw, sum((i if s < 0 else 1)*(j if t < 0 else 1)
                                   * twisted(s, t, True)/4
                                   for s in (-1, 1) for t in (-1, 1)))
            close(twisted(-1, -1), e(4*beta)*twisted(1, 1).conjugate())
    print(f"Rational dilations, Gauss expansion and integer lifts in {cases} cases")
    print("All four parity projections at 10 atoms")


def windows():
    # Fourier expansion of the convolution versus direct midpoint integration.
    for k in (1, 3, 9, 25):
        norm = comb(2*k, k)
        for j in range(17):
            x = j/17 - 0.125
            s = sum(comb(2*k, k+r)/norm * e(r*x)
                    * (sin(pi*r/2)/(pi*r) if r else 0.5)
                    for r in range(-k, k+1))
            N = 20000
            q = sum(cos(pi*(x-((i+0.5)/(2*N)-0.25)))**(2*k)
                    for i in range(N))*4**k/(2*N*norm)
            close(s, q)
            assert -TOL <= q <= 1+TOL
    print("Convolved half-circle weights at 68 phase and degree choices")
    # Exact single-coordinate count and no equal rational arguments across lists.
    for p in (101, 103, 107, 109):
        cs = characters(p)
        k = 4
        for base in (2, 3):
            assert base**k < p
            for j in range(-k, k+1):
                close(sum(e(j*chi[base]) for chi in cs), (p-1)*(j == 0))
        for i in range(-k, k+1):
            for j in range(-k, k+1):
                assert (F(2)**i == F(3)**j) == (i == j == 0)
    print("Character means and disjoint lists at four prime moduli")
    # Integral of cos(pi x)^(2k) is at least 1/(2k+1) by the central
    # binomial coefficient. Check the resulting log tail bound.
    for m in range(5, 301):
        delta = 1/(m*log(m))
        k = ceil(10*m**3*log(m)**2)
        assert log(2*k+1)+2*k*log(cos(pi*delta)) < -50*m
    print("Tail majorant for the truncated weights at 296 dimensions")


def exponents():
    assert 7-F(1, 5) > F(67, 10) > 6
    assert 600*(F(67, 10)-6) == 420
    assert 2*100+100+9-330 == -21
    assert 80+9 < 100 and 80+8 < 100
    assert 5-80//2+9 == -26
    assert F(1, 2)-3 == -F(5, 2)
    assert F(4, 13) < F(1, 3)
    assert F(5, 9)*8713459882*9946852759/10**24 < F(49, 10**6)
    # Supremum separation via the determinant on a grid of rational points.
    for A in range(-8, 9):
        for B in range(-8, 9):
            if not A or not B or A == B or gcd(A, B) != 1:
                continue
            for j in range(-20, 21):
                g = F(j, 10)
                assert max(abs(A*g+1), abs(B*g+1))*(abs(A)+abs(B)) >= abs(A-B)
    print("Separation, exponent budgets and Part III model upper bound")


if __name__ == "__main__":
    phases()
    windows()
    exponents()
    print("All finite checks passed. Absolute tolerance 1e-8 for floating point.")
    print("No asymptotic estimate or sign is certified.")
