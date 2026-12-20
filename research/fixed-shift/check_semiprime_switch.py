#!/usr/bin/env python3
"""Directed arithmetic for semiprime-switch.tex. Run with python3 -B."""
from array import array
from fractions import Fraction as F
from math import factorial

N = 600000
SCALE = 10**14


def up(a, b):
    return -(-a // b)


def show(name, value, upper=False):
    k = value * 10**8
    i = up(k.numerator, k.denominator) if upper else int(k)
    assert i >= 0
    print(f"{name:44s} {'<=' if upper else '>='} {i//10**8}.{i%10**8:08d}")


def log_bounds(x):
    z = (x-1)/(x+1)
    assert isinstance(z, F) and 0 <= z < 1
    lo = sum(2*z**i/i for i in range(1, 81, 2))
    return lo, lo + 2*z**81/(81*(1-z*z))


def tables():
    # Lower and upper log(i/N), upper H(i/N), upper P(18/5).
    lo, hi, h = (array("q", [v]) for v in (0, 0, SCALE))
    for i in range(N, 5*N):
        lo.append(lo[-1] + SCALE//(i+1))
        hi.append(hi[-1] + up(SCALE, i))
        h.append(h[-1] + (up(h[i-2*N+1], i-N) if i >= 2*N else 0))
    p = 2*SCALE
    for i in range(3*N, 18*N//5):
        p += up(2*hi[i-3*N+1], i-N)
    return lo, h, F(5*p, 3*SCALE)


def marked(end, lo, h):
    lower = fee = 0
    # v = D(t)-t, in units of 1/(2N).
    def level(i):
        if i <= N//5:
            return 6*N//5 - 2*i
        return min(N-i, 2*N-5*i)

    for i in range(N//6, end):
        left, right = level(i), level(i+1)
        assert 2*N <= 3*right <= 3*left < 3*N
        lower += 4*N*lo[3*right-2*N]//((i+1)*left)
        j = 6*(N-i)
        # H(x)-1-log(x-1) is nondecreasing for x >= 2.
        fee += up(N*(h[j-N]-SCALE-lo[j-2*N]), i*(N-i))
    return F(lower, SCALE), F(fee, SCALE)


def both(end, lo):
    # Integral of 1 + log((1-2t)/t) against d t/(t(1-t)).
    total = marked_mass = 0
    for i in range(N//6+1, end+1):
        j = (N*(N-2*i))//i
        total += N*(SCALE+lo[j-N])//(i*(N-i))
        marked_mass += N*(SCALE+lo[4*N-6*i])//(i*(N-i))
    m, j = F(total, SCALE), F(marked_mass, SCALE)
    a = 4*log_bounds(F(5*end, N-end))[1]
    assert m < j < a < 2*m
    return m, j, a, a*(m+j-a)/2


def main():
    assert N % 300 == 0
    lo, h, u = tables()
    show("Upper sieve multiplier u", u, True)
    assert u < F("3.54596")
    for end, threshold, narrow in [(N//5, ".1309", ".0079"), (N//4, ".2304", ".0568")]:
        r, w = marked(end, lo, h)
        cut = F(1, 3) if end == N//5 else F(3, 8)
        base = log_bounds(5*cut/(1-cut))[0]
        small = (base*r-u*w)/2
        full = (log_bounds(F(5))[0]*r-u*w)/2
        print("Mark cutoff", F(end, N))
        show("  Marked lower multiplier", r)
        show("  Marked discarded mass", w, True)
        show("  Switched cost", u*w, True)
        show("  Least factor exponent < "+str(cut)+" vs marked S", small)
        show("  All semiprimes vs marked S", full)
        assert small > F(narrow) and full > F(threshold)
    for end, target in [(23*N//100, ".1496"), (N//4, ".1954")]:
        m, j, a, result = both(end, lo)
        print("Both least factors below exponent", F(end, N))
        show("  Restricted mass", m)
        show("  Restricted marked mass", j)
        show("  Majorant mass cap", a, True)
        show("  Restricted pair floor", result)
        assert result > F(target)
        if end == N//4:
            show("  Using two unmarked remainders", a*(2*m-a))
            assert a*(2*m-a) > F(".10473")

    # Rounded inputs from Part IV, treated as rational bounds.
    w0 = F(".07562")
    cap0 = F("4.98889")
    transfer = F("1.017277")
    s2 = F("5.25835")
    r, _ = marked(4*N//15, lo, h)
    def g(j):
        return min(F(1), F(6-j, 3))
    for i in range(7):
        assert 0 <= g(i) <= 1 and 2*g(i) <= 6
        for j in range(7):
            assert g(i)*j+g(j)*i <= 6
    # Volume of a slice divided by the minimum product and the factorial.
    e4 = F(1, 15)**3/(factorial(3)*factorial(4)*F(1, 5)*F(4, 15)**3)
    e5 = F(1, 6)**4/(factorial(4)*factorial(5)*F(1, 3)*F(1, 6)**4)
    mass = w0 - (e4+2*e5)/3
    credit = mass*r/3
    cap = cap0-credit
    print("Symmetric switch at 4/15")
    show("  Marked lower multiplier", r)
    show("  Exceptional four-factor mass", e4, True)
    show("  Five-factor mass", e5, True)
    show("  Weighted input mass", mass)
    show("  Credit", credit)
    show("  Product count less twins", cap, True)
    show("  Twins less product integral", s2-cap)
    assert r > F(".72169") and credit > F(".01798")
    assert cap < F("4.97091")
    for loss, goal, share in [("0", "4.97091", ".9454"),
                               (transfer-1, "4.98819", ".9487"),
                               (transfer-F(".94"), "5.04819", ".9601")]:
        b = F(goal)
        density = (F(share)*s2-b)/(F("7.95")-b)
        show("  Sufficient threshold "+goal, cap+F(loss), True)
        show("  Density at share "+share, density)
        assert cap + F(loss) < b and density > F(".0001")
    print("Arithmetic and incidence checks passed. The scale tests are open.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
