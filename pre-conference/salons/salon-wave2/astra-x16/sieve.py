"""Exact rational bounds for both sieve certificates."""
from fractions import Fraction as F
from functools import cache
from math import comb, factorial as fac
from concurrent.futures import ProcessPoolExecutor
from sys import argv

red = "--red" in argv


def log_bounds(x, m=5):
    t = (x - 1) / (x + 1)
    assert 0 < t < 1
    lo = sum(2*t**i/i for i in range(1, 2*m, 2))
    return lo, lo + 2*t**(2*m+1)/((2*m+1)*(1-t*t))


def binary():
    # Cross products of small rational functions.
    for x in map(lambda i: F(i, 48), range(6, 17)):
        y = 1 - 3*x
        assert (36+12*y+4*y*y)*(1+y)-(6+4*y)**2 == 4*y**3
        assert y*(6+y)/(6+4*y)/(2*x*(1-x)) == (
            7/(20*x)+2/(1-x)+243/(20*(6*x-5)))
    assert log_bounds(F(8, 3))[1] < F(981, 1000)
    assert log_bounds(F(21, 16))[1] < F(272, 1000)
    assert log_bounds(F(17, 12))[0] > F(348, 1000)
    u = (F(7, 20)*981+2*272-F(81, 40)*348)/1000
    t = F(495 if red else 496, 1000)
    z = (8*t-1)*(3*t-1)
    assert u < F(183, 1000) < (z-1)/(z+1), "binary margin"
    return f"binary D < {u}, main >= {(z-1)/(z+1)}"


N = 80


@cache
def polynomial(l, r):
    # Factorial-weighted coefficients, common denominator (2l+r)^N.
    c = 2*l+r
    a = [2*(-2)**k*fac(k)*sum(comb(i,k)*r**i*c**(N-1-i)
                               for i in range(k,N)) for k in range(N)]
    return a, c**N, F(r,c)**N


@cache
def box(L,total=1000):
    j = len(L)
    r = total-sum(L)
    if r <= 0:
        return F(0), F(0)
    a, den, lo, hi = [1], 1, F(1), F(1)
    for l in L:
        b, d, e = polynomial(l,r)
        z = [0]*(len(a)+N-1)
        for i, u in enumerate(a):
            for k, v in enumerate(b):
                z[i+k] += u*v
        a, den, lo, hi = z, den*d, lo*(1-e), hi*(1+e)
    value = sum(F(u,fac(i+j-1)) for i,u in enumerate(a))*total*r**(j-1)/den
    assert 0 < value and hi >= lo > 0
    return value/hi, value/lo


def ternary(t):
    a, g, b = 50, 100, 180
    s = F(t,a)
    assert 4 < s < 6 and t-g < 4*g and t-b < 3*a
    assert min(7*b,a+6*b,2*g+5*b) > 1000
    main = log_bounds((s-1)*(t-g)*(t-b)/g/b, 16)[0]
    # Symmetric four-factor simplex in units of theta.
    I = box((a,)*4,t)[1]/24
    costs = []
    for j in range(4,7):
        B = (b,)*(j-2)
        costs.append((comb(j-2,2)*box((b,b)+B)[1]
                      +j*box((a,b)+B)[1]-j*(j-2)*box((g,b)+B)[0]
                      +comb(j,2)*box((g,g)+B)[1])/fac(j))
    net = main-2*I-sum(costs)
    assert net > (F(3*143*t, 2000000) if t==276 else F(0))
    def floor6(x):
        return x*10**6//1
    return (f"theta={t}/1000, units 1e-6: log >= {floor6(main)}, "
            f"2I4, 3J4, 3J5, 3J6 <= {[-floor6(-x) for x in [2*I]+costs]}, "
            f"3N >= {floor6(net)}, 2N/theta >= {floor6(2000*net/(3*t))}")


if __name__ == "__main__":
    print(binary())
    with ProcessPoolExecutor(max_workers=2) as pool:
        print(*pool.map(ternary, [271,276]), sep="\n")
