"""Exact switched sieve enclosures. Units for degrees are 1/10000."""
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from functools import cache
from math import comb, factorial as fac, floor, ceil, prod
import sys

ORDER = 80


@cache
def series(low, r):
    c = 2 * low + r
    # Factorial-weighted coefficients with denominator c**ORDER
    coeff = [0] * ORDER
    for h in range(ORDER):
        m = 2 * r**h * c**(ORDER - 1 - h)
        for k in range(h + 1):
            coeff[k] += m * comb(h, k)
    return [v * (-2)**i * fac(i) for i, v in enumerate(coeff)]


@cache
def mass(length, lows):
    j = len(lows)
    r = length - sum(lows)
    if r <= 0:
        return F(0), F(0)
    p = [1]
    for low in lows:
        out = [0] * (len(p) + ORDER - 1)
        for i, a in enumerate(p):
            for k, b in enumerate(series(low, r)):
                out[i + k] += a * b
        p = out
    top = fac(len(p) + j - 2)
    num = length * r**(j-1) * sum(a * (top // fac(k+j-1)) for k, a in enumerate(p))
    # Even truncation underestimates. Use both endpoints as in X16.
    return tuple(F(num, top * prod((2*x+r)**ORDER + sign*r**ORDER for x in lows))
                 for sign in (1, -1))


def logs(x):
    z = (x-1)/(x+1)
    assert 0 < z < 1
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(16))
    return lo, lo + 2*z**33/(33*(1-z*z))


def bounds(params):
    t, a, b, g = params
    h = 3 if g else 2
    assert 4*a < t < 6*a and t-3*a <= b <= t-a
    assert 6*b+a > 10000 and (not g or 2*g+5*b > 10000 and 2*g < t < 4*g)
    log = logs(F((t-a)*(t-b), a*b)*(F(t-g,g) if g else 1))
    i = [v/12 for v in mass(t,(a,)*4)]
    penalties = []
    for j in (4,5,6):
        terms = [(j, (a,)+(b,)*(j-1)), (comb(j-2,2) if g else 2-j, (b,)*j)]
        if g:
            terms.extend([(-j*(j-2), (g,)+(b,)*(j-1)), (comb(j,2), (g,g)+(b,)*(j-2))])
        penalties.append([sum(c * mass(10000,l)[side if c>0 else 1-side]
                              for c,l in terms)/fac(j) for side in (0,1)])
    net = [(log[d]-i[1-d]-sum(p[1-d] for p in penalties))*20000/(h*t) for d in (0,1)]
    return [floor(log[0]*10**6), ceil(i[1]*10**6),
            *(ceil(p[1]*10**6) for p in penalties),
            floor(net[0]*10**6), ceil(net[1]*10**6)]


if __name__ == "__main__":
    red = "--red" in sys.argv
    # Upper endpoint test uses a level just ABOVE the 1.91 level.
    jobs = [(2710,500,1800,1000),(2760,500,1800,1000),
            (2662,495,1715,0),(2578,500,1800,1000),
            (2662,500,1715,0),(2750,500,2000,1000)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        rows = list(pool.map(bounds,jobs))
    for job,row in zip(jobs,rows):
        print(job,row)
    assert rows[0][:5] == [1340535,69137,1204179,65477,34]
    assert rows[1][:2] == [1445217,80932]
    assert rows[0][-2] >= 4207 and rows[1][-2] >= 228495
    assert rows[3][-1] < 0
    assert rows[4][-2] > 3800 and rows[5][-2] > 68000
    assert F(2662,10000) < F(5,18)-2*F(52,1000)/9
    pick = rows[3 if red else 2]
    assert pick[-2] > 4800, ("lower coefficient below threshold",pick[-2])
