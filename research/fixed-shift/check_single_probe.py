#!/usr/bin/env python3
"""Finite checks for single-probe.tex and the divisor calculation of Part V."""
from fractions import Fraction as F
from decimal import Decimal as D, localcontext
from math import comb, gcd, lcm, factorial
from itertools import product


def exp_bounds(x):
    # Positive Taylor series, geometric bound on the remainder.
    if x < 0:
        a, b = exp_bounds(-x)
        return 1/b, 1/a
    assert 0 <= x <= 8
    x = F(x)
    terms = [x**n/factorial(n) for n in range(91)]
    return sum(terms), sum(terms)+terms[-1]*x/(91-x)


def log_bounds(x):
    t = (x-1)/(x+1)
    s = sum(2*t**i/i for i in range(1, 201, 2))
    err = 2*abs(t)**201/(201*(1-t*t))
    return s-err, s+err


def exponents():
    # DFI, including the coefficient norms and the loss from derivatives.
    eps = F(1, 10000)
    dfi = (1+F(4, 100000))*F(7, 8)+(F(1, 2)+F(2, 100000))*(F(11, 48)+eps)
    assert dfi < F('.990') and dfi+F('.006') < F('.9995')
    assert 1+F(4, 100000)-F('.002') < F('.9995')
    # P=DE, R=P/X. Include the 1/R harmonic coefficient and norms.
    s1, s2 = F(1, 2)+F(7, 20), F(1, 2)+F(3, 8)
    x, u = 1-s1, 2*(2*s1-1)+F(1, 4)
    v = 2*s2+F(1, 8)
    assert s2+F(1, 8) == 1
    assert x == F(3, 20) and u == F(33, 20) and v == F(15, 8)
    assert (1-x)/u == F(17, 33) and v*F(17, 33) < 1
    assert x+u*F('.510') < 1
    # Bernstein coefficient tail.
    a = exp_bounds(-8*(1-F('.509')))[0]
    b = exp_bounds(-6)[1]
    t = 64*b
    r = t*exp_bounds(1+t)[1]
    assert 64*a > F('1.25') and r < F('.506')
    print('Trilinear exponents and rate', x, u, v, 1-(1-x)/u)
    print('Sample window enclosures: 64a > 1.25 and r < 0.506')
    assert 1-F('.9827') > F('.017277') and 1-F('.9227') > F('.077277')
    # Stirling / Markov step from the even-factor correlation.
    x = F('.49')
    entropy = -x*log_bounds(x)[1]-(1-x)*log_bounds(1-x)[1]
    for y, z in ((F('4.16'), F(4)), (F('1.04'), F(2))):
        diff = entropy+x*log_bounds(y)[0]-log_bounds(z)[1]
        assert diff > F('.005')
    assert 11*log_bounds(F(2))[0]-F(36, 5) > F('.086')
    print('Both entropy margins exceed 0.005')


def crt():
    trials = 0
    for d in range(1, 60, 2):
        for e in range(3, 60, 2):
            if gcd(d, e) != 1:
                continue
            for n in (0, 1, 5, 13, 79, 160, 1079, 2049):
                k = (n-d)//(2*d)
                j = (-pow(d, -1, e)-pow(2, -1, e)) % e
                count = 0 if k < j else (k-j)//e+1
                # The offending endpoint in a floor is (x-d)/(2de)
                # shifted by the two inverses.
                def endpoint(x):
                    return (F(x-d, 2*d*e)+F(pow(d, -1, e)+pow(2, -1, e), e))//1
                assert count == endpoint(n)-endpoint(0)
                assert count == sum((v+2)%e == 0 for v in range(d, n+1, 2*d))
                trials += 1
    print('CRT interval checks', trials)
    for p in (3, 5, 7, 11, 13, 17, 19):
        for a, b in product((False, True), repeat=2):
            for s, t in product((0, 1, 2), repeat=2):
                val = 0
                for v in range(p*p):
                    if v == 0 or (v+2)%(p*p) == 0:
                        continue
                    if (a and v%p == 0) or (b and (v+2)%p == 0):
                        continue
                    val += (1-s*(v%p == 0))*(1-t*((v+2)%p == 0))
                assert val == p*p-2-(p-1)*((1 if a else s)+(1 if b else t))
    print('Local squarefree and cutoff polynomials checked')


def bernstein():
    for n in range(4, 33):
        m = n//4
        q = [F(0) if i < m else F(i*i, n*n) for i in range(n+1)]
        c = [comb(n, j)*sum((-1)**(j-i)*comb(j, i)*q[i] for i in range(j+1))
             for j in range(n+1)]
        for y in (F(0), F(1, 3), F(3, 5), F(1)):
            assert sum(w*y**j for j, w in enumerate(c)) == sum(
                q[i]*comb(n, i)*y**i*(1-y)**(n-i) for i in range(n+1))
        for b in (F(1, 250), F(1, 500)):
            assert sum(abs(w)*b**j for j, w in enumerate(c)) <= sum(
                comb(n, i)*b**i*(1+b)**(n-i) for i in range(m, n+1))
    print('Exact Bernstein conversion and coefficient bounds for degrees 4 to 32')


def divs(n):
    p = 2
    primes, d = [], [(1, 1)]
    while n > 1:
        if n % p == 0:
            primes.append(p)
            d += [(p*v, -s) for v, s in d]
            while n % p == 0:
                n //= p
        p += 1
    return primes, d


def finite():
    with localcontext() as ctx:
        ctx.prec = 70
        L = D(2048).ln()
        bound = D('1e-60')
        trials = 0
        a1, ap = {}, {}
        for n in range(1025, 2048, 2):
            primes, div = divs(n)
            x = {d: D(d).ln()/L for d, _ in div}
            # A linear cutoff here tests polarization, which is profile independent.
            a1[n] = sum(s*(1-x[d]) for d, s in div)
            ap[n] = sum(s*max(D(0), D('.51')-x[d])**2 for d, s in div)
            for k in (1, 3, 8, 34):
                integ = sum(s*(1-(k*(x[d]-1)).exp())/k for d, s in div)
                ref = (-1)**(len(primes)+1)*((sum(x[p] for p in primes)-1)*k).exp()/k
                for p in primes:
                    ref *= 1-(-k*x[p]).exp()
                assert abs(integ-ref) < bound
                trials += 1
        left = right = D(0)
        for n in range(1025, 2046, 2):
            a, b, c, d = a1[n], ap[n], a1[n+2], ap[n+2]
            left += ((a-b)*(c+d)+(a+b)*(c-d))/2
            right += a*c-b*d
        assert abs(left-right) < bound
        print('Reflection and symmetric polarization with tolerance 1e-60:', trials, 'samples')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    exponents()
    crt()
    bernstein()
    finite()
