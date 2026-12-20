#!/usr/bin/env python3
"""Certify the sieve constants. Only integer arithmetic enters the bounds."""
from array import array
from fractions import Fraction

N = 100000                       # mesh spacing 1/N
S = 10**13                       # directed rounding to a multiple of 1/S


def integrate(u):
    # P=e^(-gamma) s F(s), Q=e^(-gamma) s f(s).
    # On [1,2], P=2 and Q=0. Use the right limit of P at 1.
    pl, ph, ql, qh = (array('q', [a]) * (2*N+1) for a in (2*S,2*S,0,0))
    for i in range(2*N, u*N):
        j = i-N
        # On [i/N,(i+1)/N], bound the increasing numerator and
        # the decreasing reciprocal separately, then round outwards.
        pl.append(pl[i] + ql[j]//(j+1))
        ph.append(ph[i] + (qh[j+1]+j-1)//j)
        ql.append(ql[i] + pl[j]//(j+1))
        qh.append(qh[i] + (ph[j+1]+j-1)//j)
    a = (Fraction(2*ql[u*N//2],S), Fraction(2*qh[u*N//2],S))
    b = (Fraction(2*pl[u*N//2],S), Fraction(2*ph[u*N//2],S))
    c = (Fraction(pl[u*N]+ql[u*N],2*S)-1, Fraction(ph[u*N]+qh[u*N],2*S)-1)
    return a,b,c


def show(label, interval):
    lo, hi = interval
    assert 0 < lo <= hi
    unit = 10**6
    def fixed(x):
        return f'{x//unit}.{x%unit:06d}'
    print(f'{label:24} [{fixed(int(lo*unit))}, {fixed(-((-hi*unit)//1))}]')


def log_bounds(x):
    # log x = 2 atanh((x-1)/(x+1)). Bound the tail by a geometric series.
    assert 1 <= x <= 3
    w = (x-1)/(x+1)
    lo = sum(2*w**(2*i+1)/(2*i+1) for i in range(12))
    return lo, lo+2*w**25/(25*(1-w*w))


def parity_check():
    n = 4096
    upper = 0
    for i in range(n//8,n//2):
        t = Fraction(i,n)
        factor = 1 if i < n//4 else Fraction(2,3)
        part = factor*log_bounds(3-4*t)[1]/(t*(1-t)*n)
        upper += -((-part*S)//1)
    k = Fraction(upper,S)
    theta = Fraction(499,1000)
    log_lo = log_bounds((8*theta-1)*(4*theta-1))[0]
    margin = (log_lo-k)/(2*theta)
    print(f'K upper bound           {upper}/{S}')
    print(f'Parity margin exceeds   {int(margin*S)}/{S}')
    assert k < Fraction('0.990')
    assert log_lo > Fraction('1.091')
    assert margin > Fraction('0.10')


def main():
    if not __debug__:
        raise RuntimeError('Use ordinary Python without the -O flag to run all checks.')
    print('Cutoff exponent 1/8')
    a,b,c = integrate(8)
    c2 = c[0]**2, c[1]**2
    lower = a[0]*c[0]-b[1], a[1]*c[1]-b[0]
    threshold = b[0]*c[0]-a[1], b[1]*c[1]-a[0]
    margin = c2[0]-threshold[1], c2[1]-threshold[0]
    for label, interval in [('a',a), ('b',b), ('b0',c), ('b0^2',c2),
                            ('lower = a*b0-b',lower), ('threshold = b*b0-a',threshold),
                            ('margin',margin), ('threshold/b0^2',
                            (threshold[0]/c2[1],threshold[1]/c2[0]))]:
        show(label, interval)
    for pair, low, high in [
            (a, '4.39443', '4.39447'), (b, '4.58887', '4.58890'),
            (c, '3.49165', '3.49170'), (c2, '12.1916', '12.1920'),
            (lower, '10.7549', '10.7553'), (threshold, '11.6283', '11.6286')]:
        assert Fraction(low) < pair[0] <= pair[1] < Fraction(high)
    assert lower[0] > Fraction('10.754')
    assert threshold[1] < Fraction('11.629')
    assert margin[0] > Fraction('0.563')
    assert threshold[1] < Fraction('0.954')*c2[0]
    a,b,c = integrate(12)
    print('Cutoff exponent 1/12')
    lower = a[0]*c[0]-b[1], a[1]*c[1]-b[0]
    threshold = b[0]*c[0]-a[1], b[1]*c[1]-a[0]
    show('lower',lower)
    show('threshold',threshold)
    show('b0^2',(c[0]**2,c[1]**2))
    assert lower[0] > Fraction('31.913')
    assert threshold[1] < Fraction('31.925')
    assert Fraction('32.918') < c[0]**2 <= c[1]**2 < Fraction('32.920')
    parity_check()
    print('All stated inequalities certified.')


if __name__ == '__main__':
    main()
