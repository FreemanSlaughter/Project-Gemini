#!/usr/bin/env python3
"""Finite checks for conductor-projection.tex. Python 3.9+, standard library."""
from math import exp, pi, gcd, hypot, sqrt, ceil, floor
from cmath import exp as cexp
from check_arc import characters, units, mu

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
TOL = 1e-8


def e(x):
    return cexp(2j*pi*float(x))


def direct(t):
    return 2*sum((2*pi*(m*t)**2-1)*exp(-pi*(m*t)**2) for m in range(1, 80))


def dual(t):
    return 1-4*pi/t**3*sum(m*m*exp(-pi*(m/t)**2) for m in range(1, 80))


def partition():
    for i in range(1, 101):
        t = i/20
        assert abs(direct(t)-dual(t)) < TOL
        assert -TOL < direct(t) < 1+TOL
    print("Theta identity and bounds at 100 arguments")
    for P in (0.7, 1, 2.5, 9, 32):
        for x in [i/31 for i in range(32)] + [sqrt(2), pi, 0.5]:
            total = dual(P) if P < 1 else direct(P)
            for q in range(1, int(6*P)+1):
                for a in range(ceil(q*x-6/P), floor(q*x+6/P)+1):
                    if gcd(a, q) == 1:
                        t = hypot(q/P, P*(q*x-a))
                        total += dual(t) if t < 1 else direct(t)
            assert abs(total-1) < TOL
    print("Primitive-ray partition at 175 scale and frequency pairs")


def projection():
    count = 0
    for q in range(1, 81):
        group = units(q)
        s = q//gcd(q, 2)
        parts = {d: dict.fromkeys(group, 0j) for d in range(1, q+1) if q % d == 0}
        for chi in characters(q):
            d = next(d for d in parts if len({(a % d, chi[a]) for a in group})
                     == len(units(d)))
            b = sum(e(2*a/q-chi[a]) for a in group)/len(group)
            for a in group:
                parts[d][a] += b*e(chi[a])
        for a in group:
            assert abs(sum(v[a] for v in parts.values())-e(2*a/q)) < TOL
        for d, v in parts.items():
            k = s//d
            allowed = s % d == 0 and mu(k) and gcd(k, d) == 1
            bound = s/(k*len(units(s))) if allowed else 0
            assert max(map(abs, v.values())) < bound+TOL
            count += 1
    print("Exact conductor components through modulus 80:", count)


def shifts():
    # Use a non-even atomic test measure so that reversing k is detectable.
    v = {i: (i*i+3*i+7) % 13 - 5 for i in range(32)}
    for p in (3, 5, 7, 11, 19):
        for L in (3, 8):
            for u in (1.25, -1.39, 1.72):
                full = 0j
                for a in range(p):
                    x = a/p+u/(L*p)
                    full += e(2*x)*abs(sum(b*e(n*x) for n, b in v.items()))**2/p
                rhs = sum(e(-u*k/L)*sum(b*v.get(n+2+k*p, 0) for n, b in v.items())
                          for k in range(-34, 35))
                assert abs(full-rhs) < TOL
    print("Complete shift identity with signed inputs at 30 samples")


if __name__ == "__main__":
    partition()
    projection()
    shifts()
    print("All finite checks passed. Absolute tolerance 1e-8.")
    print("No asymptotic or sign estimate is certified.")
