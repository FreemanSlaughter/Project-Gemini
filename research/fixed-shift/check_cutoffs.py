#!/usr/bin/env python3
"""Outward enclosures for the product and moment corollaries in Part III."""
from fractions import Fraction as F
from math import factorial

from check_products import ceildiv, model_integral
import certify_fixed as cf


def one_mark(end=5):
    # Upper rectangles from 2/15 to 1/end, keeping cofactor cutoff 2/15.
    n = 420000
    total = 0
    for i in range(2*n//15, n//end):
        j = ceildiv(cf.N*15*(3*n//5-i), 2*n)
        total += ceildiv(cf.P_HI[j]*n, i*(3*n//5-i-1))
    return F(total, cf.S)


def two_marks():
    # Integrate Q((4/7-a-b)/b)/(ab(4/7-a-b)), a>=b>=2/15.
    # For a lower bound use upper a,b for Q and ab, lower for a+b
    # in the last denominator factor. Discard the diagonal cells.
    n = 42000
    level = 4*n//7
    total = 0
    for j in range(2*n//15, n//7):
        for i in range(j+1, level-3*j):
            assert i < n//5
            s = cf.N*(level-i-j-2)//(j+1)
            if s > 2*cf.N:
                total += cf.Q_LO[s]*n//((i+1)*(j+1)*(level-i-j))
    return F(total, cf.S)


def check():
    cf.integrate()
    h, H = cf.mass(8)
    h5, H5 = cf.mass(5)
    start = cf.sieve(F(15, 2), F(3, 5))[0]
    cost, returned = one_mark(), two_marks()
    rough = start-cost+returned
    c, C = model_integral(False)
    four = H5-1-cf.log_bounds(4)[0]-c
    four_lo = h5-1-cf.log_bounds(4)[1]-C
    assert four_lo > 0
    lower_four_pairs = (h-F('.009947')-F(18, 5))*four_lo
    fee = F(18, 5)*four
    def lower(name, x):
        print(name, '>=', cf.outward(x))
    def upper(name, x):
        print(name, '<=', cf.outward(x, True))
    lower('Start', start)
    upper('One mark', cost)
    lower('Two marks', returned)
    lower('Prime with 1/5-rough successor', rough)
    upper('Four-prime mass', four)
    upper('Four-prime cost', fee)
    transfer = F('1.017503')
    count = rough-fee
    lower('Twin count before subtracting products', count)
    limit1 = count-transfer+F('.94')
    lower('Admissible prime-to-product ceiling', limit1)
    # Input (2) on g. Use the upper bound for f against r
    # and the lower bound for f against r_(1/5).
    gap = (h-F('.009947'))*(h-H5)-(H+F('.008714')-rough)
    lower('Composite-to-four-prime credit', lower_four_pairs)
    limit2 = (H-1)**2-gap-lower_four_pairs-F('.94')
    upper('Required composite-to-product floor', limit2)
    gamma_lo = F('0.57721')
    x = sum((gamma_lo**i)/factorial(i) for i in range(11))
    moment = 8*x*(1-(transfer-F('.94')))**2
    lower('Admissible negative moment multiplier', moment)
    assert limit1 > F('2.160') and limit2 < F('5.900')
    assert moment > F('12.12')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    check()
